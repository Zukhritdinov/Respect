"""Python kursini yig'uvchi skript.

Darslar oddiy Python fayllarida (t01.py, t02.py, ...) yoziladi. Bu skript:
  1) har bir kod misolini haqiqatan ishga tushirib, yozilgan natija bilan solishtiradi;
  2) test variantlarini aralashtiradi (to'g'ri javob har xil o'rinda bo'ladi);
  3) to'g'ri javoblarni faqat answers.json ga yozadi (dars faylida bo'lmaydi);
  4) backend/content/python/ ichiga course.json, answers.json va lessons/<id>.json yozadi.

Ishga tushirish (loyiha ildizidan):
    python tools/python_course/build.py
Xato topilsa — hech narsa yozilmaydi va xato sababi ko'rsatiladi.
"""
from __future__ import annotations

import builtins
import contextlib
import hashlib
import html
import importlib
import io
import json
import os
import tempfile
import keyword
import random
import re
import threading
import faulthandler
import sys
import tokenize
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SLUG = "python"
OUT = ROOT / "backend" / "content" / SLUG
TOPIC_DIR = HERE
TOPIC_MODULES = sorted(p.stem for p in HERE.glob("t[0-9][0-9].py"))
MERGE = False  # True: faqat qayta yozilgan mavzular almashtiriladi, qolganlari course.json'da saqlanadi


def configure(slug: str, topic_dir: Path, pattern: str, merge: bool) -> None:
    """Boshqa kurs (masalan fastapi) uchun sozlash: mavzu fayllari papkasi, nomlar shabloni va birlashtirish rejimi."""
    global SLUG, OUT, TOPIC_DIR, TOPIC_MODULES, MERGE
    SLUG, TOPIC_DIR, MERGE = slug, topic_dir, merge
    OUT = ROOT / "backend" / "content" / slug
    TOPIC_MODULES = sorted(p.stem for p in topic_dir.glob(pattern))

BUILTIN_NAMES = set(dir(builtins))
ERRORS: list[str] = []
STRICT_STYLE = False  # mavzu fayli STYLE = 2 deb belgilasa — qat'iy uslub tekshiruvi


