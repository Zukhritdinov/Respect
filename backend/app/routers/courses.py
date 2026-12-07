from fastapi import APIRouter, HTTPException

from app.content import ContentError, get_content

router = APIRouter(prefix="/api/courses", tags=["Kurslar"])


def _404():
    return HTTPException(status_code=404, detail="Topilmadi")


@router.get("")
async def catalog():
    return get_content().catalog


@router.get("/{slug}")
async def course(slug: str):
    c = get_content()
    try:
        meta = c.meta(slug)
    except ContentError:
        raise _404()
    if meta["status"] != "ready":
        return {**meta, "topics": []}
    data = c.course(slug)
    return {**meta, "topics": data["topics"]}


@router.get("/{slug}/lessons/{lesson_id}")
async def lesson(slug: str, lesson_id: str):
    c = get_content()
    try:
        data = c.lesson(slug, lesson_id)
        ids = c.lesson_ids(slug)
    except ContentError:
        raise _404()
    i = ids.index(lesson_id)
    return {
        "id": data["id"], "topic": data["topic"], "title": data["title"], "html": data["html"],
        "has_init": data["hasInit"],
        "interactive": data.get("interactive", False),
        "exercises": [e["q"] for e in data["exercises"]],
        "exercise_kinds": [e.get("kind", "text") for e in data["exercises"]],
        "quiz_count": len(data["quiz"]),
        "prev": ids[i - 1] if i > 0 else None,
        "next": ids[i + 1] if i + 1 < len(ids) else None,
    }
