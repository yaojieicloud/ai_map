"""限行区（禁摩/外牌禁行）真实边界。"""
from fastapi import APIRouter, Depends

from ..auth import require_auth
from .. import dao

router = APIRouter(prefix="/api", tags=["zones"], dependencies=[Depends(require_auth)])


@router.get("/zones")
async def list_zones():
    return await dao.list_zones()
