"""路线规划：异步任务提交 + 进度轮询（等价 Node 版 /api/plan 三端点）。"""
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException

from ..auth import require_auth
from .. import dao
from ..schemas import PlanJobOut, PlanRequest
from ..services import llm

router = APIRouter(prefix="/api", tags=["plan"], dependencies=[Depends(require_auth)])


@router.post("/plan")
async def create_plan(body: PlanRequest, background: BackgroundTasks):
    """立即返回 202 风格：建任务即返回 jobId，规划在后台跑。"""
    job = await dao.create_plan_job(body.model_dump())
    background.add_task(llm.run_plan_job, job["id"], body.model_dump())
    return {"jobId": job["id"], "status": job["status"]}


@router.get("/plan/latest", response_model=PlanJobOut)
async def latest_plan():
    job = await dao.latest_plan_job()
    if not job:
        raise HTTPException(status_code=404, detail="暂无规划任务")
    return job


@router.delete("/plan/latest")
async def clear_latest():
    """清空重规划：清掉最近一次规划任务，刷新后不再恢复。"""
    await dao.clear_latest_plan_job()
    return {"ok": True}


@router.get("/plan/{job_id}", response_model=PlanJobOut)
async def get_plan(job_id: int):
    job = await dao.get_plan_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="任务不存在")
    return job
