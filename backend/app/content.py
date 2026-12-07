import json
import re
from functools import lru_cache
from pathlib import Path

from app.config import get_settings

LESSON_ID = re.compile(r"^\d{1,3}\.\d{1,3}$")
SLUG = re.compile(r"^[a-z0-9-]{1,30}$")


class ContentError(KeyError):
    pass


class Content:
    def __init__(self, root: Path):
        self.root = root
        self.catalog: list[dict] = json.loads((root / "catalog.json").read_text(encoding="utf8"))["courses"]
        self._course: dict[str, dict] = {}
        self._answers: dict[str, dict] = {}

    # ----- kurslar -----
    def meta(self, slug: str) -> dict:
        for c in self.catalog:
            if c["slug"] == slug:
                return c
        raise ContentError(slug)

    def course(self, slug: str) -> dict:
        meta = self.meta(slug)
        if meta["status"] != "ready":
            raise ContentError(slug)
        if slug not in self._course:
            self._course[slug] = json.loads((self.root / slug / "course.json").read_text(encoding="utf8"))
        return self._course[slug]

    def answers(self, slug: str) -> dict:
        if slug not in self._answers:
            self.course(slug)
            self._answers[slug] = json.loads((self.root / slug / "answers.json").read_text(encoding="utf8"))
        return self._answers[slug]

    def topic(self, slug: str, topic_id: int) -> dict:
        for t in self.course(slug)["topics"]:
            if t["id"] == topic_id:
                return t
        raise ContentError(f"{slug}/topic/{topic_id}")

    def lesson_ids(self, slug: str) -> list[str]:
        return [lesson["id"] for t in self.course(slug)["topics"] for lesson in t["lessons"]]

    def lesson(self, slug: str, lesson_id: str) -> dict:
        self.course(slug)
        if not LESSON_ID.match(lesson_id):
            raise ContentError(lesson_id)
        path = self.root / slug / "lessons" / f"{lesson_id}.json"
        if not path.exists():
            raise ContentError(lesson_id)
        return _read(path)

    # ----- savollar -----
    def lesson_questions(self, slug: str, lesson_id: str) -> list[dict]:
        lesson = self.lesson(slug, lesson_id)
        ans = self.answers(slug)["lessons"][lesson_id]
        correct = ans["quiz"]
        explain = ans.get("explain") or [None] * len(correct)
        return [
            {"key": f"{lesson_id}:{i}", "q": q["q"], "options": q["options"], "c": correct[i], "e": explain[i]}
            for i, q in enumerate(lesson["quiz"])
        ]

    def topic_questions(self, slug: str, topic_id: int) -> list[dict]:
        items: list[dict] = []
        for lesson in self.topic(slug, topic_id)["lessons"]:
            items += self.lesson_questions(slug, lesson["id"])
        extra = self.course(slug).get("extra_questions", {}).get(str(topic_id), [])
        extra_c = self.answers(slug).get("extra", {}).get(str(topic_id), [])
        for i, q in enumerate(extra):
            items.append({"key": f"x{topic_id}:{i}", "q": q["q"], "options": q["options"], "c": extra_c[i]})
        return items

    def topic_question_total(self, slug: str, topic_id: int) -> int:
        t = self.topic(slug, topic_id)
        extra = len(self.course(slug).get("extra_questions", {}).get(str(topic_id), []))
        return sum(lesson["quiz"] for lesson in t["lessons"]) + extra

    def question_text(self, slug: str, key: str) -> str:
        try:
            if key.startswith("x"):
                tid, i = key[1:].split(":")
                q = self.course(slug)["extra_questions"][tid][int(i)]["q"]
            else:
                lid, i = key.split(":")
                q = self.lesson(slug, lid)["quiz"][int(i)]["q"]
        except Exception:
            return key
        return re.sub(r"<[^>]+>", "", q)


@lru_cache(maxsize=512)
def _read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf8"))


@lru_cache
def get_content() -> Content:
    return Content(get_settings().content_dir)
