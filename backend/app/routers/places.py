"""地点输入提示（联想）：供规划页起终点文本框使用。"""
from fastapi import APIRouter, Depends, HTTPException, Query

from ..auth import require_auth
from ..services import amap

router = APIRouter(prefix="/api", tags=["places"], dependencies=[Depends(require_auth)])


@router.get("/places/suggest")
async def suggest(
    keywords: str = Query(..., min_length=1, description="用户输入的地点关键字"),
    location: str | None = Query(None, description="就近参考点 lng,lat（可选）"),
    city: str | None = Query(None, description="限定城市（可选）"),
):
    """高德输入提示联想：返回名称+地址+经纬度，供用户点选后精确规划。"""
    try:
        return await amap.input_tips(keywords, location=location, city=city)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"联想失败: {e}")
