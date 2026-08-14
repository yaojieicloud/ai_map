"""登录门禁：会话 cookie + X-Auth-Token 兜底（等价 Node 版 authorized）。"""
import secrets
import time

from fastapi import Header, HTTPException, Request

from .config import settings

# 内存会话存储：session_id -> 创建时间戳（秒）
_sessions: dict[str, float] = {}
SESSION_TTL = 60 * 60 * 24 * 7  # 7 天


def create_session() -> str:
    sid = secrets.token_urlsafe(32)
    _sessions[sid] = time.time()
    return sid


def destroy_session(sid: str | None) -> None:
    if sid:
        _sessions.pop(sid, None)


def valid_session(sid: str | None) -> bool:
    if not sid or sid not in _sessions:
        return False
    if time.time() - _sessions[sid] > SESSION_TTL:
        _sessions.pop(sid, None)
        return False
    return True


def token_ok(x_token: str | None) -> bool:
    return bool(settings.auth_token) and x_token == settings.auth_token


async def require_auth(
    request: Request,
    x_auth_token: str | None = Header(default=None),
) -> bool:
    """鉴权依赖：会话 cookie 或 X-Auth-Token 任一有效即通过。"""
    sid = request.cookies.get("ai_map_session")
    if valid_session(sid):
        return True
    if token_ok(x_auth_token):
        return True
    raise HTTPException(status_code=401, detail="未登录或口令无效")
