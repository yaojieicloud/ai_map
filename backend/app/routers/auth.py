"""登录 / 登出 / 会话状态。无需前置鉴权（登录本身）。"""
from fastapi import APIRouter, Header, HTTPException, Request, Response

from ..auth import (
    create_session,
    destroy_session,
    token_ok,
    valid_session,
)
from ..schemas import LoginIn

router = APIRouter(prefix="/api", tags=["auth"])


@router.post("/login")
async def login(body: LoginIn, response: Response):
    if not token_ok(body.token):
        raise HTTPException(status_code=401, detail="口令无效")
    sid = create_session()
    response.set_cookie(
        "ai_map_session",
        sid,
        httponly=True,
        max_age=60 * 60 * 24 * 7,
        samesite="lax",
        path="/",
    )
    return {"ok": True}


@router.post("/logout")
async def logout(request: Request, response: Response):
    destroy_session(request.cookies.get("ai_map_session"))
    response.delete_cookie("ai_map_session", path="/")
    return {"ok": True}


@router.get("/me")
async def me(request: Request, x_auth_token: str | None = Header(default=None)):
    authed = valid_session(request.cookies.get("ai_map_session")) or token_ok(x_auth_token)
    return {"authed": authed}
