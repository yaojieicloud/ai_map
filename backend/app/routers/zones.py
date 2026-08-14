"""限行区（禁摩/外牌禁行）真实边界。"""
from fastapi import APIRouter, Depends

from ..auth import require_auth
from .. import dao
from ..services import amap

router = APIRouter(prefix="/api", tags=["zones"], dependencies=[Depends(require_auth)])


@router.get("/zones")
async def list_zones():
    return await dao.list_zones()


@router.post("/zones/sync")
async def sync_zones():
    """手动按 ZONE_DEFS 同步限行区（修正上海边界/新增城市后调用，无需重启）。"""
    return await amap.sync_zones()
