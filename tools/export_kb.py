"""Respect School kurslarini AI bilim bazasiga eksport qiladi.

    python tools/export_kb.py [chiqish_papkasi]      (standart: D:/RespectSchool_AI_Baza)

Yaratadi (har safar qaytadan):
    kurslar/<kurs>/darslar.jsonl   — dars matni (HTML'dan tozalangan, kod bloklari ```python bilan)
    kurslar/<kurs>/savollar.jsonl  — test savollari, to'g'ri javob va izoh
    kurslar/<kurs>/mashqlar.jsonl  — mashqlar va qabul qilinadigan javoblar
    qa/<kurs>.jsonl                — model o'rgatish uchun savol-javob (chat formatida)
eslatmalar/ va manbalar/ papkalariga tegmaydi.
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "backend" / "content"
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("D:/RespectSchool_AI_Baza")


def clean(fragment: str) -> str:
    """Dars HTML'ini o'qiladigan matnga aylantiradi (kod bloklari markdown ko'rinishida)."""
    s = fragment or ""
    s = re.sub(r"<script.*?</script>|<style.*?</style>", "", s, flags=re.S)
    s = re.sub(r'<section class="sims">.*?</section>', "", s, flags=re.S)  # interaktiv simulyatorlar matn emas

    def pre(m):
        cls = m.group(1) or ""
        body = html.unescape(re.sub(r"<[^>]+>", "", m.group(2)))
        lang = "" if ("out" in cls or "shell" in cls) else "python"
        label = "Natija:\n" if "out" in cls else ""
        return f"\n{label}```{lang}\n{body.strip()}\n```\n"

    s = re.sub(r'<pre(?: class="([^"]*)")?>(.*?)</pre>', pre, s, flags=re.S)
    s = re.sub(r"<summary>.*?</summary>", "", s, flags=re.S)
    s = re.sub(r"<tr>", "\n", s)
    s = re.sub(r"</t[dh]>", " | ", s)
    s = re.sub(r"<li>", "\n- ", s)
    s = re.sub(r"<h[23][^>]*>", "\n\n## ", s)
    s = re.sub(r"</(p|div|h[23]|table|ul|ol)>", "\n", s)
    s = re.sub(r"<br\s*/?>", "\n", s)
    s = re.sub(r"<code>(.*?)</code>", r"`\1`", s, flags=re.S)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    s = re.sub(r"[ \t]+\n", "\n", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()


def plain(fragment: str) -> str:
    s = re.sub(r"<code>(.*?)</code>", r"`\1`", fragment or "", flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def export_course(slug: str, title: str) -> dict:
    d = CONTENT / slug
    course = json.loads((d / "course.json").read_text(encoding="utf8"))
    answers = json.loads((d / "answers.json").read_text(encoding="utf8"))
    darslar, savollar, mashqlar, qa = [], [], [], []
    for t in course["topics"]:
        for ref in t["lessons"]:
            lid = ref["id"]
            p = d / "lessons" / f"{lid}.json"
            if not p.exists():
                continue
            lesson = json.loads(p.read_text(encoding="utf8"))
            ans = answers["lessons"].get(lid, {})
            matn = clean(lesson.get("html", ""))
            base = {"kurs": slug, "mavzu_id": t["id"], "mavzu": t["title"], "daraja": t.get("group", ""), "dars_id": lid}
            if matn:
                darslar.append({"id": f"{slug}:{lid}", **base, "sarlavha": lesson["title"], "matn": matn, "manba": "Respect School"})
                qa.append({"messages": [{"role": "user", "content": f"{title}: \"{lesson['title']}\" mavzusini tushuntirib bering."},
                                        {"role": "assistant", "content": matn}], "manba": f"{slug}:{lid}"})
            correct = ans.get("quiz", [])
            explain = ans.get("explain") or [None] * len(correct)
            for i, q in enumerate(lesson.get("quiz", [])):
                if i >= len(correct):
                    break
                opts = [plain(o) for o in q["options"]]
                c = correct[i]
                izoh = plain(explain[i]) if i < len(explain) and explain[i] else ""
                savol = plain(q["q"])
                savollar.append({"id": f"{slug}:{lid}:q{i}", **base, "savol": savol, "variantlar": opts, "togri": c,
                                 "togri_javob": opts[c], "izoh": izoh, "manba": "Respect School"})
                javob = f"To'g'ri javob: {opts[c]}." + (f" {izoh}" if izoh else "")
                qa.append({"messages": [{"role": "user", "content": f"{savol}\nVariantlar: " + "; ".join(opts)},
                                        {"role": "assistant", "content": javob}], "manba": f"{slug}:{lid}:q{i}"})
            for j, ex in enumerate(lesson.get("exercises", [])):
                acc = ans.get("exercises", [])
                qabul = acc[j] if j < len(acc) else []
                mashqlar.append({"id": f"{slug}:{lid}:e{j}", **base, "topshiriq": clean(ex["q"]) if "<pre" in ex["q"] else plain(ex["q"]),
                                 "javoblar": qabul, "manba": "Respect School"})
    for tid, qs in course.get("extra_questions", {}).items():
        cs = answers.get("extra", {}).get(tid, [])
        for i, q in enumerate(qs):
            if i >= len(cs):
                break
            opts = [plain(o) for o in q["options"]]
            savollar.append({"id": f"{slug}:x{tid}:q{i}", "kurs": slug, "mavzu_id": int(tid), "dars_id": None, "savol": plain(q["q"]),
                             "variantlar": opts, "togri": cs[i], "togri_javob": opts[cs[i]], "izoh": "", "manba": "Respect School"})
    out = OUT / "kurslar" / slug
    write_jsonl(out / "darslar.jsonl", darslar)
    write_jsonl(out / "savollar.jsonl", savollar)
    write_jsonl(out / "mashqlar.jsonl", mashqlar)
    write_jsonl(OUT / "qa" / f"{slug}.jsonl", qa)
    return {"darslar": len(darslar), "savollar": len(savollar), "mashqlar": len(mashqlar), "qa": len(qa)}


def main() -> None:
    catalog = json.loads((CONTENT / "catalog.json").read_text(encoding="utf8"))["courses"]
    for c in catalog:
        if c["status"] != "ready":
            continue
        stats = export_course(c["slug"], c["title"])
        print(f"{c['slug']:<11} {stats}")
    print("Saqlandi:", OUT)


if __name__ == "__main__":
    main()
