"""路线收藏 CRUD。"""
from fastapi import APIRouter, Depends, HTTPException

from ..auth import require_auth
from .. import dao
from ..schemas import RouteIn, RouteUpdate

router = APIRouter(prefix="/api", tags=["routes"], dependencies=[Depends(require_auth)])


@router.get("/routes")
async def list_routes():
    return await dao.list_routes()


@router.post("/routes")
async def save_route(body: RouteIn):
    if not body.destination:
        raise HTTPException(status_code=400, detail="缺少终点 destination")
    return await dao.save_route(body.model_dump())


@router.get("/routes/{rid}")
async def get_route(rid: int):
    r = await dao.get_route(rid)
    if not r:
        raise HTTPException(status_code=404, detail="路线不存在")
    return r


@router.put("/routes/{rid}")
async def update_route(rid: int, body: RouteUpdate):
    if not body.destination:
        raise HTTPException(status_code=400, detail="缺少终点 destination")
    r = await dao.update_route(rid, body.model_dump())
    if not r:
        raise HTTPException(status_code=404, detail="路线不存在")
    return r


@router.delete("/routes/{rid}")
async def delete_route(rid: int):
    ok = await dao.delete_route(rid)
    if not ok:
        raise HTTPException(status_code=404, detail="路线不存在")
    return {"ok": True}
