from typing import Annotated

from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlmodel.ext.asyncio.session import AsyncSession

from app.db import SessionDep
from app.models import Rol, User
from app.security import decode_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")


def xato_401(detail: str) -> HTTPException:
    return HTTPException(status_code=401, detail=detail, headers={"WWW-Authenticate": "Bearer"})


async def user_by_token(token: str, session: AsyncSession) -> User | None:
    user_id = decode_token(token)
    return await session.get(User, user_id) if user_id is not None else None


async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], session: SessionDep) -> User:
    user = await user_by_token(token, session)
    if user is None:
        raise xato_401("Token yaroqsiz yoki muddati o'tgan")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]


def require_roles(*roles: Rol):
    async def tekshir(user: CurrentUser) -> User:
        if user.role not in roles:
            raise HTTPException(status_code=403, detail="Bu amal uchun ruxsatingiz yo'q")
        return user

    return tekshir


Staff = Annotated[User, Depends(require_roles("manager", "admin"))]
AdminOnly = Annotated[User, Depends(require_roles("admin"))]
