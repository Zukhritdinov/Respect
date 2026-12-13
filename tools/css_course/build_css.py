"""«CSS» kursini yig'uvchi (manba: D:\\css-kurs — MDN asosidagi 34 darslik kurs, nusxasi tools/css_course/manba).

Darslar manba/darslar/*.md da; ularni o'qish (Markdown, @demo, @task, @amaliyot, @test) manba/build.py ning
o'zidagi build_lesson() bilan qilinadi — bitta tahlilchi, ikki natija (alohida sayt va Respect sayti).
Bo'limlar (module) → mavzular, darslar → darslar. Jonli misol va mashqlar saytda "css-live" bloki bo'lib chiqadi
(frontend/src/components/cssLive.ts): kod tahrirlanadi, natija darhol ko'rinadi, mashq brauzerda tekshiriladi.
Test to'g'ri javoblari faqat answers.json ga yoziladi.
build() umumiy: «HTML» kursi ham shu bilan yig'iladi (tools/html_course/build_html.py, first="html").

Manba yangilansa: D:\\css-kurs\\manba\\darslar ni tools/css_course/manba/darslar ga qayta nusxalang, keyin:
    backend/.venv/Scripts/python.exe -X utf8 tools/css_course/build_css.py
"""
from __future__ import annotations

import html
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ERRORS: list[str] = []
FIRST = "css"  # muharrirda birinchi ochiladigan varaq (build() o'zgartiradi)


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


manba = load("css_manba", HERE / "manba" / "build.py")
jsb = load("js_beginner_build", ROOT / "tools" / "js_beginner" / "build_beginner.py")  # hl() va shuffled()

EMOJI = {
    "Boshlash": "🚀", "Selektorlar": "🎯", "Kaskad va meros": "🌊", "Qiymatlar va birliklar": "📏",
    "Quti modeli": "📦", "Matn": "🔤", "Maket (layout)": "🧱", "Moslashuvchan dizayn": "📱",
    "Harakat va animatsiya": "🎬", "Zamonaviy CSS": "✨", "Yakun": "🏁",
}


def snippets(s: str) -> str:
    """Markdown kod bloklariga (pre.snippet) rang berish — sayt uslubida."""
    def rep(m: re.Match) -> str:
        lang, code = m.group(1), html.unescape(m.group(2))
        if lang in jsb.RULES:
            return f'<pre class="code-{lang}">{jsb.hl(code, lang)}</pre>'
        return f"<pre>{m.group(2)}</pre>"
    return re.sub(r'<pre class="snippet"><code data-lang="([\w-]+)">([\s\S]*?)</code></pre>', rep, s)


def live(data: dict) -> str:
    data = {**data, "first": FIRST}
    return f'<div class="css-live" data-live="{html.escape(json.dumps(data, ensure_ascii=False), quote=True)}"></div>'


def pylive(data: dict) -> str:
    """Aiogram kursi: Python mashqi bloki (frontend/src/components/pyLive.ts). FIRST kerak emas."""
    return f'<div class="py-live" data-live="{html.escape(json.dumps(data, ensure_ascii=False), quote=True)}"></div>'


def lesson_html(L: dict) -> tuple[str, list]:
    parts, quiz = [], []
    if L["goal"]:
        parts.append(f'<p class="goal"><b>Maqsad:</b> {manba.inline(L["goal"])}</p>')
    for b in L["blocks"]:
        t = b["type"]
        if t == "html":
            parts.append(f'<div class="theory">{snippets(b["html"])}</div>')
        elif t == "demo":
            parts.append('<div class="demo"><p class="ex-title">🧪 Jonli misol</p>'
                         + live({"html": b["html"], "css": b["css"], "h": b["height"]}) + "</div>")
        elif t == "task":
            parts.append(f'<div class="task"><p class="task-head">✍️ {b["n"]}-mashq. {html.escape(b["title"])}</p>'
                         f'<div class="task-q">{snippets(b["text"])}</div>'
                         + live({"html": b["html"], "css": b["css"], "h": b["height"],
                                 "steps": [b["checks"]] if b["checks"] else [],
                                 "sol": {"html": b["solutionHtml"], "css": b["solution"]}}) + "</div>")
        elif t == "pytask":
            parts.append(f'<div class="task"><p class="task-head">✍️ {b["n"]}-mashq. {html.escape(b["title"])}</p>'
                         + pylive({"shart": f'<div class="task-q">{b["shart"]}</div>',
                                   "start": b["start"], "sol": b["sol"], "check": b["check"]}) + "</div>")
        elif t == "practice":
            self_check = "<p class=\"muted\">👀 Bu qadamni natijaga qarab o'zingiz tekshirasiz.</p>"
            steps = "".join(f"<li>{snippets(s['text'])}{'' if s['checks'] else self_check}</li>" for s in b["steps"])
            parts.append(f'<div class="task practice"><p class="task-head">🛠️ Amaliyot: {html.escape(b["title"])}</p>'
                         f'<div class="task-q">{snippets(b["intro"])}<ol class="steps">{steps}</ol></div>'
                         + live({"html": b["html"], "css": b["css"], "h": b["height"],
                                 "steps": [s["checks"] for s in b["steps"]], "practice": True,
                                 "sol": {"html": b["solutionHtml"], "css": b["solution"]}}) + "</div>")
        elif t == "quiz":
            quiz.extend(b["questions"])
        else:
            ERRORS.append(f"{L['slug']}: noma'lum blok turi {t}")
    if L["mdn"]:
        links = ", ".join(f'<a href="{html.escape(m["url"])}" target="_blank" rel="noopener">{html.escape(m["label"])}</a>'
                          for m in L["mdn"])
        parts.append(f'<p class="mdn muted">📚 MDN: {links}</p>')
    return "\n".join(parts), quiz


