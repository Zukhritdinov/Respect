import time
from collections import defaultdict, deque

from fastapi import HTTPException, Request

from app.config import get_settings

_hits: dict[str, deque] = defaultdict(deque)


def client_ip(request: Request) -> str:
    if get_settings().trust_proxy:
        fwd = request.headers.get("x-forwarded-for")
        if fwd:
            return fwd.split(",")[0].strip()
    return request.client.host if request.client else "unknown"


def rate_limit(name: str, limit: int, window_seconds: int):
    """Oddiy xotiradagi chegara (bitta jarayon uchun). Ko'p nusxada Redis kerak."""

    async def dep(request: Request):
        if not get_settings().rate_limit_enabled:
            return
        key = f"{name}:{client_ip(request)}"
        q = _hits[key]
        t = time.monotonic()
        while q and q[0] < t - window_seconds:
            q.popleft()
        if len(q) >= limit:
            raise HTTPException(status_code=429, detail="Juda ko'p urinish. Birozdan keyin qayta urining.")
        q.append(t)

    return dep


def reset_limits() -> None:
    _hits.clear()
