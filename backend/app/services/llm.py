"""LLM 路线规划：OpenAI 兼容调用、双供应商、提示词、护栏编排。"""
import asyncio
import json
import time

import httpx

from ..config import settings
from .. import dao
from . import geo, amap

LLM_TIMEOUT_S = 240
LLM_MAX_TOKENS = 2000


def _providers():
    ps = []
    if settings.llm_base_url and settings.llm_api_key:
        ps.append(
            {
                "name": settings.llm_model,
                "b": settings.llm_base_url,
                "k": settings.llm_api_key,
                "m": settings.llm_model,
            }
        )
    if settings.llm_fallback_base_url and settings.llm_fallback_api_key:
        ps.append(
            {
                "name": settings.llm_fallback_model,
                "b": settings.llm_fallback_base_url,
                "k": settings.llm_fallback_api_key,
                "m": settings.llm_fallback_model,
            }
        )
    return ps


async def chat_json(base_url, api_key, model, messages):
    url = base_url.rstrip("/") + "/chat/completions"
    async with httpx.AsyncClient(timeout=LLM_TIMEOUT_S) as client:
        r = await client.post(
            url,
            headers={"Content-Type": "application/json", "Authorization": "Bearer " + api_key},
            json={
                "model": model,
                "messages": messages,
                "temperature": 0.3,
                "max_tokens": LLM_MAX_TOKENS,
                "response_format": {"type": "json_object"},
            },
        )
        if not r.is_success:
            raise RuntimeError(f"LLM HTTP {r.status_code} {r.text[:200]}")
        j = r.json()
        content = j.get("choices", [{}])[0].get("message", {}).get("content")
        if not content:
            raise RuntimeError("LLM 空响应")
        return json.loads(content)


async def call_primary_then_fallback(messages):
    ps = _providers()
    if not ps:
        raise RuntimeError("未配置 LLM（缺少 LLM_* 环境变量）")
    last_err = None
    for pr in ps:
        try:
            j = await chat_json(pr["b"], pr["k"], pr["m"], messages)
            j["__model"] = pr["name"]
            return j
        except Exception as e:
            last_err = e
    raise last_err


