r"""
build.py — CSS KURSI GENERATORI
===============================
darslar/*.md  ->  ../js/course.js

Ishga tushirish (css-kurs papkasida):
    python manba\build.py

Dars fayli tuzilishi:
    ---
    title: Dars nomi
    module: Bo'lim nomi
    goal: Bu darsda nimani o'rganamiz (bir gap)
    mdn: color, Web/CSS/CSS_colors      <- MDN sahifalari (vergul bilan)
    ---
    Oddiy Markdown matn ...

    @demo 180                           <- jonli misol (raqam — natija oynasi balandligi)
    <div class="box">Salom</div>        <- HTML qismi
    --- css
    .box { color: red; }                <- CSS qismi
    @end

    @task Mashq nomi                    <- mashq
    Shart (Markdown)
    --- html
    ...boshlang'ich HTML...
    --- css
    ...boshlang'ich CSS...
    --- yechim
    ...to'g'ri CSS...
    --- tekshir                         <- avtomatik tekshiruv: selektor | xossa | kutilgan qiymat
    .box | width | 200px
    @end

    ::: tip Sarlavha                    <- rangli quti: tip | info | warn | check | error
    matn
    :::
"""

import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
COURSE = HERE.parent
LESSONS_DIR = HERE / "darslar"
OUT = COURSE / "js" / "course.js"
MDN = "https://developer.mozilla.org/ru/docs/"

CALLOUT_TITLES = {
    "tip": "Maslahat",
    "info": "Bilib qo'ying",
    "warn": "Diqqat",
    "check": "O'zingizni tekshiring",
    "error": "Ko'p uchraydigan xato",
}


class BuildError(Exception):
    pass


# =============================== MARKDOWN ===============================
def inline(text: str) -> str:
    """Satr ichidagi Markdown: `kod`, **qalin**, *qiya*, [havola](url)."""
    codes = []

    def keep_code(m):
        codes.append(html.escape(m.group(1), quote=False))
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", keep_code, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*([^*\s][^*]*?)\*(?![\w*])", r"<em>\1</em>", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: link(m.group(1), m.group(2)), text)
    text = re.sub(r"\x00(\d+)\x00", lambda m: f"<code>{codes[int(m.group(1))]}</code>", text)
    return text


def link(label: str, url: str) -> str:
    if url.startswith("#"):
        return f'<a href="{url}">{label}</a>'
    return f'<a href="{url}" target="_blank" rel="noopener">{label}</a>'


BLOCK_START = r"(```|:::|#{2,4}\s|\||(?:[-*]|\d+\.)\s|>\s)"


def markdown(src: str) -> str:
    lines = src.split("\n")
    out, i = [], 0
    while i < len(lines):
        stripped = lines[i].strip()
        if not stripped:
            i += 1
            continue
        if stripped.startswith("```"):
            lang = stripped[3:].strip() or "text"
            body = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                body.append(lines[i])
                i += 1
            i += 1
            code = html.escape("\n".join(body), quote=False)
            out.append(f'<pre class="snippet"><code data-lang="{lang}">{code}</code></pre>')
            continue
        m = re.match(r":::\s*(\w+)\s*(.*)$", stripped)
        if m:
            kind, title = m.group(1), m.group(2).strip()
            if kind not in CALLOUT_TITLES:
                raise BuildError(f"Noma'lum quti turi: {kind}")
            body = []
            i += 1
            while i < len(lines) and lines[i].strip() != ":::":
                body.append(lines[i])
                i += 1
            i += 1
            title = title or CALLOUT_TITLES[kind]
            out.append(f'<div class="callout callout-{kind}"><div class="callout-title">{inline(title)}</div>'
                       f'{markdown(chr(10).join(body))}</div>')
            continue
        m = re.match(r"(#{2,4})\s+(.*)$", stripped)
        if m:
            level = len(m.group(1))
            out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            i += 1
            continue
        if stripped == "---":
            out.append("<hr>")
            i += 1
            continue
        if stripped.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            out.append(table(rows))
            continue
        if stripped.startswith("> "):
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip()[1:].strip())
                i += 1
            out.append(f"<blockquote>{markdown(chr(10).join(quote))}</blockquote>")
            continue
        if re.match(r"(?:[-*]|\d+\.)\s+", stripped):
            block = []
            while i < len(lines) and lines[i].strip() and not lines[i].strip().startswith("```"):
                block.append(lines[i])
                i += 1
            out.append(md_list(block))
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(BLOCK_START, lines[i].strip()):
            para.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)


