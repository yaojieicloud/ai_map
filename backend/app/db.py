import asyncio
import json
import os
import sqlite3
from pathlib import Path

from sqlalchemy import text
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from .config import settings
from .models import Base, BanZone, Spot

DEFAULT_DB = settings.db_path or os.path.join(os.getcwd(), "data", "spots.db")
DB_PATH = DEFAULT_DB
# 异步引擎（aiosqlite）
engine = create_async_engine(f"sqlite+aiosqlite:///{DB_PATH}", echo=False, future=True)
SessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


def _legacy_candidates() -> list[str]:
    cands = []
    if settings.legacy_db_path:
        cands.append(settings.legacy_db_path)
    here = Path(__file__).resolve().parent  # backend/app
    repo_data = here.parents[1] / "data" / "spots.db"  # backend/../data
    cands.append(str(repo_data))
    cands.append("/opt/moto-map/data/spots.db")
    cands.append(os.path.join(os.getcwd(), "data", "spots.db"))
    seen = set()
    out = []
    for c in cands:
        if c and c not in seen and os.path.exists(c):
            seen.add(c)
            out.append(c)
    return out


async def init_db() -> None:
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    # 老库补列（create_all 不会给已存在的表加列）
    try:
        async with engine.begin() as conn:
            await conn.execute(
                text("ALTER TABLE routes ADD COLUMN nav_waypoints TEXT DEFAULT '[]'")
            )
    except Exception:
        pass
    await seed_spots()
    await migrate_or_seed_zones()
    await fail_stale_plan_jobs()


async def seed_spots() -> dict:
    seed_path = Path(__file__).resolve().parent.parent / "seed" / "spots.json"
    async with SessionLocal() as s:
        cnt = (await s.execute(text("SELECT COUNT(*) FROM spots"))).scalar()
        if cnt and cnt > 0:
            return {"seeded": False, "count": cnt}
        if not seed_path.exists():
            return {"seeded": False, "count": 0}
        rows = json.loads(seed_path.read_text(encoding="utf-8"))
        objs = [
            Spot(
                name=r.get("name", ""),
                lat=float(r.get("lat")),
                lng=float(r.get("lng")),
                province=r.get("province", ""),
                category=r.get("category", "其他"),
                description=r.get("description", ""),
                addr=r.get("addr", ""),
                verified=bool(r.get("verified", 0)),
            )
            for r in rows
        ]
        s.add_all(objs)
        await s.commit()
        return {"seeded": True, "count": len(objs)}


async def migrate_or_seed_zones() -> dict:
    """优先从旧库迁移 ban_zones（保留已校正多边形），读不到再退回高德补种标记。"""
    async with SessionLocal() as s:
        cnt = (await s.execute(text("SELECT COUNT(*) FROM ban_zones"))).scalar()
        if cnt and cnt > 0:
            return {"migrated": False, "count": cnt, "source": "existing"}
    # 尝试从旧 node:sqlite 文件迁移
    for path in _legacy_candidates():
        try:
            rows = _read_legacy_zones(path)
        except Exception:
            rows = []
        if rows:
            async with SessionLocal() as s:
                for z in rows:
                    s.add(
                        BanZone(
                            name=z["name"],
                            type=z.get("type", "限摩"),
                            adcodes=z.get("adcodes", "[]"),
                            boundary=z.get("boundary", "[]"),
                            desc=z.get("desc", ""),
                        )
                    )
                await s.commit()
            return {"migrated": True, "count": len(rows), "source": path}
    # 都读不到：标记需补种（amap 拉取在 services.amap 启动时触发）
    return {"migrated": False, "count": 0, "source": "none"}


def _read_legacy_zones(path: str) -> list[dict]:
    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        con.row_factory = sqlite3.Row
        cur = con.execute(
            "SELECT name,type,adcodes,boundary,desc FROM ban_zones"
        )
        return [dict(r) for r in cur.fetchall()]
    finally:
        con.close()


async def fail_stale_plan_jobs() -> int:
    async with SessionLocal() as s:
        res = await s.execute(
            text(
                "UPDATE plan_jobs SET status='error', step='失败', error='服务重启，任务已中断，请重新规划', updated_at=:u "
                "WHERE status='running'"
            ),
            {"u": datetime_now()},
        )
        await s.commit()
        return res.rowcount


def datetime_now() -> str:
    from datetime import datetime

    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