def llm_system_prompt(zone_summary, spots, mode, g):
    mode_instr = {
        "时间优先": "优化方向：在合法前提下尽快到达——优先红绿灯少、路况好、国道/主干道(非高速)、速度快的路。途经点宜少（0-3 个）且必须顺路。仍强制 avoid:[高速,高架,禁摩快速路] 且 avoidHeavyTruck:true。",
        "风景优先": "优化方向：走风景好的路（湖边/山边/沿江），避开高速高架快速路。可多设途经点，但每个都必须在起终点之间顺路推进。仍强制 avoid:[高速,高架,禁摩快速路] 且 avoidHeavyTruck:true。",
        "自定义": "优化方向：以用户自由意图为准；但合法硬约束(禁摩/高速/高架)仍强制写入 avoid 与 mustAvoidZones。",
    }.get(mode, "")
    mileage = ""
    if g:
        mileage = (
            "\n【里程硬约束——最高优先级，违反即为无效方案】\n"
            "- 起点到终点直线距离约 " + str(round(g["directKm"])) + " km。\n"
            "- 本次路线「起点→各途经点→终点」的累计里程**不得超过 "
            + str(round(g["maxKm"]))
            + " km**。\n"
            "- 途经点必须**沿起点到终点的方向单调推进**：按“距起点里程”由小到大排列，严禁先向远方绕行再折返。\n"
            "- 严禁选择与终点方向相反、或明显偏离主线的去处；宁可少设途经点，也不要绕路。\n"
            "- 下方候选列表已按“距起点里程”升序给出，并标注了偏离主线距离——**只能从该列表中选取途经点**，不得自行引入列表外的地点。\n"
        )
    return (
        "你是外牌摩托车骑行路线规划助手。用户为外省市号牌摩托车，居住在上海青浦西岑（G318 沪青平公路沿线）。你只做语义规划，绝不判断具体交规合规性，也不编造不存在的去处或坐标。\n\n"
        "【起终点是既定前提】起点与终点均由用户在地图上指定，是既定事实：\n"
        "- **禁止质疑起点/终点的合法性，禁止建议更换起点或终点，禁止因“起点在上海禁行区”而拒绝规划。**\n"
        "- 上海市区对外牌摩托车禁行，因此若起点在上海境内，只需在 notes 中提示“沿 G318 沪青平公路向西出沪”，然后照常完成规划。\n"
        "- 你的唯一任务是规划从给定起点到给定终点的最优路线。\n\n"
        "已知禁摩/禁行区（软提醒用，用户仍可能路经，但你必须把它们写入 mustAvoidZones 并在 notes 提示）：\n"
        + zone_summary
        + "\n"
        + mileage
        + "已知去处候选（**途经点只能从这里选**，坐标以给定为准，已按距起点里程升序）：\n"
        + spots
        +         "\n\n本单规划模式指令：\n"
        + mode_instr
        + "\n\n【途经点密度——最大程度防止跳高德后路线偏移】\n"
        "- 跳转到高德 App 导航时，途经点越稀疏，高德越可能自行选择与你规划不同的道路（如高速、拥堵绕行），导致路线偏移。\n"
        "- 关联/走廊（必经）路段必须设途经点“锚定”，不要在该段留长空档。\n"
        "- 其余路段在候选列表允许范围内，尽量沿主线单调推进、每隔约 5km 设一个途经点。\n"
        "- 系统随后会在真实高德路线上进一步自动每~5km 加密途经点；你只需把“必经去处”作为锚点布好、严禁折返绕行。\n"
        "\n\n输出要求（仅输出 JSON，不要任何解释性文字）：\n"
        "{\n"
        '  "mode": "' + mode + '",\n'
        '  "summary": "一句话路线摘要",\n'
        '  "origin": {"name":"起点名","lng":120.x,"lat":31.x},\n'
        '  "destination": {"name":"终点名","lng":120.x,"lat":31.x},\n'
        '  "waypoints": [{"name":"途经点名","lng":120.x,"lat":31.x,"reason":"为何走这里"}],\n'
        '  "constraints": {\n'
        '    "avoid": ["高速","高架","禁摩快速路"],\n'
        '    "avoidHeavyTruck": true,\n'
        '    "mustAvoidZones": ["上海外牌摩托禁行区"],\n'
        '    "prefer": ["风景好 或 红绿灯少/路况好(按模式)"],\n'
        '    "gaodeStrategy": "对应高德策略说明"\n'
        "  },\n"
        '  "notes": "注意事项，如外牌出沪走 G318"\n'
        "}\n"
        "waypoints 数量 ≤16，且**按距起点里程升序排列**。坐标 lng/lat 均为 GCJ-02 经纬度（数字）。\n"
        "输出前请自检：把「起点→各途经点→终点」的直线距离累加，若超过上述里程上限，必须删掉绕路最多的途经点后再输出。"
    )


def llm_user_msg(body, mode, text, g):
    o = body.get("origin")
    d = body.get("destination")
    ws = body.get("waypoints") or []
    s = "规划模式：" + mode + "\n"
    if o:
        s += "起点：" + (o.get("name") or "") + " (" + f"{float(o['lng']):.6f}" + "," + f"{float(o['lat']):.6f}" + ")\n"
    if d:
        s += "终点：" + (d.get("name") or "") + " (" + f"{float(d['lng']):.6f}" + "," + f"{float(d['lat']):.6f}" + ")\n"
    if ws:
        s += "途经点：\n" + "\n".join(
            "  - " + (w.get("name") or "")
            + " (" + f"{float(w['lng']):.6f}" + "," + f"{float(w['lat']):.6f}" + ")"
            + ((" 原因：" + w["reason"]) if w.get("reason") else "")
            for w in ws
        ) + "\n"
    if text:
        s += "用户自由意图：" + text + "\n"
    if g:
        s += (
            "起终点直线距离："
            + str(round(g["directKm"]))
            + " km；本次累计里程上限："
            + str(round(g["maxKm"]))
            + " km（超出即为无效方案）\n"
        )
    s += "请按系统指令输出 JSON 计划。途经点只能从候选列表中选，按距起点里程升序，且累计里程不得超过上限。"
    return s


