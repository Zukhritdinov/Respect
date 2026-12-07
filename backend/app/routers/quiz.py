from fastapi import APIRouter, HTTPException
from fastapi.concurrency import run_in_threadpool
from sqlmodel import select

from app import quiz as qz
from app import sqlrun
from app.content import ContentError, get_content
from app.db import SessionDep
from app.deps import OptionalUser
from app.models import ExerciseCheckIn, QuizAnswer, QuizAttempt, QuizSubmitIn
from app.quiz import norm
from app.ratelimit import rate_limit
from app.security import now

from fastapi import Depends

router = APIRouter(prefix="/api/courses/{slug}", tags=["Testlar"])


def _load(slug: str, kind: str, ident: str):
    c = get_content()
    try:
        if kind == "lesson":
            return c.lesson_questions(slug, ident)
        return c.topic_questions(slug, int(ident))
    except (ContentError, ValueError, KeyError):
        raise HTTPException(status_code=404, detail="Topilmadi")


def _scope(slug: str, kind: str, ident: str) -> str:
    return f"{slug}:{kind}:{ident}"


@router.get("/lessons/{lesson_id}/quiz")
async def lesson_quiz(slug: str, lesson_id: str):
    return _start(slug, "lesson", lesson_id, False)


@router.get("/topics/{topic_id}/test")
async def topic_test(slug: str, topic_id: int):
    return _start(slug, "topic", str(topic_id), True)


def _start(slug, kind, ident, sample):
    items = _load(slug, kind, ident)
    scope = _scope(slug, kind, ident)
    seed, sig = qz.make_quiz_token(scope)
    chosen = qz.pick_questions(items, seed) if sample else items
    return {"seed": seed, "sig": sig, "questions": qz.public_questions(chosen, seed)}


async def _submit(slug, kind, ident, data: QuizSubmitIn, session, user):
    items = _load(slug, kind, ident)
    scope = _scope(slug, kind, ident)
    if not qz.check_token(scope, data.seed, data.sig):
        raise HTTPException(status_code=400, detail="Test muddati o'tgan yoki yaroqsiz, qayta boshlang")
    chosen = qz.pick_questions(items, data.seed) if kind == "topic" else items
    res = qz.grade(chosen, data.seed, data.answers)
    saved = False
    if user is not None:
        topic_id = int(ident) if kind == "topic" else int(ident.split(".")[0])
        attempt = QuizAttempt(
            user_id=user.id, course=slug, topic_id=topic_id,
            lesson_id=ident if kind == "lesson" else None,
            score=res["score"], total=res["total"], created_at=now(),
        )
        session.add(attempt)
        await session.flush()
        for r in res["results"]:
            if r["selected"] is None:
                continue  # javob berilmagan savol o'zlashtirishga ta'sir qilmaydi
            session.add(QuizAnswer(
                attempt_id=attempt.id, user_id=user.id, course=slug, topic_id=topic_id,
                question_key=r["key"], correct=r["correct"], created_at=now(),
            ))
        await session.commit()
        saved = True
    return {**res, "saved": saved}


@router.post("/lessons/{lesson_id}/quiz", dependencies=[Depends(rate_limit("quiz", 60, 300))])
async def lesson_submit(slug: str, lesson_id: str, data: QuizSubmitIn, session: SessionDep, user: OptionalUser):
    return await _submit(slug, "lesson", lesson_id, data, session, user)


@router.post("/topics/{topic_id}/test", dependencies=[Depends(rate_limit("quiz", 60, 300))])
async def topic_submit(slug: str, topic_id: int, data: QuizSubmitIn, session: SessionDep, user: OptionalUser):
    return await _submit(slug, "topic", str(topic_id), data, session, user)


@router.post("/lessons/{lesson_id}/exercise", dependencies=[Depends(rate_limit("exercise", 120, 300))])
async def exercise(slug: str, lesson_id: str, data: ExerciseCheckIn):
    c = get_content()
    try:
        c.lesson(slug, lesson_id)
        accepted = c.answers(slug)["lessons"][lesson_id]["exercises"]
    except (ContentError, KeyError):
        raise HTTPException(status_code=404, detail="Topilmadi")
    if data.index >= len(accepted):
        raise HTTPException(status_code=404, detail="Mashq topilmadi")
    acc = accepted[data.index]
    if isinstance(acc, dict) and "sql" in acc:
        # SQL mashqi: o'quvchi so'rovi natijasi namuna so'rov natijasi bilan solishtiriladi
        return await run_in_threadpool(sqlrun.check, data.answer, acc["sql"], acc.get("after"), acc.get("ordered", False))
    ok = norm(data.answer) in {norm(a) for a in acc}
    return {"correct": ok}
