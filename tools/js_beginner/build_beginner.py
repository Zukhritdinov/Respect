"""«JavaScript: boshlang'ich» kursini yig'uvchi (manba: Abduvahobning DOM darsligi, tools/js_beginner/manba).

Darslik matni o'zgartirilmaydi: bo'limlar → mavzular, darslar → darslar; misollar saytdagi
"▶ Ishga tushirish" (jsLive) bilan, mashqlar "Yechimni ko'rish" bilan chiqadi.
Test savollari tools/js_beginner/savollar/*.py da (SAVOLLAR = {dars raqami: [(savol, [to'g'ri, xato, xato, xato], izoh), ...]}).
To'g'ri javoblar faqat answers.json ga yoziladi.

    backend/.venv/Scripts/python.exe -X utf8 tools/js_beginner/build_beginner.py
"""
from __future__ import annotations

import base64
import hashlib
import html
import importlib.util
import json
import random
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SLUG = "js-boshlangich"
OUT = ROOT / "backend" / "content" / SLUG
IMG = "/media/js-boshlangich/"
ERRORS: list[str] = []

# Ataylab xatoli kod (talaba xatoni topadi) — sintaksis tekshiruvida kutilgan
KUTILGAN_XATO = re.compile(r"(misol: |mashq berilgan kod)")

EMOJI = {
    "JS asoslari": "🌱", "Massivlar": "📚", "Obyektlar": "🗂️", "Shartlar": "🔀", "Sikllar": "🔁",
    "Ko'p o'lchovli tuzilmalar": "🧱", "O'rnatilgan funksiyalar": "🧰", "Funksiyalar: asoslar": "⚙️",
    "Funksiyalar: o'zgaruvchilar": "📦", "Funksiyalar: turlari": "🧩", "Funksiyalar: ichma-ich": "🪆",
    "Funksiyalar: yopilmalar": "🔒", "Funksiyalar: IIFE": "⚡", "Funksiyalar: rekursiya": "🌀",
    "Massivni aylanish metodlari": "🔄", "Spread operatori": "✨", "Rest operatori": "🎒",
    "Destrukturizatsiya": "🔓", "Sana va vaqt": "📅", "DOM: asoslar": "🌐", "DOM: Atributlar": "🏷️",
    "DOM: Stillash": "🎨", "DOM: Elementlarni qidirish": "🔎", "DOM: Tugunlar": "🌳", "DOM: Formalar": "📝",
    "DOM: Ochiluvchi ro'yxatlar": "📋", "DOM: Event obyekti": "🖱️", "Kontekst (this)": "👉", "Taymerlar": "⏱️",
    "DOM: Elementlar bilan amallar": "🛠️", "DOM: Amaliyot": "🏗️", "DOM: Funksiyalar": "🧪", "Modullar": "📦",
}


def group_of(section: str) -> str:
    if section == "Modullar":
        return "3-qism: Modullar"
    if section.startswith("DOM") or section in ("Kontekst (this)", "Taymerlar"):
        return "2-qism: DOM va brauzer"
    return "1-qism: Til asoslari"