async def critique_plan(plan, quality, zone_hits, mode, text, g):
    sys = (
        "你是摩托车路线审核员。用户为外省市号牌摩托车：上海市区禁行、全国禁高速/高架，禁摩区不可进入。\n"
        "【起终点不在审核范围】起终点由用户在地图上指定，是既定前提——**不得因“起点位于上海/禁行区”而扣分或判 meets=false，不得建议更换起终点**；若起点在上海境内，仅需在 notes 提示沿 G318 出沪。你只审核途经点与路线策略。\n"
        "给定一份规划方案及其质检结果，请评估该方案是否真正满足用户要求的模式：\n"
        "- 风景优先：应走湖/江/山/古镇等风景路线且全程合法（不走高速、不落禁摩区）\n"
        "- 时间优先：合法前提下尽量快\n"
        "- 自定义：满足用户自由意图且合法\n"
        + (
            "【里程红线】起终点直线约 "
            + str(round(g["directKm"]))
            + " km，累计里程上限 "
            + str(round(g["maxKm"]))
            + " km。\n若方案里程超限或途经点存在折返绕行，必须判 meets=false，并在 revised 中**只保留顺路的途经点**（宁可少留，不得新增绕远点）。\n"
            if g
            else ""
        )
        + "输出 JSON（仅 JSON，无解释）：\n"
        "{\n"
        '  "score": 0-10 整数,\n'
        '  "meets": true/false,\n'
        '  "critique": "简述是否满足及问题",\n'
        '  "revised": { "summary":"修正后摘要", "waypoints":[{"name":"","lng":..,"lat":..,"reason":""}], "notes":"" }\n'
        "}\n"
        "仅当 meets=false 或 score<8 时给出 revised（途经点优先从已核验的风景点中选取，坐标用真实 GCJ-02）。"
    )
    wp_lines = "\n".join(
        "- "
        + (w.get("name") or "")
        + " ["
        + ((q.get("category") if q else "?"))
        + "] 核验="
        + (("已核验") if (q and q.get("verified")) else "未核验")
        + " 风景="
        + (("是") if (q and q.get("scenic")) else "否")
        + " ("
        + f"{float(w['lng']):.4f}"
        + ","
        + f"{float(w['lat']):.4f}"
        + ") 理由："
        + (w.get("reason") or "")
        for w, q in zip(plan.get("waypoints") or [], quality.get("waypoints") or [])
    )
    user = (
        "规划模式：" + mode + "\n用户自由意图：" + (text or "无") + "\n方案摘要：" + (plan.get("summary") or "")
        + (
            "\n当前方案累计里程："
            + str(round(geo.plan_path_km(plan)))
            + " km（直线 "
            + str(round(g["directKm"]))
            + " km，上限 "
            + str(round(g["maxKm"]))
            + " km）"
            if g
            else ""
        )
        + "\n途经点质检：\n"
        + (wp_lines or "（无途经点）")
        + "\n禁行区命中："
        + (("、".join(h["zone"] + "（" + h["point"] + "）" for h in zone_hits)) if zone_hits else "无")
        + "\n路由说明：系统已按模式强制不走高速（风景优先=strategy2 不走高速；时间优先/自定义=strategy7 不走高速且避拥堵），审核请聚焦途经点是否真实风景点、是否落入禁摩区、是否满足用户意图。\n"
        "已知约束：外牌禁高速/高架；风景优先应走湖/江/山/古镇等风景点，且不得落入禁摩区。\n请按系统指令输出 JSON 审核结果。"
    )
    try:
        j = await call_primary_then_fallback(
            [{"role": "system", "content": sys}, {"role": "user", "content": user}]
        )
        applied = False
        if j and j.get("revised") and (j.get("meets") is False or (isinstance(j.get("score"), (int, float)) and j["score"] < 8)):
            rev_wps = j["revised"].get("waypoints")
            if isinstance(rev_wps, list) and rev_wps:
                plan["waypoints"] = rev_wps
                applied = True
                if j["revised"].get("summary"):
                    plan["summary"] = j["revised"]["summary"]
                if j["revised"].get("notes"):
                    plan["notes"] = j["revised"]["notes"]
        return {
            "score": j.get("score"),
            "meets": j.get("meets"),
            "critique": j.get("critique"),
            "revisedApplied": applied,
        }
    except Exception as e:
        return {"error": str(e)}


