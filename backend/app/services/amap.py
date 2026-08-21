"""高德 Web 服务代理：驾车规划 + 限行区真实边界补种。

等价于 Node 版 src/zone_seed.js 与 amapDriving()。
"""
import asyncio
import json
import logging
import urllib.parse

import httpx

from .. import dao
from ..config import settings

logger = logging.getLogger("ai_map.amap")

KEY = lambda: settings.amap_web_key
STRATEGY = 2  # 距离优先（与 Node 版一致）


def _parse_polyline(polyline: str):
    """高德 polyline：环用 '|' 分隔，点用 ';'，每点 'lng,lat'。"""
    if not polyline:
        return []
    return [
        [[float(x) for x in pt.split(",")] for pt in ring.split(";") if pt]
        for ring in polyline.split("|")
        if ring
    ]


async def amap_driving(origin, destination, waypoints=None, strategy=None, timeout=20.0):
    """等价 amapDriving(origin, destination, waypoints, strategy)。"""
    url = (
        "https://restapi.amap.com/v3/direction/driving"
        f"?key={KEY()}&origin={origin}&destination={destination}"
        f"&strategy={STRATEGY if strategy is None else strategy}&extensions=base"
    )
    if waypoints:
        url += f"&waypoints={waypoints}"

    async with httpx.AsyncClient(timeout=timeout) as client:
        r = await client.get(url)
        j = r.json()
    if j.get("status") != "1" or not j.get("route", {}).get("paths"):
        raise RuntimeError("amap:" + str(j.get("info", "unknown")))

    path0 = j["route"]["paths"][0]
    polyline = []
    for st in path0.get("steps", []):
        for seg in (st.get("polyline") or "").split(";"):
            ll = seg.split(",")
            if len(ll) == 2:
                polyline.append([float(ll[0]), float(ll[1])])
    return {
        "distance": int(path0.get("distance", 0)),
        "duration": int(path0.get("duration", 0)),
        "strategy": path0.get("strategy"),
        "tolls": float(path0.get("tolls", 0)),
        "tollDistance": float(path0.get("toll_distance", 0)),
        "polyline": polyline,
        "steps": [
            {
                "instruction": st.get("instruction", ""),
                "distance": int(st.get("distance", 0)),
                "duration": int(st.get("duration", 0)),
            }
            for st in path0.get("steps", [])
        ],
    }


# ---------------- 地点输入提示（联想）与 POI 核验 ----------------

async def input_tips(keywords: str, location: str | None = None, city: str | None = None, limit: int = 8):
    """高德输入提示：返回 [{name, district, address, lng, lat}]。
    location 传 'lng,lat' 时按就近排序（用户当前所在/地图中心）。"""
    params = {
        "key": KEY(),
        "keywords": keywords,
        "datatype": "all",
        "citylimit": "false",
    }
    if location:
        params["location"] = location
    if city:
        params["city"] = city
    url = "https://restapi.amap.com/v3/assistant/inputtips?" + urllib.parse.urlencode(params)
    async with httpx.AsyncClient(timeout=8.0) as client:
        j = (await client.get(url)).json()
    if j.get("status") != "1":
        raise RuntimeError("amap inputtips: " + str(j.get("info", "unknown")))
    out = []
    for t in j.get("tips") or []:
        loc = t.get("location") or ""
        if "," not in loc:  # 行政区类提示无坐标，跳过
            continue
        try:
            lng, lat = loc.split(",")[:2]
            out.append({
                "name": t.get("name") or "",
                "district": t.get("district") or "",
                "address": t.get("address") if isinstance(t.get("address"), str) else "",
                "lng": round(float(lng), 6),
                "lat": round(float(lat), 6),
            })
        except (ValueError, TypeError):
            continue
        if len(out) >= limit:
            break
    return out


async def geocode_name(name: str, city: str = ""):
    """地理编码：地名 -> {name, lng, lat} 或 None（用于核验 LLM 拟的途经点名是否真实存在）。"""
    params = {"key": KEY(), "address": name}
    if city:
        params["city"] = city
    url = "https://restapi.amap.com/v3/geocode/geo?" + urllib.parse.urlencode(params)
    async with httpx.AsyncClient(timeout=8.0) as client:
        j = (await client.get(url)).json()
    if j.get("status") != "1" or not j.get("geocodes"):
        return None
    g = j["geocodes"][0]
    loc = g.get("location") or ""
    if "," not in loc:
        return None
    try:
        lng, lat = loc.split(",")[:2]
        return {"name": g.get("formatted_address") or name, "lng": round(float(lng), 6), "lat": round(float(lat), 6)}
    except (ValueError, TypeError):
        return None


