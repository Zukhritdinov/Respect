from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.exc import IntegrityError
from sqlmodel import select

from app.db import SessionDep
from app.deps import AdminOnly, CurrentUser, xato_401
from app.models import RoleUpdate, Token, User, UserCreate, UserPublic
from app.security import create_access_token, hash_password, verify_password

router = APIRouter(tags=["Kirish"])


@router.post("/auth/register", response_model=UserPublic, status_code=status.HTTP_201_CREATED)
async def register(data: UserCreate, session: SessionDep):
    user = User(username=data.username, hashed_password=await hash_password(data.password))
    session.add(user)
    try:
        await session.commit()
    except IntegrityError:
        raise HTTPException(status_code=409, detail="Bu foydalanuvchi nomi band")
    return user


@router.post("/auth/login")
async def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], session: SessionDep) -> Token:
    user = (await session.exec(select(User).where(User.username == form.username.lower()))).first()
    if not await verify_password(form.password, user.hashed_password if user else None):
        raise xato_401("Login yoki parol noto'g'ri")
    return Token(access_token=create_access_token(user.id))


@router.get("/users/me", response_model=UserPublic)
async def read_me(user: CurrentUser):
    return user


@router.patch("/users/{user_id}/role", response_model=UserPublic)
async def set_role(user_id: int, data: RoleUpdate, admin: AdminOnly, session: SessionDep):
    user = await session.get(User, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi")
    if user.id == admin.id and data.role != "admin":
        raise HTTPException(status_code=409, detail="O'zingizning admin rolingizni olib tashlay olmaysiz")
    user.role = data.role
    session.add(user)
    await session.commit()
    return user