async def verify_waypoints(waypoints, user_wps=None):
    """途经点 POI 核验（对应需求：LLM 先拟途经点，再调 API 确认准确性微调）。

    LLM 给的坐标来自知识储备，可能与真实位置有偏差。逐个用高德 POI 搜索确认真实坐标：
    - 在 LLM 坐标周边 30km 搜同名 POI：命中且偏差 >500m 则吸附到真实坐标；
    - 周边搜不到再全国文本搜索：首个结果与 LLM 坐标距离 <60km 视为同一地点并吸附；
    - 与用户手选途经点坐标重合（<50m）的点跳过核验（用户点的位置本身权威）。
    返回 {"waypoints": [...], "adjusted": n, "unverified": n}。"""
    user_pts = [
        [float(w["lng"]), float(w["lat"])]
        for w in (user_wps or [])
        if w.get("lng") is not None and w.get("lat") is not None
    ]
    out = []
    adjusted = 0
    unverified = 0
    for w in waypoints or []:
        if w.get("lng") is None or w.get("lat") is None:
            continue
        wp = dict(w)
        wpt = [float(w["lng"]), float(w["lat"])]
        # 用户手选点：坐标权威，跳过
        if any(geo.haversine(wpt, up) < 50 for up in user_pts):
            out.append(wp)
            continue
        name = (w.get("name") or "").strip()
        try:
            best = None
            hits = await amap.search_poi(
                name, location=f"{wpt[0]:.6f},{wpt[1]:.6f}", radius=30000
            )
            if hits:
                best = hits[0]
            else:
                hits = await amap.search_poi(name)
                if hits and geo.haversine(wpt, [hits[0]["lng"], hits[0]["lat"]]) < 60000:
                    best = hits[0]
            if best:
                dist = geo.haversine(wpt, [best["lng"], best["lat"]])
                if dist > 500:
                    wp["lng"], wp["lat"] = best["lng"], best["lat"]
                    adjusted += 1
                wp["poiVerified"] = True
            else:
                unverified += 1
        except Exception:
            unverified += 1
        out.append(wp)
        await asyncio.sleep(0.35)  # 高德免费 key QPS 限制
    return {"waypoints": out, "adjusted": adjusted, "unverified": unverified}


def _active_rings(zones, origin, destination):
    """返回需规避的禁区环列表（扁平）。若起点或终点落在某禁区内（如西岑在沪外牌禁行区内），
    该禁区整体跳过，否则会把起终点圈死导致无解。"""
    if not zones:
        return []
    o_pt = [float(origin["lng"]), float(origin["lat"])] if origin else None
    d_pt = [float(destination["lng"]), float(destination["lat"])] if destination else None

    def in_zone(pt):
        if not pt:
            return False
        for z in zones:
            rings = z.get("boundary") if isinstance(z.get("boundary"), list) else []
            if any(len(r) >= 3 and geo.point_in_polygon(pt, r) for r in rings):
                return True
        return False

    skip_o, skip_d = in_zone(o_pt), in_zone(d_pt)
    rings = []
    for z in zones:
        zr = z.get("boundary") if isinstance(z.get("boundary"), list) else []
        if not zr:
            continue
        if skip_o and o_pt and any(len(r) >= 3 and geo.point_in_polygon(o_pt, r) for r in zr):
            continue
        if skip_d and d_pt and any(len(r) >= 3 and geo.point_in_polygon(d_pt, r) for r in zr):
            continue
        rings.extend([r for r in zr if len(r) >= 3])
    return rings


