from datetime import datetime

from sqlmodel import select

from app.content import get_content
from app.db import AsyncSession
from app.models import LessonProgress, QuizAnswer, QuizAttempt

MASTERED = 0.8
PARTIAL = 0.5
MIN_ANSWERED = 5


def status_for(answered: int, total: int, correct: int) -> str:
    if answered == 0:
        return "not_started"
    if answered < min(MIN_ANSWERED, total):
        return "started"
    acc = correct / answered
    if acc >= MASTERED:
        return "mastered"
    if acc >= PARTIAL:
        return "partial"
    return "review"


async def user_progress(session: AsyncSession, user_id: int) -> dict:
    content = get_content()
    done_rows = (await session.exec(select(LessonProgress).where(LessonProgress.user_id == user_id))).all()
    done: dict[str, set[str]] = {}
    for r in done_rows:
        done.setdefault(r.course, set()).add(r.lesson_id)

    answers = (await session.exec(select(QuizAnswer).where(QuizAnswer.user_id == user_id).order_by(QuizAnswer.id))).all()
    latest: dict[tuple[str, str], QuizAnswer] = {}
    for a in answers:  # keyingi javob eskisini almashtiradi
        latest[(a.course, a.question_key)] = a

    courses = []
    review = []
    for meta in content.catalog:
        if meta["status"] != "ready":
            continue
        slug = meta["slug"]
        course = content.course(slug)
        total_lessons = sum(len(t["lessons"]) for t in course["topics"])
        completed = done.get(slug, set())
        topics = []
        for t in course["topics"]:
            qtotal = content.topic_question_total(slug, t["id"])
            mine = [a for (c, _), a in latest.items() if c == slug and a.topic_id == t["id"]]
            correct = sum(1 for a in mine if a.correct)
            st = status_for(len(mine), qtotal, correct)
            acc = round(correct / len(mine), 3) if mine else None
            topics.append({
                "id": t["id"], "title": t["title"], "emoji": t["emoji"],
                "lessons_total": len(t["lessons"]),
                "lessons_done": sum(1 for lesson in t["lessons"] if lesson["id"] in completed),
                "questions_total": qtotal, "answered": len(mine), "correct": correct,
                "accuracy": acc, "status": st,
            })
            if st == "review":
                review.append({"course": slug, "topic_id": t["id"], "title": t["title"], "accuracy": acc})
        courses.append({
            "slug": slug, "title": meta["title"],
            "total_lessons": total_lessons, "completed_lessons": len(completed),
            "percent": round(100 * len(completed) / total_lessons) if total_lessons else 0,
            "completed_ids": sorted(completed), "topics": topics,
        })
    attempts = (await session.exec(
        select(QuizAttempt).where(QuizAttempt.user_id == user_id).order_by(QuizAttempt.id.desc()).limit(15)
    )).all()
    return {
        "courses": courses,
        "review_topics": review,
        "recent_attempts": [
            {"id": a.id, "course": a.course, "topic_id": a.topic_id, "lesson_id": a.lesson_id,
             "score": a.score, "total": a.total, "created_at": a.created_at.isoformat()}
            for a in attempts
        ],
    }


def topic_id_of(lesson_id: str) -> int:
    return int(lesson_id.split(".")[0])


def now_utc() -> datetime:
    from app.security import now
    return now()
