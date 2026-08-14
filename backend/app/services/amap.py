"""高德 Web 服务代理：驾车规划 + 限行区真实边界补种。

等价于 Node 版 src/zone_seed.js 与 amapDriving()。
"""
import asyncio
import json
import logging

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


# ---------------- 限行区补种 ----------------

# 上海外牌禁行区：沪太公路—沪青平公路(G318)—朱枫公路—沪杭公路及苏浙省界所围合区域。
# 注意：不能用 adcode 310000（那是整个上海行政边界，会把全上海涂红，错误）。
# 下面为近似多边形（GCJ-02），边界走向：沪太公路→G318→西岑→朱枫公路→沪杭公路→苏浙省界闭合。
# 坐标如需精修，直接改这里即可（用户为本地摩友，最清楚真实边界）。
SHANGHAI_FOREIGN_BAN = [
    [121.30, 31.65],  # 北：沪太公路 @ 江苏界（太仓）
    [121.27, 31.30],  # 沪太公路 南段（嘉定 外冈）
    [121.05, 31.10],  # 沪青平公路 G318（青浦 赵巷）
    [120.92, 31.05],  # 西岑（G318 沿线）
    [120.95, 30.92],  # 沪杭公路 @ 朱枫公路（东南角）
    [120.95, 30.88],  # 浙江界 @ 枫泾（西南角）
    [120.80, 30.85],  # 苏/浙省界 西侧
    [120.80, 31.00],  # G318 @ 江苏界（吴江 汾湖，西北角）
]

ZONE_DEFS = [
    {"name": "上海外牌禁行区", "type": "外牌", "boundary": [SHANGHAI_FOREIGN_BAN],
     "desc": "外省市号牌摩托禁止在沪太公路—沪青平公路(G318)—朱枫公路—沪杭公路及苏浙省界所围合区域通行（边界道路本身可走）。西岑在禁区内，合法出沪需沿 G318 向西进入江苏吴江。"},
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
    {"name": "嘉兴市区 · 限摩", "type": "限摩", "adcodes": ["330402", "330411"],
     "desc": "嘉兴市区（南湖、秀洲）摩托车限行，含本地与外地牌，主城区普遍受限，过境走外围道路绕行。"},
]

# 已废弃的限行区（旧名/错误边界），同步时删除，避免与新区并存
DEPRECATED_ZONE_NAMES = ["上海全域 · 外牌禁行"]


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