async def search_poi(keywords: str, location: str | None = None, radius: int = 50000):
    """POI 搜索：返回 [{name, lng, lat, distance}]，按相关度/距离排序。
    location 传 'lng,lat' 时做周边搜索（核验途经点坐标是否真的在该地点附近）。"""
    params = {"key": KEY(), "keywords": keywords, "offset": 5, "page": 1, "extensions": "base"}
    if location:
        params["location"] = location
        params["radius"] = radius
        url = "https://restapi.amap.com/v3/place/around?" + urllib.parse.urlencode(params)
    else:
        url = "https://restapi.amap.com/v3/place/text?" + urllib.parse.urlencode(params)
    async with httpx.AsyncClient(timeout=8.0) as client:
        j = (await client.get(url)).json()
    if j.get("status") != "1":
        return []
    out = []
    for p in j.get("pois") or []:
        loc = p.get("location") or ""
        if "," not in loc:
            continue
        try:
            lng, lat = loc.split(",")[:2]
            out.append({
                "name": p.get("name") or "",
                "lng": round(float(lng), 6),
                "lat": round(float(lat), 6),
                "distance": int(p.get("distance") or 0) if location else 0,
            })
        except (ValueError, TypeError):
            continue
    return out


# ---------------- 限行区补种 ----------------

# 上海「外省市号牌摩托车禁行区」——依上海市公安局交警总队公告口径（判决书/复议书亦引用）：
#   区域1：沿 沪太公路—宝钱公路—沪宜公路—外青松公路—沪青平公路—朱枫公路—亭枫公路—
#          S19新卫高速—新卫公路—卫六路—沪杭公路 及 本市与浙江、江苏省交界线 围合（不含上述道路）。
#   区域2：沿 外青松公路—沪青平公路—复兴路—淀山湖大道—港周路—盈朱路—青赵公路—北青公路
#          围合（不含上述道路）。
# 即上海西部沿苏浙省界的「封边带」，不是市中心；西岑/金泽在区域1内，合法出沪走 G318 西向吴江。
# 高德无摩托限行区 polygon 接口，故：省界/海岸线一侧取高德行政区(310000)真实边界折线，
# 道路一侧取沿线镇的高德地理编码点连线。重新生成见 scripts/build_sh_moto_ban.py。
SHANGHAI_MOTO_BAN_1 = [
    [121.27405, 31.46703], [121.17161, 31.36413], [121.12770, 31.25270], [121.11480, 31.14578],
    [121.05575, 31.09794], [121.05257, 30.99924], [121.03851, 30.88488], [121.31365, 30.88273],
    [121.31760, 30.72524], [121.30044, 30.71458], [121.29104, 30.67833],
    [121.26629, 30.70834], [121.27145, 30.73273], [121.23636, 30.75184], [121.21868, 30.78362],
    [121.19013, 30.78022], [121.17099, 30.77611], [121.14783, 30.77948], [121.12689, 30.78279],
    [121.12715, 30.80080], [121.13077, 30.81604], [121.13624, 30.82787], [121.12216, 30.84793],
    [121.10227, 30.85026], [121.07818, 30.84892], [121.04082, 30.82751], [121.04132, 30.82155],
    [121.01440, 30.83581], [120.99519, 30.82440], [120.99344, 30.83851], [121.01336, 30.85169],
    [121.02127, 30.87810], [121.00501, 30.88879], [121.00185, 30.90492], [121.00027, 30.93654],
    [120.99565, 30.97205], [120.99621, 30.98923], [120.98386, 31.01445], [120.94944, 31.02773],
    [120.90105, 31.01863], [120.90462, 31.07852], [120.89027, 31.09399], [120.85808, 31.10765],
    [120.89921, 31.13605], [121.02837, 31.14387], [121.04913, 31.15461], [121.07205, 31.15351],
    [121.07122, 31.18147], [121.06861, 31.19925], [121.06376, 31.21981], [121.06367, 31.23415],
    [121.06083, 31.24535], [121.06669, 31.26795], [121.09737, 31.28057], [121.11635, 31.28565],
    [121.13369, 31.27889], [121.15901, 31.28262], [121.14953, 31.29685], [121.13761, 31.30302],
    [121.12850, 31.31156], [121.13145, 31.32381], [121.13046, 31.33615], [121.11962, 31.34749],
    [121.10796, 31.35787], [121.11723, 31.36766], [121.13794, 31.38357], [121.14656, 31.39337],
    [121.15195, 31.40301], [121.15503, 31.41097], [121.14866, 31.41913], [121.16104, 31.42707],
    [121.14983, 31.43488], [121.16938, 31.44991], [121.18961, 31.46418], [121.21503, 31.47753],
    [121.23007, 31.48155], [121.24152, 31.49364], [121.24662, 31.47992], [121.25475, 31.47818],
    [121.26146, 31.47885],
]

