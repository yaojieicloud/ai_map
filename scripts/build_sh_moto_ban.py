"""按上海交警总队官方公告，用高德真实数据构建「外省市号牌摩托车禁行区」多边形。

官方口径（上海市公安局交警总队答复，法院判决书亦引用）：
  区域1：沿 沪太公路—宝钱公路—沪宜公路—外青松公路—沪青平公路—朱枫公路—亭枫公路—
         S19新卫高速—新卫公路—卫六路—沪杭公路 以及 本市与浙江、江苏省交界线 所围合的
         区域（不含上述道路）。
  区域2：沿 外青松公路—沪青平公路—复兴路—淀山湖大道—港周路—盈朱路—青赵公路—北青公路
         所围合的区域（不含上述道路）。

构建方式：
  - 「省界」一侧取高德行政区边界（adcode 310000）真实折线，截取西侧子路径；
  - 「道路」一侧取沿线镇/道路的高德地理编码点，按顺序连线。
输出可直接粘贴进 backend/app/services/amap.py 的 Python 字面量。
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "backend"))


def load_key():
    with open(os.path.join(ROOT, ".env"), encoding="utf-8") as f:
        for line in f:
            if line.startswith("AMAP_WEB_KEY="):
                return line.split("=", 1)[1].strip()
    raise SystemExit("缺少 AMAP_WEB_KEY")


KEY = load_key()


def get(url):
    with urllib.request.urlopen(url, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def geocode(addr, city="上海"):
    """地理编码：地址 -> [lng, lat]"""
    q = urllib.parse.quote(addr)
    c = urllib.parse.quote(city)
    j = get(f"https://restapi.amap.com/v3/geocode/geo?address={q}&city={c}&key={KEY}")
    if j.get("status") != "1" or not j.get("geocodes"):
        raise RuntimeError(f"{addr} 地理编码失败: {j.get('info')}")
    lng, lat = j["geocodes"][0]["location"].split(",")
    return [round(float(lng), 5), round(float(lat), 5)]


def district_ring(adcode):
    """行政区边界：取顶点最多的那个环（主岛/主体）"""
    j = get(
        "https://restapi.amap.com/v3/config/district"
        f"?keywords={adcode}&subdistrict=0&extensions=all&key={KEY}"
    )
    if j.get("status") != "1":
        raise RuntimeError(f"边界拉取失败: {j.get('info')}")
    best = []
    for seg in (j["districts"][0].get("polyline") or "").split("|"):
        ring = []
        for pair in seg.split(";"):
            if "," in pair:
                a, b = pair.split(",")[:2]
                ring.append([round(float(a), 5), round(float(b), 5)])
        if len(ring) > len(best):
            best = ring
    return best


def nearest_idx(ring, pt):
    return min(range(len(ring)), key=lambda i: (ring[i][0] - pt[0]) ** 2 + (ring[i][1] - pt[1]) ** 2)


def subpath(ring, i_from, i_to):
    """环上两点间的两条子路径，返回平均经度更小（更靠西）的那条"""
    n = len(ring)
    fwd = [ring[i % n] for i in range(i_from, i_from + (i_to - i_from) % n + 1)]
    bwd = [ring[i % n] for i in range(i_from, i_from - (i_from - i_to) % n - 1, -1)]
    return min(fwd, bwd, key=lambda p: sum(q[0] for q in p) / len(p))


def convex_hull(pts):
    """Andrew monotone chain，返回逆时针凸包（无自交，适合近似道路围合区）"""
    p = sorted(set(map(tuple, pts)))
    if len(p) < 3:
        return [list(x) for x in p]

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower = []
    for q in p:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], q) <= 0:
            lower.pop()
        lower.append(q)
    upper = []
    for q in reversed(p):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], q) <= 0:
            upper.pop()
        upper.append(q)
    return [list(x) for x in lower[:-1] + upper[:-1]]


def thin(pts, keep=70):
    """等间隔抽稀，首尾保留"""
    if len(pts) <= keep:
        return pts
    step = len(pts) / float(keep - 1)
    out = [pts[int(i * step)] for i in range(keep - 1)]
    out.append(pts[-1])
    return out


# ---- 区域1：道路侧边界（北 江苏界 -> 南 浙江界），沿公告所列道路取沿线节点 ----
ROAD_CHAIN_1 = [
    "上海市嘉定区华亭镇",        # 沪太公路 近江苏太仓界（链起点）
    "上海市嘉定区外冈镇",        # 宝钱公路 / 沪宜公路
    "上海市青浦区白鹤镇",        # 外青松公路
    "上海市青浦区盈浦街道",      # 外青松公路 南端 @ 沪青平公路（青浦城区）
    "上海市青浦区朱家角镇",      # 沪青平公路 @ 朱枫公路
    "上海市青浦区练塘镇",        # 朱枫公路
    "上海市金山区枫泾镇",        # 朱枫公路 南端 @ 亭枫公路
    "上海市金山区亭林镇",        # 亭枫公路 东端 @ S19 新卫高速
    "上海市金山区金山卫镇",      # S19 南端 / 新卫公路 / 卫六路
    "上海市金山区金山卫镇卫六路",  # 卫六路 @ 沪杭公路
]
# 链尾（金山卫 卫六路/沪杭公路）落到市界上的点：由此沿杭州湾海岸线西行、再沿苏浙省界北上闭合
CHAIN1_END_HINT = [121.30, 30.705]

# ---- 区域2：青浦城区内环合区（外青松公路—沪青平公路—复兴路—淀山湖大道—港周路—盈朱路—青赵公路—北青公路）----
ROAD_CHAIN_2 = [
    "上海市青浦区外青松公路",
    "上海市青浦区沪青平公路",
    "上海市青浦区复兴路",
    "上海市青浦区淀山湖大道",
    "上海市青浦区港周路",
    "上海市青浦区盈朱路",
    "上海市青浦区青赵公路",
    "上海市青浦区北青公路",
]


def main():
    print("== 拉取上海市行政边界 ==")
    ring = district_ring("310000")
    print(f"边界顶点 {len(ring)}")

    print("== 地理编码 区域1 道路链 ==")
    chain = []
    for name in ROAD_CHAIN_1:
        p = geocode(name)
        chain.append(p)
        print(f"  {name:28s} {p}")
        time.sleep(0.3)

    # 道路链首点 -> 省界索引（北端，江苏界）；尾点向西南延伸到浙江界
    i_start = nearest_idx(ring, chain[0])
    i_end = nearest_idx(ring, CHAIN1_END_HINT)
    print(f"省界截取: idx {i_start} {ring[i_start]} -> idx {i_end} {ring[i_end]}")
    border = subpath(ring, i_end, i_start)  # 从南（浙界）沿西侧省界回到北（苏界）
    border = thin(border, 70)
    print(f"省界子路径 {len(border)} 点，经度范围 "
          f"{min(p[0] for p in border):.3f}~{max(p[0] for p in border):.3f}")

    zone1 = chain + [ring[i_end]] + border
    print(f"区域1 环 {len(zone1)} 点")

    print("== 地理编码 区域2 道路 ==")
    z2 = []
    for name in ROAD_CHAIN_2:
        try:
            p = geocode(name)
            z2.append(p)
            print(f"  {name:24s} {p}")
        except Exception as e:
            print(f"  {name:24s} 跳过: {e}")
        time.sleep(0.3)

    # 区域2：官方所列道路围合，取地理编码点凸包近似
    hull = convex_hull(z2)
    print(f"区域2 凸包 {len(hull)} 点: {hull}")

    from app.services import geo
    checks = [
        ("西岑（青浦金泽，应 True）", [120.97, 31.06], True),
        ("金泽镇（应 True）", [120.93, 31.03], True),
        ("练塘西（应 True）", [121.00, 30.99], True),
        ("金山 廊下镇（应 True）", [121.12, 30.79], True),
        ("金山 吕巷镇（应 True）", [121.14, 30.84], True),
        ("嘉定城区（应 False）", [121.25, 31.38], False),
        ("上海市中心（应 False）", [121.47, 31.23], False),
        ("松江城区（应 False）", [121.23, 31.00], False),
        ("青浦城区（区域1 外，应 False）", [121.12, 31.16], False),
        ("嘉兴市区（应 False）", [120.75, 30.75], False),
        ("奉贤南桥（应 False）", [121.47, 30.92], False),
    ]
    print("== 区域1 包含性自检 ==")
    bad = 0
    for name, p, want in checks:
        got = geo.point_in_polygon(p, zone1)
        flag = "OK " if got == want else "!! "
        if got != want:
            bad += 1
        print(f"  {flag}{name}: {got}")

    out = os.path.join(ROOT, "scripts", "sh_moto_ban.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump({"zone1": zone1, "zone2": hull, "zone2_road_points": z2}, f, ensure_ascii=False)
    print(f"\n写出 {out}；自检失败 {bad} 项")


if __name__ == "__main__":
    main()
