"""数据访问层：与 Node 版 db.js 等价，全部 async（aiosqlite）。"""
import json
from datetime import datetime

from sqlalchemy import text

from .db import SessionLocal
from .models import Route, Spot, Visit

_ROW = lambda r: dict(r._mapping)


def _now() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


async def list_spots(q="", category="", province="", favorited=""):
    where, args = [], []
    if q:
        where.append("(name LIKE ? OR province LIKE ? OR category LIKE ? OR description LIKE ? OR addr LIKE ?)")
        like = f"%{q}%"
        args += [like, like, like, like, like]
    if category and category != "all":
        where.append("category = ?")
        args.append(category)
    if province and province != "all":
        where.append("province = ?")
        args.append(province)
    if favorited == "1":
        where.append("favorited = 1")
    sql = """
        SELECT s.*,
               (SELECT COUNT(*) FROM visits v WHERE v.spot_id = s.id) AS visit_count,
               (SELECT MAX(v.visited_on) FROM visits v WHERE v.spot_id = s.id) AS last_visit
        FROM spots s
    """
    if where:
        sql += " WHERE " + " AND ".join(where)
    sql += " ORDER BY s.id"
    async with SessionLocal() as s:
        res = await s.execute(text(sql), args)
        return [_ROW(r) for r in res]


async def get_spot(id):
    async with SessionLocal() as s:
        r = (
            await s.execute(
                text(
                    "SELECT s.*, (SELECT COUNT(*) FROM visits v WHERE v.spot_id=s.id) AS visit_count "
                    "FROM spots s WHERE s.id=:id"
                ),
                {"id": id},
            )
        ).first()
        if not r:
            return None
        row = _ROW(r)
        row["visits"] = await list_visits(id)
        return row


async def list_visits(spot_id):
    async with SessionLocal() as s:
        res = await s.execute(
            text("SELECT * FROM visits WHERE spot_id=:id ORDER BY visited_on DESC, id DESC"),
            {"id": spot_id},
        )
        return [_ROW(r) for r in res]


async def set_favorite(id, favorited):
    async with SessionLocal() as s:
        res = await s.execute(
            text("UPDATE spots SET favorited=:f, updated_at=:t WHERE id=:id"),
            {"f": 1 if favorited else 0, "t": _now(), "id": id},
        )
        await s.commit()
        return res.rowcount > 0


async def add_visit(spot_id, data):
    async with SessionLocal() as s:
        ex = (await s.execute(text("SELECT 1 FROM spots WHERE id=:id"), {"id": spot_id})).first()
        if not ex:
            return None
        res = await s.execute(
            text(
                "INSERT INTO visits (spot_id, visited_on, distance, weather, note) "
                "VALUES (:id, :vo, :d, :w, :n)"
            ),
            {
                "id": spot_id,
                "vo": data.get("visited_on"),
                "d": data.get("distance"),
                "w": data.get("weather", ""),
                "n": data.get("note", ""),
            },
        )
        vid = res.lastrowid
        await s.commit()
        r = (await s.execute(text("SELECT * FROM visits WHERE id=:id"), {"id": vid})).first()
        return _ROW(r)


async def delete_visit(visit_id):
    async with SessionLocal() as s:
        res = await s.execute(text("DELETE FROM visits WHERE id=:id"), {"id": visit_id})
        await s.commit()
        return res.rowcount > 0


async def stats():
    async with SessionLocal() as s:
        total = (await s.execute(text("SELECT COUNT(*) FROM spots"))).scalar()
        fav = (await s.execute(text("SELECT COUNT(*) FROM spots WHERE favorited=1"))).scalar()
        visited = (
            await s.execute(text("SELECT COUNT(DISTINCT spot_id) FROM visits"))
        ).scalar()
        visit_count = (await s.execute(text("SELECT COUNT(*) FROM visits"))).scalar()
        km = (await s.execute(text("SELECT COALESCE(SUM(distance),0) FROM visits"))).scalar()
        return {
            "total": total or 0,
            "favorited": fav or 0,
            "visitedSpots": visited or 0,
            "visitCount": visit_count or 0,
            "totalKm": float(km or 0),
        }