# ---------------------------------------------------------------- matn
def md(text: str) -> str:
    """Kichik belgilash: `kod`, **qalin**, [[yangi qator]]. Qolgan hammasi HTML-escape qilinadi."""
    out = html.escape(text, quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", out)
    return out


def norm(s: str) -> str:
    """Server mashq javobini qanday solishtirsa, xuddi shunday (app/quiz.py: norm)."""
    return re.sub(r"\s+", "", s).replace('"', "'").lower()


def highlight(code: str) -> str:
    """Python kodini rangli qiladi (k=kalit so'z, s=satr, c=izoh, t=built-in)."""
    lines = code.splitlines(keepends=True)
    starts = [0]
    for ln in lines:
        starts.append(starts[-1] + len(ln))

    def off(pos):
        return starts[pos[0] - 1] + pos[1]

    try:
        toks = list(tokenize.generate_tokens(io.StringIO(code).readline))
    except (tokenize.TokenError, SyntaxError, IndentationError):
        return html.escape(code, quote=False)
    spans: list[tuple[int, int, str]] = []
    fstart = None
    for tok in toks:
        name = tokenize.tok_name[tok.type]
        if name == "FSTRING_START":
            fstart = off(tok.start)
            continue
        if name == "FSTRING_END" and fstart is not None:
            spans.append((fstart, off(tok.end), "s"))
            fstart = None
            continue
        if fstart is not None:
            continue
        cls = None
        if tok.type == tokenize.STRING:
            cls = "s"
        elif tok.type == tokenize.COMMENT:
            cls = "c"
        elif tok.type == tokenize.NAME and keyword.iskeyword(tok.string):
            cls = "k"
        elif tok.type == tokenize.NAME and tok.string in BUILTIN_NAMES:
            cls = "t"
        if cls:
            spans.append((off(tok.start), off(tok.end), cls))
    res, pos = [], 0
    for a, b, cls in spans:
        if a < pos:
            continue
        res.append(html.escape(code[pos:a], quote=False))
        res.append(f'<span class="{cls}">{html.escape(code[a:b], quote=False)}</span>')
        pos = b
    res.append(html.escape(code[pos:], quote=False))
    return "".join(res)


# ---------------------------------------------------------------- kodni ishga tushirish
def run_code(code: str, stdin: list[str] | None, files: dict[str, str] | None = None, http=None):
    """Kodni vaqtinchalik bo'sh papkada ishga tushiradi (fayl misollari loyihani ifloslantirmasin).

    files — misoldan oldin papkada yaratiladigan fayllar: {"nom.txt": "ichidagi matn"}.
    Shu papkadagi .py fayllarni misol `import` qila oladi.
    """
    old_cwd = os.getcwd()
    old_modules = set(sys.modules)
    with tempfile.TemporaryDirectory() as tmp:
        for name, text in (files or {}).items():
            path = Path(tmp) / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf8", newline="\n")  # Windows'da ham \n: natija OS'ga bog'liq bo'lmasin
        os.chdir(tmp)
        sys.path.insert(0, tmp)
        try:
            return _run(code, stdin, http)
        finally:
            sys.path.remove(tmp)
            os.chdir(old_cwd)
            for m in set(sys.modules) - old_modules:  # misol import qilgan o'z modullarini unutamiz
                mod_file = getattr(sys.modules[m], "__file__", "") or ""
                if mod_file.startswith(tmp):
                    del sys.modules[m]


def http_requests(app, requests) -> str:
    """FastAPI ilovasiga TestClient orqali so'rovlar yuboradi va natijani terminal ko'rinishida qaytaradi.

    requests: [("GET", "/items/5"), ("POST", "/items/", {"json": {...}}), ...]
    """
    from fastapi.testclient import TestClient

    lines = []
    with TestClient(app) as client:
        for req in requests:
            method, path = req[0], req[1]
            kwargs = req[2] if len(req) > 2 else {}
            r = client.request(method, path, **{k: v for k, v in kwargs.items() if k != "show_headers"})
            lines.append(f"→ {method} {path}")
            hdrs = kwargs.get("headers") or {}
            for k, v in (hdrs.items() if isinstance(hdrs, dict) else hdrs):
                lines.append(f"  {k}: {v}")
            if "json" in kwargs:
                lines.append("  body: " + json.dumps(kwargs["json"], ensure_ascii=False))
            elif "content" in kwargs:
                lines.append("  body (JSON emas): " + str(kwargs["content"]))
            if "data" in kwargs:  # HTML forma maydonlari
                lines.append("  forma: " + ", ".join(f"{k}={v}" for k, v in kwargs["data"].items()))
            if "files" in kwargs:  # yuklangan fayllar: (maydon, (fayl_nomi, baytlar[, turi]))
                fl = kwargs["files"]
                for maydon, f in (fl.items() if isinstance(fl, dict) else fl):
                    tur = f[2] if len(f) > 2 else "?"
                    lines.append(f"  fayl: {maydon} = {f[0]} ({len(f[1])} bayt, {tur})")
            ctype = r.headers.get("content-type", "")
            if "json" in ctype and "jsonl" not in ctype and r.content:  # JSON Lines oqimi matn sifatida ko'rsatiladi
                body = json.dumps(r.json(), ensure_ascii=False)
            else:
                body = r.text
            lines.append(f"← {r.status_code}")
            for k in kwargs.get("show_headers", []):  # javobdagi header'larni ko'rsatish (so'rovga yuborilmaydi)
                for v in r.headers.get_list(k):
                    lines.append(f"  {k}: {v}")
            if body:
                lines.append(body)
            lines.append("")
    return "\n".join(lines).rstrip("\n") + "\n"


def _run(code: str, stdin: list[str] | None, http=None):
    buf = io.StringIO()
    feed = list(stdin or [])

    def fake_input(prompt=""):
        if not feed:
            raise RuntimeError("stdin tugadi: misol uchun yetarli kiritish berilmagan")
        val = feed.pop(0)
        buf.write(str(prompt) + val + "\n")  # terminalda foydalanuvchi yozgani ham ko'rinadi
        return val

    # HTTP misollarda fayl modul sifatida yuklanadi (uvicorn.run kabi __main__ bloklari ishlamasin)
    # Misol haqiqiy modul sifatida sys.modules ga yoziladi: Pydantic/FastAPI tur izohlarini modul nomi orqali
    # qidiradi (masalan Annotated[Model, Query()]); ro'yxatda bo'lmasa "is not fully defined" xatosi chiqadi.
    name = "misol" if http else "__main__"
    # SQLModel jadvallari umumiy MetaData'da saqlanadi: oldingi misoldagi `Kitob` jadvali keyingi misolda
    # "Table 'kitob' is already defined" xatosini beradi. Har misol bo'sh MetaData bilan boshlanadi.
    if "sqlmodel" in sys.modules:
        sys.modules["sqlmodel"].SQLModel.metadata.clear()
    mod = types.ModuleType(name)
    mod.__dict__["input"] = fake_input
    env = mod.__dict__
    saved = sys.modules.get(name)
    sys.modules[name] = mod
    err = None
    try:
        with contextlib.redirect_stdout(buf):
            try:
                exec(compile(code, "<misol>", "exec", dont_inherit=True), env)
                if http:
                    if "app" not in env:
                        raise RuntimeError("HTTP misolda `app` topilmadi")
                    buf.write(http_requests(env["app"], http))
            except Exception as e:  # noqa: BLE001 — misoldagi xato kutilgan bo'lishi mumkin
                err = f"{type(e).__name__}: {e}"
    finally:
        if saved is None:
            sys.modules.pop(name, None)
        else:
            sys.modules[name] = saved
    return buf.getvalue(), err


MAX_SECONDS = 90  # bitta misol uchun; osilib qolgan misol yig'ishni cheksiz to'xtatib qo'ymasin


def _hang(where: str) -> None:
    print(f"❌ {where}: misol {MAX_SECONDS} soniyada tugamadi (osilib qoldi), hech narsa yozilmadi:", file=sys.__stderr__, flush=True)
    faulthandler.dump_traceback(file=sys.__stderr__, all_threads=True)
    os._exit(2)


def check_code(where: str, block: dict) -> str:
    """Misolni tekshiradi va natija HTML'ini qaytaradi."""
    if not block.get("run", True):
        return block.get("out", "")
    if "syntax" in block:  # ataylab sintaksis xatosi bor misol
        try:
            compile(block["code"], "<misol>", "exec", dont_inherit=True)
            ERRORS.append(f"{where}: SyntaxError kutilgan edi, lekin kod to'g'ri")
        except SyntaxError as e:
            if block["syntax"] not in f"{type(e).__name__}: {e.msg}":
                ERRORS.append(f"{where}: kutilgan '{block['syntax']}', aslida '{type(e).__name__}: {e.msg}'")
        return block.get("out", "")
    qoriqchi = threading.Timer(MAX_SECONDS, _hang, [where])
    qoriqchi.daemon = True
    qoriqchi.start()
    try:
        out, err = run_code(block["code"], block.get("stdin"), block.get("files"), block.get("http"))
    finally:
        qoriqchi.cancel()
    want = block.get("out")
    if want is not None and out.rstrip("\n") != want.rstrip("\n"):
        ERRORS.append(f"{where}: natija mos emas\n--- kutilgan:\n{want}\n--- aslida:\n{out}")
    want_err = block.get("error")
    # Xato matni boshlanishi bo'yicha solishtiriladi: yangi Python versiyalari oxiriga
    # qo'shimcha tafsilot qo'shishi mumkin (masalan 3.14: "... (expected 2, got 3)").
    if (want_err is None) != (err is None) or (want_err and not err.startswith(want_err)):
        ERRORS.append(f"{where}: xato mos emas: kutilgan {want_err!r}, aslida {err!r}")
    shown = out.rstrip("\n")
    if err:
        shown += ("\n" if shown else "") + "Traceback (most recent call last):\n  ...\n" + err
    return shown


# ---------------------------------------------------------------- dars bloklari
def render_block(where: str, b) -> str:
    kind = b[0]
    if kind == "h":
        return f"<h2>{md(b[1])}</h2>"
    if kind == "h3":
        return f"<h3>{md(b[1])}</h3>"
    if kind == "p":
        return f"<p>{md(b[1])}</p>"
    if kind == "html":  # tayyor HTML (jadval, sxema)
        return b[1]
    if kind == "list":
        return "<ul>" + "".join(f"<li>{md(x)}</li>" for x in b[1]) + "</ul>"
    if kind == "steps":
        return "<ol>" + "".join(f"<li>{md(x)}</li>" for x in b[1]) + "</ol>"
    if kind in ("tip", "idea", "warn", "life"):
        title = {"tip": "📌 Eslatma", "idea": "💡 Maslahat", "warn": "⚠️ Xato qilmang", "life": "🔍 Hayotiy misol"}[kind]
        return f'<div class="{kind}"><b>{title}:</b> {md(b[1])}</div>'
    if kind == "table":
        head, *rows = b[1]
        h = "".join(f"<th>{md(c)}</th>" for c in head)
        r = "".join("<tr>" + "".join(f"<td>{md(c)}</td>" for c in row) + "</tr>" for row in rows)
        return f"<table><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>"
    if kind == "shell":  # terminal buyruqlari (ishga tushirilmaydi)
        return f'<pre class="shell">{html.escape(b[1], quote=False)}</pre>'
    if kind == "code":
        block = b[1]
        code = block["code"].strip("\n")
        block["code"] = code
        out = check_code(where, block)
        parts = []
        if block.get("title"):
            parts.append(f'<p class="ex-title">🧪 {md(block["title"])}</p>')
        for fname, ftext in (block.get("files") or {}).items():
            if block.get("show_files", True):
                body_html = highlight(ftext.rstrip("\n")) if fname.endswith(".py") else html.escape(ftext.rstrip("\n"), quote=False)
                parts.append(f'<p class="ex-title">📄 {html.escape(fname)}</p><pre class="{"" if fname.endswith(".py") else "out"}">{body_html}</pre>')
        if block.get("files") and block.get("show_files", True):
            parts.append('<p class="ex-title">🧪 Dastur</p>')
        parts.append(f"<pre>{highlight(code)}</pre>")
        lines = block.get("lines")
        if lines:
            src = code.split("\n")
            rows = []
            for num, text in lines:
                if not 1 <= num <= len(src):
                    ERRORS.append(f"{where}: {num}-qator yo'q (kodda {len(src)} qator)")
                    continue
                rows.append(
                    f"<tr><td>{num}</td><td><code>{highlight(src[num - 1].strip())}</code></td><td>{md(text)}</td></tr>"
                )
            # Har bir qatorni tushuntirish shart emas: oddiy qatorlar o'tkazib yuboriladi.
            # Lekin tushuntirish bo'lsa, u "Ro'yxat." kabi bir so'zli emas, mazmunli gap bo'lishi kerak.
            if STRICT_STYLE:
                for num, text in lines:
                    if len(text) < 25:
                        ERRORS.append(f"{where}: {num}-qator izohi juda qisqa ({text!r}) — nima uchun shunday ekanini tushuntiring")
            parts.append(
                '<table class="lines"><thead><tr><th>Qator</th><th>Kod</th><th>Nima qiladi</th></tr></thead><tbody>'
                + "".join(rows) + "</tbody></table>"
            )
        if out:
            label = "Natijani ko'rish" if block.get("hide", True) else "Natija"
            stdin_note = ""
            if block.get("stdin"):
                stdin_note = '<p class="muted small">Misolda foydalanuvchi kiritgan qiymatlar: ' + ", ".join(
                    f"<code>{html.escape(s)}</code>" for s in block["stdin"]) + "</p>"
            body = f'<pre class="out">{html.escape(out, quote=False)}</pre>{stdin_note}'
            if block.get("hide", True):
                parts.append(f'<details class="out"><summary>▶ {label}</summary>{body}</details>')
            else:
                parts.append(f'<p class="out-label">Natija:</p>{body}')
        return "\n".join(parts)
    if kind == "summary":
        return '<div class="summary"><b>📝 Xulosa</b><ul>' + "".join(f"<li>{md(x)}</li>" for x in b[1]) + "</ul></div>"
    ERRORS.append(f"{where}: noma'lum blok turi {kind!r}")
    return ""


def shuffled(key: str, correct: str, wrong: list[str]) -> tuple[list[str], int]:
    """Variantlarni barqaror (har safar bir xil) aralashtiradi; to'g'ri javob indeksini qaytaradi."""
    opts = [correct, *wrong]
    seed = int(hashlib.sha256(key.encode()).hexdigest()[:12], 16)
    order = list(range(len(opts)))
    random.Random(seed).shuffle(order)
    return [opts[i] for i in order], order.index(0)


def build_quiz(where: str, key_prefix: str, items):
    qs, correct, explain = [], [], []
    for i, item in enumerate(items):
        q, options, why = item
        if len(options) != 4:
            ERRORS.append(f"{where} savol {i + 1}: 4 ta variant kerak, {len(options)} ta bor")
        if len(set(options)) != len(options):
            ERRORS.append(f"{where} savol {i + 1}: bir xil variantlar bor")
        opts, c = shuffled(f"{key_prefix}:{i}", options[0], options[1:])
        qs.append({"q": md(q), "options": [md(o) for o in opts]})
        correct.append(c)
        explain.append(md(why))
    return qs, correct, explain


def simulators() -> dict:
    """Eski kursdan tiklangan interaktiv simulyatorlar (bo'lmasa — bo'sh): {dars id: [{"eski": id, "html": ...}]}."""
    f = TOPIC_DIR / "simulyatorlar.json"
    return json.loads(f.read_text(encoding="utf8")) if f.exists() else {}


def build_lesson(topic: dict, lesson: dict):
    lid = lesson["id"]
    where = f"dars {lid}"
    if not lid.startswith(f"{topic['id']}."):
        ERRORS.append(f"{where}: id mavzu raqami bilan boshlanishi kerak")
    parts = [render_block(f"{where} / {i + 1}-blok", b) for i, b in enumerate(lesson["body"])]
    sims = simulators().get(lid, [])
    if sims:  # simulyatorlar dars xulosasidan oldin turadi; data-sim — legacy.js dagi eski dars raqami
        blocks = "\n".join(f'<div data-sim="{s["eski"]}">{s["html"]}</div>' for s in sims)
        parts.insert(-1, f"<section class=\"sims\"><h2>🧪 Sinab ko'ring</h2>\n{blocks}\n</section>")
    body = "\n".join(parts)
    n = len(lesson["quiz"])
    if not 5 <= n <= 10:
        ERRORS.append(f"{where}: testda 5–10 savol bo'lishi kerak, {n} ta bor")
    if not lesson["body"] or lesson["body"][-1][0] != "summary":
        ERRORS.append(f"{where}: dars xulosa (summary) bilan tugashi kerak")
    qs, correct, explain = build_quiz(where, f"{SLUG}:{lid}", lesson["quiz"])
    exercises, accepted = [], []
    for j, ex in enumerate(lesson["exercises"]):
        q, answers = ex[0], ex[1]
        check = ex[2] if len(ex) > 2 else None
        if check is not None:  # "natija nima?" mashqi: javobni kodni ishlatib tekshiramiz
            out, err = run_code(check, None)
            got = (err or out).strip()
            # "qaysi xato?" mashqlarida javob — faqat xato turi (masalan ValueError)
            variants = {norm(got)} | ({norm(err.split(":")[0])} if err else set())
            if not variants & {norm(a) for a in answers}:
                ERRORS.append(f"{where} mashq {j + 1}: kod natijasi {got!r}, qabul qilinadigan javoblar {answers}")
        if "\n" in q:
            # ko'p qatorli kod: savol matni + kodning o'zi alohida blokda (bo'sh joylar saqlanadi)
            if check is None:
                ERRORS.append(f"{where} mashq {j + 1}: ko'p qatorli mashqda tekshiruv kodi bo'lishi kerak")
            exercises.append({"q": f"{md(q.split(chr(10))[0])}<pre class=\"ex-code\">{highlight(check or '')}</pre>"})
        else:
            exercises.append({"q": md(q)})
        accepted.append(answers)
    data = {
        "id": lid, "topic": topic["id"], "title": lesson["title"], "html": body,
        "hasInit": bool(sims), "exercises": exercises, "quiz": qs,
    }
    ans = {"exercises": accepted, "quiz": correct, "explain": explain}
    ref = {"id": lid, "title": lesson["title"], "quiz": n, "exercises": len(exercises)}
    return data, ans, ref


def main() -> int:
    sys.path.insert(0, str(TOPIC_DIR))
    topics, lessons, answers, extra_q, extra_a = [], {}, {}, {}, {}
    for name in TOPIC_MODULES:
        if not (TOPIC_DIR / f"{name}.py").exists():
            print(f"⚠️  {name}.py hali yo'q — o'tkazib yuborildi")
            continue
        mod = importlib.import_module(name)
        global STRICT_STYLE
        STRICT_STYLE = getattr(mod, "STYLE", 1) >= 2
        t = mod.TOPIC
        refs = []
        for lesson in mod.LESSONS:
            data, ans, ref = build_lesson(t, lesson)
            if data["id"] in lessons:
                ERRORS.append(f"takroriy dars id: {data['id']}")
            lessons[data["id"]] = data
            answers[data["id"]] = ans
            refs.append(ref)
        hw = mod.HOMEWORK
        homework = (
            f'<div class="card"><h3>🏠 Uy vazifasi</h3>{"".join("<p>" + md(p).replace(chr(10), "<br>") + "</p>" for p in hw)}'
            f'<div class="idea">💡 Vazifani bajargach, <b>mavzu yakuniy testi</b>ni topshiring.</div></div>'
        )
        topics.append({
            "id": t["id"], "group": t["group"], "title": t["title"], "emoji": t["emoji"],
            "description": t["description"], "lessons": refs, "homework": homework,
        })
        if getattr(mod, "EXTRA", None):
            qs, correct, explain = build_quiz(f"mavzu {t['id']} yakuniy", f"{SLUG}:x{t['id']}", mod.EXTRA)
            extra_q[str(t["id"])] = qs
            extra_a[str(t["id"])] = correct
    if ERRORS:
        print(f"❌ {len(ERRORS)} ta xato topildi, hech narsa yozilmadi:\n")
        for e in ERRORS:
            print(" -", e, "\n")
        return 1
    (OUT / "lessons").mkdir(parents=True, exist_ok=True)
    new_ids = {t["id"] for t in topics}
    if MERGE:
        # Birlashtirish: eski kursdagi qayta yozilmagan mavzular, ularning darslari va javoblari saqlanadi
        old_course = json.loads((OUT / "course.json").read_text(encoding="utf8"))
        old_answers = json.loads((OUT / "answers.json").read_text(encoding="utf8"))
        replaced_lessons = {l["id"] for t in old_course["topics"] if t["id"] in new_ids for l in t["lessons"]}
        for lid in replaced_lessons - set(lessons):
            f = OUT / "lessons" / f"{lid}.json"
            if f.exists():
                f.unlink()
        by_id = {t["id"]: t for t in old_course["topics"]}
        by_id.update({t["id"]: t for t in topics})
        all_topics = [by_id[k] for k in sorted(by_id)]
        kept_answers = {k: v for k, v in old_answers["lessons"].items() if k not in replaced_lessons}
        answers = {**kept_answers, **answers}
        old_extra_q = {k: v for k, v in old_course.get("extra_questions", {}).items() if int(k) not in new_ids}
        old_extra_a = {k: v for k, v in old_answers.get("extra", {}).items() if int(k) not in new_ids}
        extra_q = {**old_extra_q, **extra_q}
        extra_a = {**old_extra_a, **extra_a}
    else:
        for old in (OUT / "lessons").glob("*.json"):
            if old.stem not in lessons:
                old.unlink()
        all_topics = topics
    for lid, data in lessons.items():
        (OUT / "lessons" / f"{lid}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf8")
    course = {"slug": SLUG, "topics": all_topics, "extra_questions": extra_q}
    (OUT / "course.json").write_text(json.dumps(course, ensure_ascii=False, indent=1), encoding="utf8")
    (OUT / "answers.json").write_text(
        json.dumps({"lessons": answers, "extra": extra_a}, ensure_ascii=False, indent=1), encoding="utf8")
    nq = sum(len(answers[l]["quiz"]) for l in lessons)
    nex = sum(len(answers[l]["exercises"]) for l in lessons)
    nx = sum(len(extra_a.get(str(i), [])) for i in new_ids)
    extra_note = f" (kursda jami {len(all_topics)} mavzu)" if MERGE else ""
    print(f"✅ {len(topics)} mavzu, {len(lessons)} dars, {nex} mashq, {nq} dars savoli + {nx} yakuniy savol{extra_note}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