def table(rows: list[str]) -> str:
    def cells(row):
        # \| — katak ichidagi "|" belgisi
        return [c.strip().replace("\x01", "|") for c in row.replace("\\|", "\x01").strip("|").split("|")]

    head = cells(rows[0])
    body = [cells(r) for r in rows[2:]] if len(rows) > 1 and set(rows[1]) <= set("|-: ") else [cells(r) for r in rows[1:]]
    th = "".join(f"<th>{inline(c)}</th>" for c in head)
    trs = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
    return f'<div class="table-wrap"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'


def md_list(block: list[str]) -> str:
    items = []
    ordered = bool(re.match(r"\d+\.", block[0].strip()))
    for line in block:
        indent = len(line) - len(line.lstrip())
        s = line.strip()
        marker = re.match(r"(?:[-*]|\d+\.)\s+(.*)$", s)
        if indent < 2 and marker:
            items.append([[marker.group(1)], []])
        elif items:
            if marker or items[-1][1]:
                items[-1][1].append(line[2:] if indent >= 2 else line)
            else:
                items[-1][0].append(s)
    tag = "ol" if ordered else "ul"
    parts = []
    for text, nested in items:
        inner = inline(" ".join(text))
        if nested:
            inner += md_list(nested)
        parts.append(f"<li>{inner}</li>")
    return f"<{tag}>{''.join(parts)}</{tag}>"


