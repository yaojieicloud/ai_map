"""FastAPI 入口：静态托管 + 启动钩子（建表/种子/限行区补种/清理残留任务）。"""
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from .config import settings
from .db import init_db
from .routers import auth, config, driving, plan, routes, spots, zones
from .services import amap

STATIC_DIR = os.path.join(os.path.dirname(__file__), "..", "static")


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    # 限行区补种（最佳努力，不阻塞启动）
    try:
        res = await amap.seed_zones_if_empty()
        print("[启动] 限行区补种:", res)
    except Exception as e:  # noqa: BLE001
        print("[启动] 限行区补种失败（可稍后手动）:", e)
    yield


app = FastAPI(title="ai_map", version="2.0.0", lifespan=lifespan)

if settings.cors_origins:
    origins = [o.strip() for o in settings.cors_origins.split(",") if o.strip()]
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

for r in (auth, config, spots, zones, routes, plan, driving):
    app.include_router(r.router)

if os.path.isdir(STATIC_DIR):
    # 前端为 hash 路由，服务器只需托管静态文件（无需 SPA fallback）
    app.mount("/", StaticFiles(directory=STATIC_DIR, html=True), name="spa")
