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

ZONE_DEFS = [
    {"name": "上海全域 · 外牌禁行", "type": "外牌", "adcodes": ["310000"],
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
]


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
    if not KEY():
        logger.warning("[zone_seed] 缺少 AMAP_WEB_KEY，跳过限行区补种")
        return {"skipped": True}
    if not force:
        cur = await dao.list_zones()
        if cur:
            return {"skipped": True, "count": len(cur)}

    ok = 0
    for defn in ZONE_DEFS:
        try:
            boundary = []
            names = []
            for ad in defn["adcodes"]:
                bd = await _fetch_boundary(ad)
                names.append(bd["name"])
                boundary.extend(bd["polys"])
                await asyncio.sleep(0.35)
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


async def seed_zones_if_empty():
    return await seed_zones(False)


async def seed_zones_force():
    return await seed_zones(True)