async def list_zones():
    async with SessionLocal() as s:
        res = await s.execute(
            text("SELECT id,name,type,boundary,desc FROM ban_zones ORDER BY id")
        )
        out = []
        for r in res:
            row = _ROW(r)
            try:
                row["boundary"] = json.loads(row["boundary"] or "[]")
            except Exception:
                row["boundary"] = []
            out.append(row)
        return out


async def delete_zone(name):
    async with SessionLocal() as s:
        await s.execute(text("DELETE FROM ban_zones WHERE name=:n"), {"n": name})
        await s.commit()


async def upsert_zone(data):
    async with SessionLocal() as s:
        ex = (
            await s.execute(text("SELECT id FROM ban_zones WHERE name=:n"), {"n": data["name"]})
        ).first()
        if ex:
            await s.execute(
                text(
                    "UPDATE ban_zones SET type=:t, adcodes=:a, boundary=:b, desc=:d, updated_at=:u WHERE id=:id"
                ),
                {
                    "t": data.get("type", "限摩"),
                    "a": json.dumps(data.get("adcodes", []), ensure_ascii=False),
                    "b": json.dumps(data.get("boundary", []), ensure_ascii=False),
                    "d": data.get("desc", ""),
                    "u": _now(),
                    "id": ex.id,
                },
            )
            await s.commit()
            return ex.id
        res = await s.execute(
            text(
                "INSERT INTO ban_zones (name, type, adcodes, boundary, desc, created_at, updated_at) "
                "VALUES (:n,:t,:a,:b,:d,:c,:u)"
            ),
            {
                "n": data["name"],
                "t": data.get("type", "限摩"),
                "a": json.dumps(data.get("adcodes", []), ensure_ascii=False),
                "b": json.dumps(data.get("boundary", []), ensure_ascii=False),
                "d": data.get("desc", ""),
                "c": _now(),
                "u": _now(),
            },
        )
        await s.commit()
        return res.lastrowid


# ---------------- 路线收藏 ----------------
async def list_routes():
    async with SessionLocal() as s:
        # 必须带上 origin/destination/waypoints：前端展开路线详情与分段导航要用。
        # 曾漏查这三列导致收藏路线展开后只有占位起点/终点、无分段按钮。
        res = await s.execute(
            text(
                "SELECT id, name, mode, created_at, origin, destination, waypoints, "
                "json_array_length(waypoints) AS wp_count, nav_waypoints "
                "FROM routes ORDER BY id DESC"
            )
        )
        rows = [_ROW(r) for r in res]
        for r in rows:
            r["origin"] = _json(r.get("origin"), None)
            r["destination"] = _json(r.get("destination"), None)
            r["waypoints"] = _json(r.get("waypoints"), [])
            r["navWaypoints"] = _json(r.get("nav_waypoints"), [])
        return rows


async def get_route(id):
    async with SessionLocal() as s:
        r = (await s.execute(text("SELECT * FROM routes WHERE id=:id"), {"id": id})).first()
        if not r:
            return None
        row = _ROW(r)
        row["origin"] = _json(row["origin"], None)
        row["destination"] = _json(row["destination"], None)
        row["waypoints"] = _json(row["waypoints"], [])
        row["navWaypoints"] = _json(row.get("nav_waypoints"), [])
        return row


async def save_route(data):
    async with SessionLocal() as s:
        res = await s.execute(
            text(
                "INSERT INTO routes (name, origin, destination, waypoints, nav_waypoints, mode) "
                "VALUES (:n,:o,:d,:w,:nw,:m)"
            ),
            {
                "n": str(data.get("name") or "未命名路线"),
                "o": json.dumps(data.get("origin") or None, ensure_ascii=False),
                "d": json.dumps(data.get("destination") or None, ensure_ascii=False),
                "w": json.dumps(data.get("waypoints") or [], ensure_ascii=False),
                "nw": json.dumps(data.get("navWaypoints") or [], ensure_ascii=False),
                "m": str(data.get("mode") or "风景优先"),
            },
        )
        vid = res.lastrowid
        await s.commit()
        return await get_route(vid)


