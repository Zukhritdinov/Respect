from datetime import datetime, timedelta, timezone

import jwt
from fastapi.concurrency import run_in_threadpool
from pwdlib import PasswordHash

from app.config import get_settings

password_hash = PasswordHash.recommended()
DUMMY_HASH = password_hash.hash("hech-kimning-paroli")
ALGORITHM = "HS256"


async def hash_password(parol: str) -> str:
    return await run_in_threadpool(password_hash.hash, parol)


async def verify_password(parol: str, xesh: str | None) -> bool:
    ok = await run_in_threadpool(password_hash.verify, parol, xesh or DUMMY_HASH)
    return ok and xesh is not None


def create_access_token(user_id: int) -> str:
    s = get_settings()
    exp = datetime.now(timezone.utc) + timedelta(minutes=s.access_token_minutes)
    return jwt.encode({"sub": str(user_id), "exp": exp}, s.secret_key.get_secret_value(), algorithm=ALGORITHM)


def decode_token(token: str) -> int | None:
    """Token yaroqsiz bo'lsa None."""
    kalit = get_settings().secret_key.get_secret_value()
    try:
        return int(jwt.decode(token, kalit, algorithms=[ALGORITHM], options={"require": ["sub", "exp"]})["sub"])
    except (jwt.InvalidTokenError, ValueError):
        return None
