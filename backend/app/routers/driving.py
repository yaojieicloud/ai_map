"""高德驾车代理（含 waypoints + strategy）。"""
from fastapi import APIRouter, Depends, HTTPException, Query

from ..auth import require_auth
from ..services import amap

router = APIRouter(prefix="/api", tags=["driving"], dependencies=[Depends(require_auth)])


@router.get("/driving")
async def driving(
    origin: str = Query(..., description="起点 lng,lat"),
    destination: str = Query(..., description="终点 lng,lat"),
    waypoints: str | None = Query(None, description="途经点 lng,lat|lng,lat"),
    strategy: int | None = Query(None, description="高德驾车策略"),
):
    try:
        return await amap.amap_driving(origin, destination, waypoints, strategy)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"驾车规划失败: {e}")
