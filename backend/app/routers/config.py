"""公开配置端点：下发前端所需的高德 JS Key（不下发服务端 AMAP_WEB_KEY）。"""
from fastapi import APIRouter

from ..config import settings

router = APIRouter(prefix="/api", tags=["config"])


@router.get("/config")
async def get_config():
    return {
        "amapJsKey": settings.amap_js_key,
        "amapJsSecurity": settings.amap_js_security,
    }