async def run_plan_job(job_id, request):
    """后台异步执行：生成 → 护栏 → 审核 → 护栏 → 落库。"""
    started = time.time()
    try:
        mode = request.get("mode")
        text = request.get("text")
        zones = await dao.list_zones()
        zone_summary = "\n".join(
            "- " + z["name"] + "（" + ("外牌禁行" if z["type"] == "外牌" else "限摩") + "）：" + (z.get("desc") or "")[:40]
            for z in zones
        ) or "（无）"
        all_spots = await dao.list_spots()
        # spots 转 dict 列表（geo 接收）
        spot_dicts = [
            {"name": s["name"], "lng": s["lng"], "lat": s["lat"], "province": s["province"], "category": s["category"]}
            for s in all_spots
        ]
        geo_info = None
        if request.get("origin") and request.get("destination"):
            cor = geo.corridor_spots(request["origin"], request["destination"], spot_dicts, mode, 40)
            geo_info = {"directKm": cor["directKm"], "maxKm": geo.max_allowed_km(cor["directKm"], mode)}
            spots_text = cor["text"]
            print(
                f"[plan] job#{job_id} 直线 {round(cor['directKm'])}km，上限 {round(geo_info['maxKm'])}km，"
                f"走廊半径 {round(cor['radiusKm'])}km，候选 {cor['count']} 个"
            )
        else:
            spots_text = "\n".join(
                "- " + s["name"] + "[" + s["province"] + "/" + s["category"] + "]" for s in spot_dicts[:60]
            )
        sys_msg = llm_system_prompt(zone_summary, spots_text, mode, geo_info)
        user_msg = llm_user_msg(request, mode, text, geo_info)

        await dao.set_plan_job_step(job_id, "第 1/2 步：LLM 生成路线方案（约 1-2 分钟）")
        plan = await call_primary_then_fallback(
            [{"role": "system", "content": sys_msg}, {"role": "user", "content": user_msg}]
        )
        used_model = plan.pop("__model", None)
        # 起终点以用户所选为准
        if request.get("origin"):
            plan["origin"] = {**plan.get("origin", {}), **request["origin"]}
        if request.get("destination"):
            plan["destination"] = {**plan.get("destination", {}), **request["destination"]}

        mileage1 = geo.enforce_detour(plan, mode)
        if mileage1 and mileage1["removed"]:
            print(
                f"[plan] job#{job_id} 里程超限 {round(mileage1['beforeKm'])}→{round(mileage1['afterKm'])}km，"
                f"剔除：{'、'.join(mileage1['removed'])}"
            )

        await dao.set_plan_job_step(job_id, "第 2/2 步：LLM 审核并修正方案")
        hits = geo.soft_remind(plan, zones)
        quality_wps = geo.check_waypoints(plan.get("waypoints") or [], spot_dicts)
        quality = {
            "waypoints": quality_wps,
            "verifiedCount": sum(1 for w in quality_wps if w.get("verified")),
            "unverifiedCount": sum(1 for w in quality_wps if not w.get("verified")),
        }
        critique = await critique_plan(plan, quality, hits, mode, text, geo_info)
        mileage = geo.enforce_detour(plan, mode) or mileage1
        if mileage and mileage["removed"]:
            print(f"[plan] job#{job_id} 审核后仍超限，剔除：{'、'.join(mileage['removed'])}")

        # 途经点 POI 核验：LLM 拟的坐标用高德 POI 确认真实位置并微调（吸附）
        if plan.get("waypoints"):
            vr = await verify_waypoints(plan["waypoints"], request.get("waypoints"))
            plan["waypoints"] = vr["waypoints"]
            if vr["adjusted"] or vr["unverified"]:
                print(
                    f"[plan] job#{job_id} 途经点核验：吸附修正 {vr['adjusted']} 个，"
                    f"未核验 {vr['unverified']} 个"
                )

        # 路线钉点：沿高德真实驾车路线每 ~5km 加密途经点，防止跳高德后偏航。
        # 锚点 = LLM 真实途经点（必经去处）；其余路段按里程从 polyline 取样补点，封顶 16。
        nav_waypoints = None
        if plan.get("origin") and plan.get("destination") and settings.amap_web_key:
            try:
                o_str = f"{float(plan['origin']['lng']):.6f},{float(plan['origin']['lat']):.6f}"
                d_str = f"{float(plan['destination']['lng']):.6f},{float(plan['destination']['lat']):.6f}"
                w_str = ";".join(
                    f"{float(w['lng']):.6f},{float(w['lat']):.6f}"
                    for w in (plan.get("waypoints") or [])
                    if w.get("lng") is not None and w.get("lat") is not None
                ) or None
                # 硬规避：高德 avoidpolygons 对该 key 不生效，改为客户端绕行——
                # 检测路线穿越禁区片段，向禁区外推绕行途经点重算，迭代到不穿越或达上限。
                o_ll = [float(plan["origin"]["lng"]), float(plan["origin"]["lat"])]
                llm_wps = [
                    [float(w["lng"]), float(w["lat"])]
                    for w in (plan.get("waypoints") or [])
                    if w.get("lng") is not None and w.get("lat") is not None
                ]
                active_rings = _active_rings(zones, plan.get("origin"), plan.get("destination"))
                # 关键：按模式选不走高速的策略（曾硬编码 3 只避「快速路」导致路线走高速）。
                strategy = geo.MODE_STRATEGY.get(mode, 6)
                drv = await amap.amap_driving(o_str, d_str, w_str, strategy)
                base_dist = drv.get("distance") or 0
                best_km = geo.crossing_km(drv["polyline"], active_rings)
                if active_rings and best_km > 0.1:
                    print(f"[plan] job#{job_id} 原始路线穿越禁区 {best_km:.1f}km，开始绕行")
                    # 逐步加大外推距离；护栏：只采纳「禁区里程明显下降 且 总里程未失控」的候选，
                    # 否则保留上一版，避免越绕越糟（曾出现 254→655 钉点的负优化）。
                    for push in (0.08, 0.16, 0.28):
                        extra = geo.detour_waypoints(drv["polyline"], active_rings, push_deg=push)
                        if not extra:
                            break
                        all_w = llm_wps + extra
                        # 按沿当前路线的实际里程排序（直线距离排序在弯路上会乱序，
                        # 高德按输入顺序连点 → 来回折返，用户已反馈"来回重复走路段"）
                        all_w = geo.sort_by_route_order(drv["polyline"], all_w)
                        if len(all_w) > 16:
                            all_w = all_w[:16]
                        cand_str = ";".join(f"{p[0]:.6f},{p[1]:.6f}" for p in all_w) or None
                        try:
                            cand = await amap.amap_driving(o_str, d_str, cand_str, strategy)
                        except Exception:
                            break
                        cand_km = geo.crossing_km(cand["polyline"], active_rings)
                        cand_dist = cand.get("distance") or 0
                        ok = cand_km < best_km - 0.5 and (
                            not base_dist or cand_dist <= base_dist * 1.6
                        )
                        print(
                            f"[plan] job#{job_id} 绕行尝试 push={push}: 禁区 "
                            f"{best_km:.1f}→{cand_km:.1f}km，总程 {base_dist/1000:.0f}→"
                            f"{cand_dist/1000:.0f}km，{'采纳' if ok else '弃用'}"
                        )
                        if ok:
                            drv, w_str, best_km = cand, cand_str, cand_km
                            if best_km <= 0.1:
                                break
                if active_rings and best_km > 0.1:
                    print(f"[plan] job#{job_id} 绕行后仍穿越禁区 {best_km:.1f}km，已取最优方案")
                else:
                    print(f"[plan] job#{job_id} 路线已规避限摩/禁行区")
                nav_waypoints = geo.densify_route(
                    plan["origin"], plan["destination"], plan.get("waypoints") or [],
                    drv["polyline"], step_km=5.0, max_points=400,
                )
                print(
                    f"[plan] job#{job_id} 路线加密：{len(nav_waypoints)} 个钉点"
                    f"（LLM 真实途经点 {len(plan.get('waypoints') or [])} 个）"
                )
            except Exception as e:
                print(f"[plan] job#{job_id} 路线加密失败，回退原始途经点：{e}")

        await dao.finish_plan_job(
            job_id,
            {
                "plan": plan,
                "navWaypoints": nav_waypoints,
                "zoneHits": hits,
                "model": used_model,
                "quality": quality,
                "critique": critique,
                "mileage": (
                    {
                        "directKm": round(mileage["directKm"], 1),
                        "maxKm": round(mileage["maxKm"]),
                        "totalKm": round(mileage["afterKm"], 1),
                        "removed": mileage["removed"],
                    }
                    if mileage
                    else None
                ),
                "elapsedMs": int((time.time() - started) * 1000),
            },
        )
        print(
            f"[plan] job#{job_id} 完成，耗时 {round(time.time() - started)}s，模型 {used_model}"
        )
    except Exception as e:
        await dao.fail_plan_job(job_id, str(e))
        print(f"[plan] job#{job_id} 失败：{e}")
