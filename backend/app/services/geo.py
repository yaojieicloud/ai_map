"""几何与里程护栏（纯函数，从 Node 版逐行移植，行为等价）。"""
from math import asin, cos, radians, sin, sqrt

R_EARTH = 6371000.0

# 风景类去处分类（与 spots.category 对齐）
SCENIC = {"湖", "江·河", "山·溪", "古镇"}

# 各模式允许的「总里程 / 起终点直线距离」倍数上限
DETOUR_FACTOR = {"时间优先": 1.35, "风景优先": 1.8, "自定义": 1.6}

# 高德驾车策略：外牌摩旅全程不走高速
#   风景优先 -> 2（不走高速）；时间优先/自定义 -> 7（不走高速且避拥堵）
MODE_STRATEGY = {"时间优先": 7, "风景优先": 2, "自定义": 7}


def haversine(a, b):
    """a,b = [lng,lat] -> 米"""
    to_r = 0.017453292519943295
    d_lat = (b[1] - a[1]) * to_r
    d_lng = (b[0] - a[0]) * to_r
    lat1 = a[1] * to_r
    lat2 = b[1] * to_r
    h = sin(d_lat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(d_lng / 2) ** 2
    return 2 * R_EARTH * asin(min(1.0, sqrt(h)))


def point_seg_m(p, a, b):
    """点到线段最近距离（米）：先转本地米平面再投影，适用于短段。"""
    lat0 = (p[1] + a[1] + b[1]) / 3
    kx = cos(radians(lat0)) * 111320.0
    ky = 110540.0
    P = [p[0] * kx, p[1] * ky]
    A = [a[0] * kx, a[1] * ky]
    B = [b[0] * kx, b[1] * ky]
    dx = B[0] - A[0]
    dy = B[1] - A[1]
    len2 = dx * dx + dy * dy
    if len2 == 0:
        return sqrt((P[0] - A[0]) ** 2 + (P[1] - A[1]) ** 2)
    t = ((P[0] - A[0]) * dx + (P[1] - A[1]) * dy) / len2
    t = max(0.0, min(1.0, t))
    return sqrt((P[0] - (A[0] + t * dx)) ** 2 + (P[1] - (A[1] + t * dy)) ** 2)


def route_scenic_score(polyline, spots, scenic_set, threshold_m):
    """沿线采样：统计距折线 threshold_m 内的去处。"""
    nearby = []
    for s in spots or []:
        sp = [float(s["lng"]), float(s["lat"])]
        mn = float("inf")
        for i in range(len(polyline) - 1):
            d = point_seg_m(sp, polyline[i], polyline[i + 1])
            if d < mn:
                mn = d
            if mn < threshold_m:
                break
        if mn < threshold_m:
            nearby.append(
                {
                    "name": s["name"],
                    "category": s.get("category", ""),
                    "km": round(mn / 1000.0, 1),
                }
            )
    nearby.sort(key=lambda n: n["km"])
    return {
        "count": len(nearby),
        "scenicCount": len([n for n in nearby if n["category"] in scenic_set]),
        "nearby": nearby[:5],
    }


def max_allowed_km(direct_km, mode):
    f = DETOUR_FACTOR.get(mode, 1.6)
    return max(direct_km * f, direct_km + 25)


def plan_path_km(plan):
    """折线总长（km）：起点 → 各途经点 → 终点。"""
    pts = []
    if plan.get("origin"):
        pts.append([float(plan["origin"]["lng"]), float(plan["origin"]["lat"])])
    for w in plan.get("waypoints") or []:
        if w.get("lng") is not None and w.get("lat") is not None:
            pts.append([float(w["lng"]), float(w["lat"])])
    if plan.get("destination"):
        pts.append([float(plan["destination"]["lng"]), float(plan["destination"]["lat"])])
    m = 0.0
    for i in range(len(pts) - 1):
        m += haversine(pts[i], pts[i + 1])
    return m / 1000.0


def corridor_spots(origin, destination, spots, mode, limit=40):
    """候选去处走廊过滤：只保留距「起点→终点」直线段一定半径内的点。"""
    O = [float(origin["lng"]), float(origin["lat"])]
    D = [float(destination["lng"]), float(destination["lat"])]
    direct_km = haversine(O, D) / 1000.0
    scenic_bonus = 1.3 if mode == "风景优先" else 1.0
    radius_km = min(45.0, max(12.0, direct_km * 0.30)) * scenic_bonus
    picked = []
    for s in spots or []:
        P = [float(s["lng"]), float(s["lat"])]
        if not (P[0] == P[0] and P[1] == P[1]):  # NaN 检查
            continue
        off_km = point_seg_m(P, O, D) / 1000.0
        if off_km > radius_km:
            continue
        from_o_km = haversine(O, P) / 1000.0
        to_d_km = haversine(P, D) / 1000.0
        if from_o_km + to_d_km - direct_km > radius_km * 1.6:
            continue
        picked.append((s, off_km, from_o_km))
    picked.sort(key=lambda x: x[2])
    lines = [
        "- "
        + x[0]["name"]
        + "["
        + x[0].get("province", "")
        + "/"
        + x[0].get("category", "")
        + "] ("
        + f"{float(x[0]['lng']):.4f}"
        + ","
        + f"{float(x[0]['lat']):.4f}"
        + ") 距起点约"
        + str(round(x[2]))
        + "km，偏离主线约"
        + str(round(x[1]))
        + "km"
        for x in picked[: limit or 40]
    ]
    return {
        "directKm": direct_km,
        "radiusKm": radius_km,
        "count": len(picked),
        "text": "\n".join(lines)
        or "（走廊内无已知去处，可不设途经点或仅设必要节点）",
    }


def enforce_detour(plan, mode):
    """超出里程上限时，按「绕路增量最大」逐个剔除途经点直到合规。"""
    if not plan.get("origin") or not plan.get("destination"):
        return None
    O = [float(plan["origin"]["lng"]), float(plan["origin"]["lat"])]
    D = [float(plan["destination"]["lng"]), float(plan["destination"]["lat"])]
    direct_km = haversine(O, D) / 1000.0
    max_km = max_allowed_km(direct_km, mode)
    before_km = plan_path_km(plan)
    if before_km <= max_km:
        return {
            "directKm": direct_km,
            "maxKm": max_km,
            "beforeKm": before_km,
            "afterKm": before_km,
            "removed": [],
        }
    removed = []
    wps = list(plan.get("waypoints") or [])
    while wps and plan_path_km({**plan, "waypoints": wps}) > max_km:
        best_idx, best_km = 0, float("inf")
        for i in range(len(wps)):
            trial = wps[:i] + wps[i + 1 :]
            km = plan_path_km({**plan, "waypoints": trial})
            if km < best_km:
                best_km, best_idx = km, i
        removed.append(wps[best_idx].get("name") or ("途经点" + str(best_idx + 1)))
        wps.pop(best_idx)
    plan["waypoints"] = wps
    return {
        "directKm": direct_km,
        "maxKm": max_km,
        "beforeKm": before_km,
        "afterKm": plan_path_km(plan),
        "removed": removed,
    }


def check_waypoints(waypoints, spots):
    """途经点质检：与景点库按名称(归一化)/坐标(<800m)匹配。"""
    def _norm(s):
        return (s or "").replace(" ", "").lower()

    by_name = {_norm(s["name"]): s for s in (spots or [])}
    out = []
    for w in waypoints or []:
        name = w.get("name", "")
        hit = by_name.get(_norm(name))
        if not hit:
            wp = [float(w["lng"]), float(w["lat"])]
            best, bd = None, float("inf")
            for s in spots or []:
                d = haversine(wp, [float(s["lng"]), float(s["lat"])])
                if d < bd:
                    bd, best = d, s
            if best and bd < 800:
                hit = best
        if hit:
            out.append(
                {
                    "name": name,
                    "verified": True,
                    "category": hit.get("category", ""),
                    "scenic": hit.get("category", "") in SCENIC,
                    "offsetM": round(
                        haversine(
                            [float(w["lng"]), float(w["lat"])],
                            [float(hit["lng"]), float(hit["lat"])],
                        )
                    ),
                }
            )
        else:
            out.append({"name": name, "verified": False, "scenic": False})
    return out


def _route_cum(polyline):
    """沿 polyline 的累计里程(米) 数组，cum[0]=0。"""
    cum = [0.0]
    for i in range(len(polyline) - 1):
        cum.append(cum[-1] + haversine(polyline[i], polyline[i + 1]))
    return cum


def _road_cum(cum, polyline, pt):
    """pt 投影到 polyline 后最近的累计里程(米)（段中点近似）。"""
    best = 0.0
    best_d = float("inf")
    for i in range(len(polyline) - 1):
        d = point_seg_m(pt, polyline[i], polyline[i + 1])
        c = (cum[i] + cum[i + 1]) / 2.0
        if d < best_d:
            best_d = d
            best = c
    return best


def densify_route(origin, destination, waypoints, polyline, step_km=5.0, max_points=400):
    """沿高德真实驾车路线 polyline 加密途经点，防止跳高德后因途经点稀疏而偏航。

    - 必含 LLM 规划的『真实途经点』(锚点，通常为必经去处/关联路段)。
    - 其余路段按约 step_km 沿 polyline 取样补点。
    - 总数截断到 max_points（高德深链 vian ≤16 硬上限）。
    - 仅返回中间途经点（不含起终点）。
    """
    if not polyline or len(polyline) < 2:
        return [
            {"lng": round(float(w["lng"]), 6), "lat": round(float(w["lat"]), 6)}
            for w in (waypoints or [])
            if w.get("lng") is not None and w.get("lat") is not None
        ][:max_points]

    cum = _route_cum(polyline)
    step = max(1.0, step_km) * 1000.0

    # 沿路每 step 取一个采样点（线性插值）
    samples = []
    target = step
    i = 1
    while target < cum[-1]:
        while i < len(cum) and cum[i] < target:
            i += 1
        if i >= len(cum):
            break
        a = polyline[i - 1]
        b = polyline[i]
        ca = cum[i - 1]
        cb = cum[i]
        t = (target - ca) / (cb - ca) if cb > ca else 0.0
        samples.append([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t])
        target += step

    # 锚点（LLM 真实途经点）
    anchors = [
        [float(w["lng"]), float(w["lat"])]
        for w in (waypoints or [])
        if w.get("lng") is not None and w.get("lat") is not None
    ]

    def road_c(p):
        return _road_cum(cum, polyline, p)

    # 合并锚点与采样点，去重，按沿路里程排序（保证升序，高德要求）
    all_pts = [(p, True) for p in anchors] + [(p, False) for p in samples]
    kept = []
    for p, is_anchor in all_pts:
        if any(haversine(s, p) < 200 for s, _ in kept):
            continue
        kept.append((p, is_anchor))
    kept.sort(key=lambda x: road_c(x[0]))

    # 超出上限时优先保锚点（关联/必经路段），采样点均匀抽稀
    if len(kept) > max_points:
        anchors_kept = [x for x in kept if x[1]]
        samples_kept = [x for x in kept if not x[1]]
        need = max_points - len(anchors_kept)
        if need > 0 and samples_kept:
            stride = max(1, len(samples_kept) // need)
            chosen = samples_kept[::stride][:need]
        else:
            chosen = []
        kept = anchors_kept + chosen
        kept.sort(key=lambda x: road_c(x[0]))

    return [{"lng": round(p[0], 6), "lat": round(p[1], 6)} for p, _ in kept]


def point_in_polygon(pt, ring):
    x, y = pt[0], pt[1]
    inside = False
    n = len(ring)
    j = n - 1
    for i in range(n):
        xi, yi = ring[i][0], ring[i][1]
        xj, yj = ring[j][0], ring[j][1]
        intersect = ((yi > y) != (yj > y)) and (
            x < (xj - xi) * (y - yi) / (yj - yi) + xi
        )
        if intersect:
            inside = not inside
        j = i
    return inside


def soft_remind(plan, zones):
    """护栏软提醒：路线点落入禁摩/禁行区多边形则命中。"""
    pts = []
    if plan.get("origin"):
        pts.append({"role": "起点", "p": [float(plan["origin"]["lng"]), float(plan["origin"]["lat"])], "name": plan["origin"].get("name")})
    if plan.get("destination"):
        pts.append({"role": "终点", "p": [float(plan["destination"]["lng"]), float(plan["destination"]["lat"])], "name": plan["destination"].get("name")})
    for w in plan.get("waypoints") or []:
        pts.append({"role": "途经点", "p": [float(w["lng"]), float(w["lat"])], "name": w.get("name")})
    hits = []
    for z in zones or []:
        rings = z.get("boundary") if isinstance(z.get("boundary"), list) else []
        for pt in pts:
            if any(r and len(r) >= 3 and point_in_polygon(pt["p"], r) for r in rings):
                hits.append(
                    {
                        "zone": z.get("name"),
                        "type": z.get("type"),
                        "point": pt["role"] + "：" + (pt["name"] or ""),
                    }
                )
    return hits
