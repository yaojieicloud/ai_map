"""去处：列表/搜索/筛选/详情/收藏/打卡。"""
from fastapi import APIRouter, Depends, HTTPException

from ..auth import require_auth
from .. import dao
from ..schemas import FavoriteIn, VisitIn

router = APIRouter(prefix="/api", tags=["spots"], dependencies=[Depends(require_auth)])


@router.get("/spots")
async def list_spots(q: str = "", category: str = "", province: str = "", favorited: str = ""):
    return await dao.list_spots(q, category, province, favorited)


@router.get("/spots/stats")
async def stats():
    return await dao.stats()


@router.get("/spots/{sid}")
async def get_spot(sid: int):
    row = await dao.get_spot(sid)
    if not row:
        raise HTTPException(status_code=404, detail="去处不存在")
    return row


@router.put("/spots/{sid}/favorite")
async def set_fav(sid: int, body: FavoriteIn):
    ok = await dao.set_favorite(sid, body.favorited)
    if not ok:
        raise HTTPException(status_code=404, detail="去处不存在")
    return {"ok": True}


@router.post("/spots/{sid}/visits")
async def add_visit(sid: int, body: VisitIn):
    v = await dao.add_visit(sid, body.model_dump())
    if not v:
        raise HTTPException(status_code=404, detail="去处不存在")
    return v


@router.delete("/visits/{vid}")
async def del_visit(vid: int):
    ok = await dao.delete_visit(vid)
    if not ok:
        raise HTTPException(status_code=404, detail="打卡记录不存在")
    return {"ok": True}