# ---------------------------------------------------------------- matn va kod
def md(text: str) -> str:
    out = html.escape(text, quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    return re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", out)


RULES = {
    "js": (r"(//[^\n]*)|(/\*[\s\S]*?\*/)|('(?:\\.|[^'\\\n])*'|\"(?:\\.|[^\"\\\n])*\"|`(?:\\.|[^`\\])*`)|"
           r"\b(let|const|var|function|for|of|in|if|else|return|new|this|true|false|null|undefined|while|typeof|"
           r"class|switch|case|break|continue|import|export|from|default|try|catch|throw|async|await)\b|\b(\d+(?:\.\d+)?)\b",
           ["c", "c", "s", "k", "n"]),
    "css": (r"(/\*[\s\S]*?\*/)|([\w-]+)(?=\s*:[^;{}]*;)|([^{}\n;]+?)(?=\s*\{)", ["c", "t", "k"]),
    "html": (r"(<!--[\s\S]*?-->)|(</?[\w!]+)|([\w-]+)(?==)|(\"[^\"]*\")|(/?>)", ["c", "k", "t", "s", "k"]),
}


def hl(code: str, lang: str) -> str:
    pat, cls = RULES[lang]
    out, last = [], 0
    for m in re.finditer(pat, code):
        if not m.group(0):
            continue
        out.append(html.escape(code[last:m.start()], quote=False))
        g = next(i for i, v in enumerate(m.groups()) if v is not None)
        out.append(f'<span class="{cls[g]}">{html.escape(m.group(0), quote=False)}</span>')
        last = m.end()
    out.append(html.escape(code[last:], quote=False))
    return "".join(out)


def img(s: str | None) -> str:
    return (s or "").replace('src="img/', f'src="{IMG}').replace("src='img/", f"src='{IMG}").replace("url(img/", f"url({IMG}")


MEDIA_DIR = ROOT / "frontend" / "public" / "media" / SLUG


def inline_media(s: str) -> str:
    def rep(m: re.Match) -> str:
        f = MEDIA_DIR / m.group(1)
        if not f.exists():
            ERRORS.append(f"rasm topilmadi: {f.name}")
            return m.group(0)
        return "data:image/svg+xml;base64," + base64.b64encode(f.read_bytes()).decode()
    return re.sub(re.escape(IMG) + r"([\w.-]+\.svg)", rep, s)


LABELS = {"html": "HTML", "css": "CSS", "js": "JavaScript"}


def demo(d: dict, title: str, cls: str = "") -> str:
    labels = d.get("labels") or {}
    parts = [f'<div class="demo{(" " + cls) if cls else ""}">']
    if title:
        parts.append(f'<p class="ex-title">{html.escape(title, quote=False)}</p>')
    code = {k: img(d.get(k)).strip() for k in ("html", "css", "js")}
    for lang in ("html", "css", "js"):
        if code[lang]:
            parts.append(f'<p class="code-label b-{lang}">{html.escape(labels.get(lang, LABELS[lang]))}</p>'
                         f'<pre class="code-{lang}">{hl(code[lang], lang)}</pre>')
    if d.get("run") is not False:
        # Sandbox iframe saytdan fayl yuklay olmaydi — ishga tushiriladigan nusxada rasmlar data: URI bo'ladi
        data = json.dumps({k: inline_media(code[k]) for k in ("html", "css", "js")}, ensure_ascii=False)
        parts.append(f'<div class="js-live" data-live="{html.escape(data, quote=True)}"></div>')
    parts.append("</div>")
    return "\n".join(parts)


def lesson_html(L: dict) -> str:
    parts = []
    if L.get("theory"):
        parts.append(f'<div class="theory">{img(L["theory"])}</div>')
    if L.get("examples"):
        parts.append("<h2>🧪 Misollar</h2>")
        for k, ex in enumerate(L["examples"], 1):
            parts.append(demo(ex, f"{k}-misol. {ex.get('title', '')}"))
            if ex.get("note"):
                parts.append(f'<div class="note">{img(ex["note"])}</div>')
    if L.get("tasks"):
        parts.append("<h2>✍️ Mashqlar va yechimlar</h2>")
        for k, t in enumerate(L["tasks"], 1):
            box = [f'<div class="task"><p class="task-head">{html.escape(t.get("label") or f"{k}-mashq")}</p>',
                   f'<div class="task-q">{img(t["q"])}</div>']
            if t.get("given"):
                box.append(demo(t["given"], t.get("givenTitle") or "Berilgan kod", "given"))
            if t.get("html") or t.get("js") or t.get("css"):
                box.append('<details class="sol"><summary>💡 Yechimni ko\'rish</summary>')
                box.append(demo(t, ""))
                if t.get("note"):
                    box.append(f'<div class="note">{img(t["note"])}</div>')
                box.append("</details>")
            box.append("</div>")
            parts.append("\n".join(box))
    return "\n".join(parts)


# ---------------------------------------------------------------- savollar
def shuffled(key: str, correct: str, wrong: list[str]) -> tuple[list[str], int]:
    opts = [correct, *wrong]
    seed = int(hashlib.sha256(key.encode()).hexdigest()[:12], 16)
    order = list(range(len(opts)))
    random.Random(seed).shuffle(order)
    return [opts[i] for i in order], order.index(0)


def load_questions() -> dict[int, list]:
    out: dict[int, list] = {}
    for f in sorted((HERE / "savollar").glob("*.py")):
        spec = importlib.util.spec_from_file_location(f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for n, qs in mod.SAVOLLAR.items():
            if n in out:
                ERRORS.append(f"{f.name}: {n}-dars savollari ikkinchi marta yozilgan")
            out[n] = qs
    return out


def build_quiz(where: str, key: str, items: list):
    qs, correct, explain = [], [], []
    if items and not 5 <= len(items) <= 10:
        ERRORS.append(f"{where}: testda 5–10 savol bo'lishi kerak, {len(items)} ta bor")
    for i, (q, options, why) in enumerate(items):
        if len(options) != 4 or len(set(options)) != 4:
            ERRORS.append(f"{where} savol {i + 1}: 4 ta har xil variant kerak")
        opts, c = shuffled(f"{key}:{i}", options[0], options[1:])
        qs.append({"q": md(q), "options": [md(o) for o in opts]})
        correct.append(c)
        explain.append(md(why))
    return qs, correct, explain


# ---------------------------------------------------------------- yig'ish
def main() -> int:
    dump = json.loads(subprocess.run(["node", str(HERE / "dump.cjs")], capture_output=True, check=True,
                                     encoding="utf8").stdout)
    for e in dump["errors"]:
        if not KUTILGAN_XATO.search(e) or ("misol" in e and "15-dars" not in e):
            ERRORS.append("Sintaksis: " + e)
    questions = load_questions()
    known = {L["n"] for L in dump["lessons"]}
    for n in questions:
        if n not in known:
            ERRORS.append(f"savollar: {n}-dars yo'q")

    topics, lessons, answers = [], {}, {}
    current = None
    for L in dump["lessons"]:
        section = L.get("section") or "DOM: asoslar"
        if current is None or current["title"] != section:
            current = {"id": len(topics) + 1, "group": group_of(section), "title": section,
                       "emoji": EMOJI.get(section, "📘"), "lessons": [], "homework": "", "_titles": []}
            topics.append(current)
        lid = f"{current['id']}.{len(current['lessons']) + 1}"
        qs, correct, explain = build_quiz(f"{L['n']}-dars", f"{SLUG}:{lid}", questions.get(L["n"], []))
        lessons[lid] = {"id": lid, "topic": current["id"], "title": L["title"], "html": lesson_html(L),
                        "hasInit": False, "exercises": [], "quiz": qs, "source_n": L["n"]}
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

    (OUT / "lessons").mkdir(parents=True, exist_ok=True)
    for old in (OUT / "lessons").glob("*.json"):
        if old.stem not in lessons:
            old.unlink()
    for lid, data in lessons.items():
        (OUT / "lessons" / f"{lid}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf8")
    (OUT / "course.json").write_text(json.dumps({"slug": SLUG, "topics": topics, "extra_questions": {}},
                                                ensure_ascii=False, indent=1), encoding="utf8")
    (OUT / "answers.json").write_text(json.dumps({"lessons": answers, "extra": {}}, ensure_ascii=False, indent=1),
                                      encoding="utf8")
    nq = sum(len(a["quiz"]) for a in answers.values())
    with_q = sum(1 for a in answers.values() if a["quiz"])
    ex = sum(len(L.get("examples") or []) for L in dump["lessons"])
    tk = sum(len(L.get("tasks") or []) for L in dump["lessons"])
    print(f"✅ {len(topics)} mavzu, {len(lessons)} dars, {ex} misol, {tk} mashq; test savollari: {nq} "
          f"({with_q} darsda, {len(lessons) - with_q} dars hali savolsiz).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