def build_quiz(where: str, key: str, items: list):
    qs, correct, explain = [], [], []
    if not 5 <= len(items) <= 10:
        ERRORS.append(f"{where}: testda 5–10 savol bo'lishi kerak, {len(items)} ta bor")
    for i, q in enumerate(items):
        texts = [o["text"] for o in q["options"]]
        if len(set(texts)) != len(texts):
            ERRORS.append(f"{where} savol {i + 1}: variantlar takrorlangan")
        right = next(o["text"] for o in q["options"] if o["ok"])
        wrong = [o["text"] for o in q["options"] if not o["ok"]]
        opts, c = jsb.shuffled(f"{key}:{i}", right, wrong)
        qs.append({"q": snippets(q["q"]), "options": opts})
        correct.append(c)
        explain.append(q["explain"])
    return qs, correct, explain


def build(slug: str, lessons_dir: Path, emoji: dict, first: str = "css") -> int:
    """Kursni yig'adi: lessons_dir/*.md -> backend/content/<slug>/. HTML kursi ham shu funksiyani chaqiradi."""
    global FIRST
    FIRST = first
    ERRORS.clear()
    out_dir = ROOT / "backend" / "content" / slug
    files = sorted(lessons_dir.glob("*.md"))
    if not files:
        print(f"❌ {lessons_dir} da dars yo'q")
        return 1
    try:
        src = [manba.build_lesson(p, n) for n, p in enumerate(files, start=1)]
    except manba.BuildError as e:
        print("❌ Manbada xato:", e)
        return 1

    topics, lessons, answers = [], {}, {}
    current = None
    for L in src:
        if current is None or current["title"] != L["module"]:
            current = {"id": len(topics) + 1, "title": L["module"], "emoji": emoji.get(L["module"], "📘"),
                       "lessons": [], "homework": "", "_titles": []}
            topics.append(current)
        lid = f"{current['id']}.{len(current['lessons']) + 1}"
        body, items = lesson_html(L)
        qs, correct, explain = build_quiz(L["slug"], f"{slug}:{lid}", items)
        lessons[lid] = {"id": lid, "topic": current["id"], "title": L["title"], "html": body,
                        "hasInit": False, "exercises": [], "quiz": qs, "source": L["slug"]}
        answers[lid] = {"exercises": [], "quiz": correct, "explain": explain}
        current["lessons"].append({"id": lid, "title": L["title"], "quiz": len(qs), "exercises": 0})
        current["_titles"].append(L["title"])
    for t in topics:
        titles = t.pop("_titles")
        t["description"] = f"{len(titles)} dars: " + ", ".join(titles[:4]) + ("…" if len(titles) > 4 else ".")
    if ERRORS:
        print(f"❌ {len(ERRORS)} ta xato, hech narsa yozilmadi:")
        for e in ERRORS:
            print(" -", e)
        return 1

    (out_dir / "lessons").mkdir(parents=True, exist_ok=True)
    for old in (out_dir / "lessons").glob("*.json"):
        if old.stem not in lessons:
            old.unlink()
    for lid, data in lessons.items():
        (out_dir / "lessons" / f"{lid}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf8")
    (out_dir / "course.json").write_text(json.dumps({"slug": slug, "topics": topics, "extra_questions": {}},
                                                ensure_ascii=False, indent=1), encoding="utf8")
    (out_dir / "answers.json").write_text(json.dumps({"lessons": answers, "extra": {}}, ensure_ascii=False, indent=1),
                                      encoding="utf8")
    count = lambda kind: sum(1 for L in src for b in L["blocks"] if b["type"] == kind)
    nq = sum(len(a["quiz"]) for a in answers.values())
    print(f"✅ {len(topics)} mavzu, {len(lessons)} dars, {count('demo')} jonli misol, {count('task')} mashq, "
          f"{count('pytask')} Python mashq, {count('practice')} amaliyot; test savollari: {nq}.")
    return 0


if __name__ == "__main__":
    sys.exit(build("css", HERE / "manba" / "darslar", EMOJI, "css"))