async def update_route(id, data):
    async with SessionLocal() as s:
        ex = (await s.execute(text("SELECT 1 FROM routes WHERE id=:id"), {"id": id})).first()
        if not ex:
            return None
        await s.execute(
            text(
                "UPDATE routes SET name=:n, origin=:o, destination=:d, waypoints=:w, "
                "nav_waypoints=:nw, mode=:m, updated_at=:u WHERE id=:id"
            ),
            {
                "n": str(data.get("name") or "未命名路线"),
                "o": json.dumps(data.get("origin") or None, ensure_ascii=False),
                "d": json.dumps(data.get("destination") or None, ensure_ascii=False),
                "w": json.dumps(data.get("waypoints") or [], ensure_ascii=False),
                "nw": json.dumps(data.get("navWaypoints") or [], ensure_ascii=False),
                "m": str(data.get("mode") or "风景优先"),
                "u": _now(),
                "id": id,
            },
        )
        await s.commit()
        return await get_route(id)


async def delete_route(id):
    async with SessionLocal() as s:
        res = await s.execute(text("DELETE FROM routes WHERE id=:id"), {"id": id})
        await s.commit()
        return res.rowcount > 0


# ---------------- 规划任务（后台异步） ----------------
async def create_plan_job(request):
    async with SessionLocal() as s:
        t = _now()
        res = await s.execute(
            text(
                "INSERT INTO plan_jobs (status, request, result, error, step, created_at, updated_at) "
                "VALUES ('running', :r, 'null', '', :st, :t, :t)"
            ),
            {"r": json.dumps(request or {}, ensure_ascii=False), "st": "已受理，正在调用 LLM 规划", "t": t},
        )
        vid = res.lastrowid
        await s.commit()
        return await get_plan_job(vid)


async def get_plan_job(id):
    async with SessionLocal() as s:
        r = (await s.execute(text("SELECT * FROM plan_jobs WHERE id=:id"), {"id": id})).first()
        if not r:
            return None
        row = _ROW(r)
        row["request"] = _json(row["request"], {})
        row["result"] = _json(row["result"], None)
        return row


async def latest_plan_job():
    async with SessionLocal() as s:
        r = (await s.execute(text("SELECT id FROM plan_jobs ORDER BY id DESC LIMIT 1"))).first()
        if not r:
            return None
        return await get_plan_job(r.id)


async def clear_latest_plan_job():
    """清空重规划：把最近一次任务标记为 cleared，使刷新后 restore() 不再恢复路线。"""
    async with SessionLocal() as s:
        r = (await s.execute(text("SELECT id FROM plan_jobs ORDER BY id DESC LIMIT 1"))).first()
        if not r:
            return
        await s.execute(
            text(
                "UPDATE plan_jobs SET status='cleared', result='null', step='已清空', updated_at=:u WHERE id=:id"
            ),
            {"u": _now(), "id": r.id},
        )
        await s.commit()


async def set_plan_job_step(id, step):
    async with SessionLocal() as s:
        await s.execute(
            text("UPDATE plan_jobs SET step=:st, updated_at=:u WHERE id=:id"),
            {"st": str(step or ""), "u": _now(), "id": id},
        )
        await s.commit()


async def finish_plan_job(id, result):
    async with SessionLocal() as s:
        await s.execute(
            text("UPDATE plan_jobs SET status='done', result=:r, step='已完成', updated_at=:u WHERE id=:id"),
            {"r": json.dumps(result or None, ensure_ascii=False), "u": _now(), "id": id},
        )
        await s.commit()
        return await get_plan_job(id)


async def fail_plan_job(id, message):
    async with SessionLocal() as s:
        await s.execute(
            text("UPDATE plan_jobs SET status='error', error=:e, step='失败', updated_at=:u WHERE id=:id"),
            {"e": str(message or "未知错误"), "u": _now(), "id": id},
        )
        await s.commit()
        return await get_plan_job(id)


def _json(s, fallback):
    try:
        v = json.loads(s)
        return fallback if v is None else v
    except Exception:
        return fallback