# =============================== DARSLAR ===============================
def parse_front_matter(text: str, name: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        raise BuildError(f"{name}: '---' bilan boshlanmagan")
    end = text.index("\n---\n", 4)
    meta = {}
    for line in text[4:end].split("\n"):
        if line.strip():
            key, value = line.split(":", 1)
            meta[key.strip()] = value.strip()
    return meta, text[end + 5:]


def mdn_links(spec: str) -> list[dict]:
    links = []
    for item in filter(None, (s.strip() for s in spec.split(","))):
        path = item if "/" in item else f"Web/CSS/{item}"
        label = item.split("/")[-1].replace("_", " ")
        links.append({"label": label, "url": MDN + path})
    return links


def split_sections(text: str, first: str, allowed: set, where: str) -> dict:
    """'--- nom' qatorlari bo'yicha bo'laklarga ajratadi."""
    sections, name, buf = {}, first, []
    for line in text.split("\n"):
        m = re.match(r"---\s+([\w-]+)\s*$", line)
        if m:
            sections[name] = "\n".join(buf).strip("\n")
            name, buf = m.group(1), []
            if name not in allowed:
                raise BuildError(f"{where}: noma'lum bo'lim '--- {name}'")
        else:
            buf.append(line)
    sections[name] = "\n".join(buf).strip("\n")
    return sections


def parse_checks(text: str, where: str) -> list[list[str]]:
    checks = []
    for line in filter(None, (l.strip() for l in text.split("\n"))):
        parts = [p.strip() for p in line.split("|")]
        if len(parts) != 3:
            raise BuildError(f"{where}: tekshiruv qatori 'selektor | xossa | qiymat' emas: {line}")
        checks.append(parts)
    return checks


def parse_practice(text: str, title: str, where: str) -> dict:
    """Amaliyot: kirish matni, boshlang'ich kod, bir nechta '--- qadam' (har biri o'z '--- tekshir' i bilan), yechim."""
    parts, name, buf = [], "kirish", []
    for line in text.split("\n"):
        m = re.match(r"---\s+([\w-]+)\s*$", line)
        if m:
            parts.append((name, "\n".join(buf).strip("\n")))
            name, buf = m.group(1), []
        else:
            buf.append(line)
    parts.append((name, "\n".join(buf).strip("\n")))
    block = {"type": "practice", "title": title, "intro": "", "html": "", "css": "",
             "solution": None, "solutionHtml": None, "steps": [], "height": 260}
    for name, body in parts:
        if name == "kirish":
            block["intro"] = markdown(body) if body.strip() else ""
        elif name in ("html", "css"):
            block[name] = body
        elif name == "yechim":
            block["solution"] = body
        elif name == "yechim-html":
            block["solutionHtml"] = body
        elif name == "balandlik":
            block["height"] = int(body)
        elif name == "qadam":
            block["steps"].append({"text": markdown(body), "checks": []})
        elif name == "tekshir":
            if not block["steps"]:
                raise BuildError(f"{where}: '--- tekshir' qadamdan oldin kelgan")
            block["steps"][-1]["checks"] = parse_checks(body, where)
        else:
            raise BuildError(f"{where}: noma'lum bo'lim '--- {name}'")
    if not block["steps"]:
        raise BuildError(f"{where}: qadamlar yo'q")
    if block["solution"] is None and block["solutionHtml"] is None:
        raise BuildError(f"{where}: yechim yo'q")
    if block["solution"] is None:
        block["solution"] = block["css"]
    if block["solutionHtml"] is None:
        block["solutionHtml"] = block["html"]
    return block


def parse_quiz(text: str, where: str) -> dict:
    """Test: '? savol' (keyin ixtiyoriy kod bloki), '+ to'g'ri', '- noto'g'ri', '> izoh'."""
    questions, cur, fence = [], None, False
    for line in text.split("\n"):
        s = line.strip()
        if cur is not None and (fence or s.startswith("```")):
            if s.startswith("```"):
                fence = not fence
            cur["body"].append(line)
            continue
        if s.startswith("? "):
            cur = {"body": [s[2:]], "options": [], "explain": []}
            questions.append(cur)
        elif not s:
            continue
        elif cur is None:
            raise BuildError(f"{where}: savoldan oldin matn: {s}")
        elif s[:2] in ("+ ", "- "):
            cur["options"].append({"text": inline(s[2:]), "ok": s[0] == "+"})
        elif s.startswith("> "):
            cur["explain"].append(s[2:])
        else:
            cur["body"].append(line)
    out = []
    for k, q in enumerate(questions, 1):
        right = sum(o["ok"] for o in q["options"])
        if right != 1 or len(q["options"]) < 2:
            raise BuildError(f"{where}: {k}-savolda to'g'ri javob bitta bo'lishi kerak (topildi {right})")
        out.append({"q": markdown("\n".join(q["body"])), "options": q["options"],
                    "explain": inline(" ".join(q["explain"]))})
    if not out:
        raise BuildError(f"{where}: savollar yo'q")
    return {"type": "quiz", "questions": out}


def build_lesson(path: Path, number: int) -> dict:
    meta, body = parse_front_matter(path.read_text(encoding="utf-8").replace("\r\n", "\n"), path.name)
    lines = body.split("\n")
    blocks, md_buf = [], []
    task_no = 0

    def flush():
        text = "\n".join(md_buf).strip()
        md_buf.clear()
        if text:
            blocks.append({"type": "html", "html": markdown(text)})

    def take_until_end(i):
        buf = []
        while i < len(lines) and lines[i].rstrip() != "@end":
            buf.append(lines[i])
            i += 1
        if i >= len(lines):
            raise BuildError(f"{path.name}: @end topilmadi")
        return "\n".join(buf), i + 1

    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("@demo"):
            flush()
            arg = line[5:].strip()
            text, i = take_until_end(i + 1)
            s = split_sections(text, "html", {"css"}, path.name)
            blocks.append({"type": "demo", "height": int(arg or 160),
                           "html": s.get("html", ""), "css": s.get("css", "")})
            continue
        if line.startswith("@task"):
            flush()
            task_no += 1
            title = line[5:].strip()
            text, i = take_until_end(i + 1)
            where = f"{path.name}: '{title}' mashqi"
            s = split_sections(text, "shart", {"html", "css", "yechim", "yechim-html", "tekshir", "balandlik"}, where)
            if "yechim" not in s and "yechim-html" not in s:
                raise BuildError(f"{where}: yechim yo'q")
            blocks.append({
                "type": "task", "n": task_no, "title": title,
                "text": markdown(s.get("shart", "")),
                "html": s.get("html", ""), "css": s.get("css", ""),
                "solution": s.get("yechim", s.get("css", "")),
                "solutionHtml": s.get("yechim-html", s.get("html", "")),
                "checks": parse_checks(s.get("tekshir", ""), where),
                "height": int(s.get("balandlik", "") or 170),
            })
            continue
        if line.startswith("@pytask"):
            flush()
            task_no += 1
            title = line[7:].strip()
            text, i = take_until_end(i + 1)
            where = f"{path.name}: '{title}' Python mashqi"
            s = split_sections(text, "shart", {"kod", "yechim", "tekshir"}, where)
            if not s.get("tekshir", "").strip():
                raise BuildError(f"{where}: '--- tekshir' yo'q")
            blocks.append({
                "type": "pytask", "n": task_no, "title": title,
                "shart": markdown(s.get("shart", "")),
                "start": s.get("kod", ""),
                "sol": s.get("yechim", ""),
                "check": s.get("tekshir", ""),
            })
            continue
        if line.startswith("@amaliyot"):
            flush()
            title = line[9:].strip()
            text, i = take_until_end(i + 1)
            blocks.append(parse_practice(text, title, f"{path.name}: '{title}' amaliyoti"))
            continue
        if line.rstrip() == "@test":
            flush()
            text, i = take_until_end(i + 1)
            blocks.append(parse_quiz(text, f"{path.name}: test"))
            continue
        if line.rstrip() == "@end":
            raise BuildError(f"{path.name}: ortiqcha @end ({i + 1}-qator)")
        md_buf.append(line)
        i += 1
    flush()
    for key in ("title", "module"):
        if key not in meta:
            raise BuildError(f"{path.name}: front matter da '{key}' yo'q")
    return {
        "n": number,
        "slug": path.stem,
        "title": meta["title"],
        "module": meta["module"],
        "goal": meta.get("goal", ""),
        "mdn": mdn_links(meta.get("mdn", "")),
        "blocks": blocks,
    }


def main():
    files = sorted(LESSONS_DIR.glob("*.md"))
    lessons = [build_lesson(p, n) for n, p in enumerate(files, start=1)]
    demos = sum(1 for L in lessons for b in L["blocks"] if b["type"] == "demo")
    tasks = sum(1 for L in lessons for b in L["blocks"] if b["type"] == "task")
    practices = sum(1 for L in lessons for b in L["blocks"] if b["type"] == "practice")
    quizzes = [L["n"] for L in lessons if any(b["type"] == "quiz" for b in L["blocks"])]
    questions = sum(len(b["questions"]) for L in lessons for b in L["blocks"] if b["type"] == "quiz")
    missing = [L["n"] for L in lessons if L["n"] not in quizzes]
    print(f"amaliyotlar: {practices}, testlar: {len(quizzes)} ({questions} savol)"
          + (f"; testsiz darslar: {missing}" if missing else ""))
    data = {"title": "CSS kursi", "lessons": lessons}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("// Avtomatik yaratilgan fayl (manba/build.py). Qo'lda o'zgartirmang.\n"
                   "window.COURSE = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    print(f"{len(lessons)} ta dars, {demos} ta jonli misol, {tasks} ta mashq -> {OUT}")


if __name__ == "__main__":
    try:
        main()
    except BuildError as err:
        print("XATO:", err)
        sys.exit(1)
