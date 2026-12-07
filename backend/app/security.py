import hashlib
import hmac
import secrets
from datetime import datetime, timedelta, timezone

import jwt
from pwdlib import PasswordHash

from app.config import get_settings

password_hash = PasswordHash.recommended()
DUMMY_HASH = password_hash.hash("dummy-parol")
ALGORITHM = "HS256"


def now() -> datetime:
    return datetime.now(timezone.utc)


def aware(dt: datetime) -> datetime:
    """SQLite vaqtni 'naive' qaytaradi; hammasini UTC deb qabul qilamiz."""
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def create_access_token(user_id: int) -> str:
    s = get_settings()
    exp = now() + timedelta(minutes=s.access_token_minutes)
    return jwt.encode({"sub": str(user_id), "exp": exp, "typ": "access"}, s.secret_key, algorithm=ALGORITHM)


def decode_access_token(token: str) -> int:
    try:
        payload = jwt.decode(token, get_settings().secret_key, algorithms=[ALGORITHM])
        if payload.get("typ") != "access":
            raise ValueError
        return int(payload["sub"])
    except (jwt.InvalidTokenError, KeyError, ValueError):
        raise ValueError("invalid token")


def new_opaque_token() -> tuple[str, str]:
    """(foydalanuvchiga beriladigan token, bazada saqlanadigan xesh)"""
    raw = secrets.token_urlsafe(32)
    return raw, hash_token(raw)


def hash_token(raw: str) -> str:
    return hashlib.sha256(raw.encode()).hexdigest()


def sign(scope: str, seed: str) -> str:
    key = get_settings().secret_key.encode()
    return hmac.new(key, f"{scope}:{seed}".encode(), hashlib.sha256).hexdigest()[:24]


def verify_sig(scope: str, seed: str, sig: str) -> bool:
    return hmac.compare_digest(sign(scope, seed), sig)