# 区域2：青浦城区—朱家角一带，官方所列道路围合区（按道路地理编码点凸包近似）
SHANGHAI_MOTO_BAN_2 = [
    [121.03288, 31.12067], [121.14901, 31.14453], [121.19877, 31.19119], [121.12370, 31.20833],
    [121.07902, 31.18722],
]

# 嘉兴市区限摩范围 = 三环线（三环东/南/西/北路）以内。四条环路端点取自高德地理编码，切角成八边形。
JIAXING_RING3 = [
    [120.70399, 30.73500], [120.72000, 30.71000], [120.74500, 30.70119], [120.77500, 30.70119],
    [120.80000, 30.71200], [120.81235, 30.73800], [120.81235, 30.77000], [120.79800, 30.79500],
    [120.77500, 30.80318], [120.74200, 30.80318], [120.71800, 30.79200], [120.70399, 30.76800],
]

ZONE_DEFS = [
    {"name": "上海外牌摩托禁行区", "type": "外牌",
     "boundary": [SHANGHAI_MOTO_BAN_1, SHANGHAI_MOTO_BAN_2],
     "desc": "上海交警公告：悬挂外省市号牌摩托车禁止在两块区域内道路通行（不含边界道路本身）。"
             "① 沪太公路—宝钱公路—沪宜公路—外青松公路—沪青平公路—朱枫公路—亭枫公路—S19新卫高速—"
             "新卫公路—卫六路—沪杭公路 及 苏浙省界 围合区（上海西部沿省界封边带，含青浦金泽/西岑、"
             "练塘西、金山枫泾—吕巷—廊下—金山卫）；② 外青松公路—沪青平公路—复兴路—淀山湖大道—港周路—"
             "盈朱路—青赵公路—北青公路 围合区（青浦城区—朱家角）。西岑在区域①内，合法出沪沿 G318 西向江苏吴江。"},
    {"name": "苏州古城 · 限摩", "type": "限摩", "adcodes": ["320508"],
     "desc": "姑苏区古城范围普遍禁摩/限摩，外地牌与本地牌均受限。环古城河外可绕行，建议走友新高架、西环高架外侧。"},
    {"name": "杭州主城 · 限摩", "type": "限摩", "adcodes": ["330102", "330105", "330106"],
     "desc": "杭州主城区（上城、拱墅、西湖东片）摩托车限行，含本地牌。西湖景区周边常年严管，过境走绕城高速。"},
    {"name": "南京主城 · 限摩", "type": "限摩", "adcodes": ["320102", "320106", "320104"],
     "desc": "南京主城（玄武、鼓楼、秦淮）摩托车禁行区域，含本地牌。长江以南核心区普遍受限，过江走二桥/三桥绕行。"},
    {"name": "无锡市区 · 限摩", "type": "限摩", "adcodes": ["320213"],
     "desc": "无锡梁溪等主城区摩托车限行，含本地牌。太湖新城与新吴区相对宽松，环湖骑行多走外侧。"},
    {"name": "常州市区 · 限摩", "type": "限摩", "adcodes": ["320402", "320404"],
     "desc": "常州天宁、钟楼主城区摩托车限行，含本地牌。武进、新北相对宽松。"},
    {"name": "宁波市区 · 限摩", "type": "限摩", "adcodes": ["330203", "330205"],
     "desc": "宁波海曙、江北等老城区摩托车限行，含本地牌。鄞州、北仑相对宽松。"},
    {"name": "合肥市区 · 限摩", "type": "限摩", "adcodes": ["340103", "340111", "340102"],
     "desc": "合肥庐阳、包河、瑶海主城区摩托车禁行，含本地牌。绕城高速内普遍受限，过境走外环绕行。"},
    {"name": "嘉兴市区 · 限摩", "type": "限摩", "boundary": [JIAXING_RING3],
     "desc": "嘉兴交警/生态环境局通告（2025-05-15 起）：市区三环线（不含）以内区域，每日 22:00—次日 06:00 "
             "禁止排量 250mL 及以上两轮普通摩托车通行（无离合换挡的踏板车不限），可申领通行证。"
             "另：市区快速路（内环、机场、湘家荡快速路）全天禁摩；三环内 7:00—21:00 禁正三轮摩托。"
             "过境建议走三环外或 G60/S12 高速外侧绕行。"},
]

