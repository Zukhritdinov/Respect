from datetime import timedelta

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Request, status
from sqlmodel import select

from app.config import get_settings
from app.db import SessionDep
from app.deps import CurrentUser
from app.mailer import send_reset_email
from app.models import (
    AuthOut, ForgotIn, LoginIn, PasswordResetToken, RefreshIn, RefreshToken,
    RegisterIn, ResetIn, User, UserPublic,
)
from app.ratelimit import rate_limit
from app.security import (
    DUMMY_HASH, aware, create_access_token, hash_token, new_opaque_token, now, password_hash,
)

router = APIRouter(prefix="/api/auth", tags=["Kirish"])


def _public(u: User) -> UserPublic:
    return UserPublic(id=u.id, username=u.username, email=u.email, role=u.role)


async def _issue(session, user: User) -> AuthOut:
    raw, hashed = new_opaque_token()
    days = get_settings().refresh_token_days
    session.add(RefreshToken(user_id=user.id, token_hash=hashed, expires_at=now() + timedelta(days=days)))
    await session.commit()
    return AuthOut(access_token=create_access_token(user.id), refresh_token=raw, user=_public(user))


@router.post(
    "/register", response_model=AuthOut, status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(rate_limit("register", 10, 3600))],
)
async def register(data: RegisterIn, session: SessionDep):
    email = data.email.strip().lower()
    taken_user = (await session.exec(select(User).where(User.username == data.username))).first()
    if taken_user:
        raise HTTPException(status_code=409, detail="Bu foydalanuvchi nomi band")
    taken_email = (await session.exec(select(User).where(User.email == email))).first()
    if taken_email:
        raise HTTPException(status_code=409, detail="Bu email bilan hisob mavjud")
    user = User(
        username=data.username, email=email, created_at=now(), last_login_at=now(),
        hashed_password=password_hash.hash(data.password),
    )
    session.add(user)
    await session.commit()
    await session.refresh(user)
    return await _issue(session, user)


@router.post("/login", response_model=AuthOut, dependencies=[Depends(rate_limit("login", 10, 300))])
async def login(data: LoginIn, session: SessionDep):
    ident = data.login.strip()
    stmt = select(User).where(User.email == ident.lower()) if "@" in ident else select(User).where(User.username == ident)
    user = (await session.exec(stmt)).first()
    ok = password_hash.verify(data.password, user.hashed_password if user else DUMMY_HASH)
    if user is None or not ok or not user.is_active:
        raise HTTPException(status_code=401, detail="Login yoki parol noto'g'ri")
    user.last_login_at = now()
    session.add(user)
    await session.commit()
    return await _issue(session, user)


@router.post("/refresh", response_model=AuthOut, dependencies=[Depends(rate_limit("refresh", 60, 300))])
async def refresh(data: RefreshIn, session: SessionDep):
    error = HTTPException(status_code=401, detail="Sessiya tugagan, qayta kiring")
    row = (await session.exec(select(RefreshToken).where(RefreshToken.token_hash == hash_token(data.refresh_token)))).first()
    if row is None or row.revoked or aware(row.expires_at) < now():
        raise error
    user = await session.get(User, row.user_id)
    if user is None or not user.is_active:
        raise error
    row.revoked = True  # rotatsiya: eski token bir martalik
    session.add(row)
    return await _issue(session, user)


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(data: RefreshIn, session: SessionDep):
    row = (await session.exec(select(RefreshToken).where(RefreshToken.token_hash == hash_token(data.refresh_token)))).first()
    if row:
        row.revoked = True
        session.add(row)
        await session.commit()


@router.get("/me", response_model=UserPublic)
async def me(user: CurrentUser):
    return _public(user)


@router.post("/forgot", dependencies=[Depends(rate_limit("forgot", 5, 3600))])
async def forgot(data: ForgotIn, session: SessionDep, background: BackgroundTasks):
    """Email bor-yo'qligini sizdirmaslik uchun javob doim bir xil."""
    user = (await session.exec(select(User).where(User.email == data.email.strip().lower()))).first()
    if user and user.is_active:
        s = get_settings()
        raw, hashed = new_opaque_token()
        session.add(PasswordResetToken(
            user_id=user.id, token_hash=hashed, expires_at=now() + timedelta(minutes=s.reset_token_minutes)
        ))
        await session.commit()
        link = f"{s.frontend_url.rstrip('/')}/reset?token={raw}"
        background.add_task(send_reset_email, user.email, user.username, link)
    return {"detail": "Agar bu email ro'yxatdan o'tgan bo'lsa, tiklash havolasi yuborildi."}


@router.post("/reset", dependencies=[Depends(rate_limit("reset", 10, 3600))])
async def reset(data: ResetIn, session: SessionDep):
    error = HTTPException(status_code=400, detail="Havola yaroqsiz yoki muddati o'tgan")
    row = (await session.exec(select(PasswordResetToken).where(PasswordResetToken.token_hash == hash_token(data.token)))).first()
    if row is None or row.used or aware(row.expires_at) < now():
        raise error
    user = await session.get(User, row.user_id)
    if user is None:
        raise error
    user.hashed_password = password_hash.hash(data.new_password)
    row.used = True
    session.add(user)
    session.add(row)
    for t in (await session.exec(select(RefreshToken).where(RefreshToken.user_id == user.id, RefreshToken.revoked == False))).all():  # noqa: E712
        t.revoked = True  # eski sessiyalar yopiladi
        session.add(t)
    await session.commit()
    return {"detail": "Parol yangilandi. Endi yangi parol bilan kiring."}
