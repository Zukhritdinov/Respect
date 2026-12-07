from datetime import timedelta

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from sqlalchemy import func
from sqlmodel import col, select

from app.content import get_content
from app.db import SessionDep
from app.deps import AdminUser, require_admin
from app.mastery import user_progress
from app.models import AdminUserUpdate, LessonProgress, QuizAnswer, QuizAttempt, User
from app.crm.audit import record
from app.crm.perms import roles_of
from app.crm.service import set_roles
from app.security import now

router = APIRouter(prefix="/api/admin", tags=["Admin"], dependencies=[Depends(require_admin)])


def _u(u: User) -> dict:
    return {
        "id": u.id, "username": u.username, "email": u.email, "role": u.role, "is_active": u.is_active,
        "created_at": u.created_at.isoformat(),
        "last_login_at": u.last_login_at.isoformat() if u.last_login_at else None,
    }


@router.get("/stats")
async def stats(session: SessionDep):
    week = now() - timedelta(days=7)
    users = (await session.exec(select(func.count()).select_from(User))).one()
    new7 = (await session.exec(select(func.count()).select_from(User).where(User.created_at >= week))).one()
    active7 = (await session.exec(select(func.count(func.distinct(QuizAttempt.user_id))).where(QuizAttempt.created_at >= week))).one()
    lessons = (await session.exec(select(func.count()).select_from(LessonProgress))).one()
    attempts = (await session.exec(select(func.count()).select_from(QuizAttempt))).one()
    hard = (await session.exec(
        select(QuizAnswer.course, QuizAnswer.question_key, func.count(), func.sum(col(QuizAnswer.correct).cast(__import__("sqlalchemy").Integer)))
        .group_by(QuizAnswer.course, QuizAnswer.question_key)
    )).all()
    content = get_content()
    rows = [
        {"course": c, "key": k, "answers": n, "accuracy": round((ok or 0) / n, 2), "q": content.question_text(c, k)}
        for c, k, n, ok in hard if n >= 3
    ]
    rows.sort(key=lambda r: (r["accuracy"], -r["answers"]))
    per_course = (await session.exec(
        select(LessonProgress.course, func.count()).group_by(LessonProgress.course))).all()
    return {
        "users": users, "new_users_7d": new7, "active_users_7d": active7,
        "lessons_completed": lessons, "quiz_attempts": attempts,
        "lessons_by_course": {c: n for c, n in per_course},
        "hardest_questions": rows[:10],
    }


@router.get("/users")
async def users(session: SessionDep, q: str = Query("", max_length=60), offset: int = 0, limit: int = Query(50, le=200)):
    stmt = select(User).order_by(User.id.desc())
    if q:
        like = f"%{q.lower()}%"
        stmt = stmt.where(func.lower(User.username).like(like) | func.lower(User.email).like(like))
    total = (await session.exec(select(func.count()).select_from(stmt.subquery()))).one()
    rows = (await session.exec(stmt.offset(offset).limit(limit))).all()
    return {"total": total, "items": [_u(u) for u in rows]}


@router.get("/users/{user_id}")
async def user_detail(user_id: int, session: SessionDep):
    u = await session.get(User, user_id)
    if not u:
        raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi")
    return {"user": _u(u), "progress": await user_progress(session, u.id)}


@router.patch("/users/{user_id}")
async def update_user(user_id: int, data: AdminUserUpdate, admin: AdminUser, session: SessionDep, request: Request):
    u = await session.get(User, user_id)
    if not u:
        raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi")
    if u.id == admin.id and (data.role == "student" or data.is_active is False):
        raise HTTPException(status_code=400, detail="O'zingizni admin'likdan chiqara olmaysiz yoki bloklay olmaysiz")
    if data.role is not None:
        roles = await roles_of(session, u)
        roles = (roles | {"admin"}) if data.role == "admin" else (roles - {"admin"})
        await set_roles(session, u, roles, admin, request)
    if data.is_active is not None and data.is_active != u.is_active:
        u.is_active = data.is_active
        record(session, admin.id, "user.block" if not data.is_active else "user.unblock", "user", u.id, request=request)
    session.add(u)
    await session.commit()
    return _u(u)
