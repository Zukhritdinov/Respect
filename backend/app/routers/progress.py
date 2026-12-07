from fastapi import APIRouter, HTTPException
from sqlmodel import select

from app.content import ContentError, get_content
from app.db import SessionDep
from app.deps import CurrentUser
from app.mastery import user_progress
from app.models import CompleteIn, LessonProgress
from app.security import now

router = APIRouter(prefix="/api/me", tags=["Progress"])


@router.get("/progress")
async def my_progress(user: CurrentUser, session: SessionDep):
    return await user_progress(session, user.id)


@router.post("/complete")
async def complete(data: CompleteIn, user: CurrentUser, session: SessionDep):
    try:
        ids = get_content().lesson_ids(data.course)
    except ContentError:
        raise HTTPException(status_code=404, detail="Kurs topilmadi")
    if data.lesson_id not in ids:
        raise HTTPException(status_code=404, detail="Dars topilmadi")
    exists = (await session.exec(select(LessonProgress).where(
        LessonProgress.user_id == user.id, LessonProgress.course == data.course,
        LessonProgress.lesson_id == data.lesson_id))).first()
    if not exists:
        session.add(LessonProgress(user_id=user.id, course=data.course, lesson_id=data.lesson_id, completed_at=now()))
        await session.commit()
    return {"ok": True}


@router.delete("/complete/{course}/{lesson_id}")
async def uncomplete(course: str, lesson_id: str, user: CurrentUser, session: SessionDep):
    row = (await session.exec(select(LessonProgress).where(
        LessonProgress.user_id == user.id, LessonProgress.course == course,
        LessonProgress.lesson_id == lesson_id))).first()
    if row:
        await session.delete(row)
        await session.commit()
    return {"ok": True}