# 已废弃的限行区（旧名/错误边界），同步时删除，避免与新区并存
DEPRECATED_ZONE_NAMES = ["上海全域 · 外牌禁行", "上海外牌禁行区"]


async def _fetch_boundary(adcode: str, attempt: int = 0):
    url = (
        "https://restapi.amap.com/v3/config/district"
        f"?keywords={adcode}&subdistrict=0&extensions=all&key={KEY()}"
    )
    async with httpx.AsyncClient(timeout=15.0) as client:
        j = (await client.get(url)).json()
    if j.get("status") != "1":
        if attempt < 4 and any(
            k in (j.get("info") or "") for k in ("CUQPS_HAS_EXCEEDED", "OVER_QUOTA", "INVALID_USER")
        ):
            await asyncio.sleep(800 * (attempt + 1) / 1000)
            return await _fetch_boundary(adcode, attempt + 1)
        raise RuntimeError(f"adcode {adcode} 返回异常: {j.get('info') or j.get('status')}")
    d = j["districts"][0]
    return {"name": d["name"], "polys": _parse_polyline(d.get("polyline"))}


async def seed_zones(force: bool = False):
    """等价 seedZones。force=False 时仅当 ban_zones 为空才补种。"""
    if not KEY() and not any(d.get("boundary") for d in ZONE_DEFS):
        logger.warning("[zone_seed] 缺少 AMAP_WEB_KEY 且无硬编码边界，跳过限行区补种")
        return {"skipped": True}
    if not force:
        cur = await dao.list_zones()
        if cur:
            return {"skipped": True, "count": len(cur)}

    ok = 0
    for defn in ZONE_DEFS:
        try:
            boundary, names = await _resolve_boundary(defn)
            await dao.upsert_zone({
                "name": defn["name"],
                "type": defn["type"],
                "adcodes": defn["adcodes"],
                "boundary": boundary,
                "desc": defn["desc"],
            })
            logger.info("[zone_seed] ✓ %s  多边形 %d 个 [%s]", defn["name"], len(boundary), "+".join(names))
            ok += 1
        except Exception as e:
            logger.error("[zone_seed] ✗ %s 失败: %s", defn["name"], e)
    return {"count": ok, "total": len(ZONE_DEFS)}


async def _resolve_boundary(defn):
    """返回 (boundary, names)。有硬编码 boundary 直接用；否则按 adcode 拉取。"""
    if defn.get("boundary"):
        return defn["boundary"], [defn["name"]]
    names = []
    boundary = []
    for ad in defn["adcodes"]:
        bd = await _fetch_boundary(ad)
        names.append(bd["name"])
        boundary.extend(bd["polys"])
        await asyncio.sleep(0.35)
    return boundary, names


async def sync_zones():
    """启动同步：按 ZONE_DEFS 校正库内限行区。
    - 硬编码边界的区（如上海）：始终覆盖写入（确保修正生效）。
    - 库中已存在且有边界的 adcode 区：保留，不重复拉取。
    - 库中缺失的区（如新增的嘉兴）：按需拉取补种。
    """
    if not KEY() and not any(d.get("boundary") for d in ZONE_DEFS):
        logger.warning("[zone_seed] 缺少 AMAP_WEB_KEY 且无硬编码边界，跳过限行区同步")
        return {"skipped": True}
    cur = {z["name"]: z for z in await dao.list_zones()}
    # 清理已废弃的区（如旧「上海全域 · 外牌禁行」整块上海边界），避免与新区并存
    for dn in DEPRECATED_ZONE_NAMES:
        if dn in cur:
            await dao.delete_zone(dn)
            logger.info("[zone_seed] 删除废弃限行区: %s", dn)
    cur = {z["name"]: z for z in await dao.list_zones()}
    ok = 0
    for defn in ZONE_DEFS:
        name = defn["name"]
        existing = cur.get(name)
        if defn.get("boundary"):
            boundary, names = defn["boundary"], [name]
        elif not existing or not (existing.get("boundary") and len(existing["boundary"])):
            try:
                boundary, names = await _resolve_boundary(defn)
            except Exception as e:
                logger.error("[zone_seed] ✗ %s 拉取失败: %s", name, e)
                continue
        else:
            continue  # 已有边界且无需覆盖，保留
        await dao.upsert_zone({
            "name": name,
            "type": defn["type"],
            "adcodes": defn.get("adcodes", []),
            "boundary": boundary,
            "desc": defn["desc"],
        })
        ok += 1
        logger.info("[zone_seed] 同步 %s ✓", name)
    return {"synced": ok, "total": len(ZONE_DEFS)}


async def seed_zones_if_empty():
    return await seed_zones(False)


async def seed_zones_force():
    return await seed_zones(True)
