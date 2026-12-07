"""PostgreSQL kursini yig'uvchi. Asosiy mexanizm — tools/python_course/build.py (testlar, uy vazifasi, javoblar).

Bu yerda qo'shiladi:
  ("sql", {...})   — SQL misoli: backend/app/sqlrun.py orqali haqiqiy PostgreSQL "maktab" bazasida bajariladi,
                     natija darsga jadval bo'lib tushadi; saytda "▶ Ishga tushirish" ham chiqadi.
     code    — so'rov;  lines — [(qator, izoh)];  title;  error — kutilgan xato matni (bo'lagi);
     rows    — oxirgi jadvaldagi qatorlar soni (matnda "N ta chiqadi" deyilsa — albatta yozing);
     live    — False bo'lsa saytda ishga tushirish tugmasi chiqmaydi;  hide — natija yopiq turadimi.
  ("schema", [jadvallar]) — baza tuzilishi jadvali (ro'yxat bo'sh bo'lsa — hammasi).
  Mashq: {"vazifa": "...", "sql": "namuna", "after": "SELECT ... (o'zgartirish mashqlarida)", "ordered": True}
     O'quvchi so'rovi serverda bajarilib, natijasi namuna natijasi bilan solishtiriladi.

Natijalar kesh: natijalar.json. Yangi misol natijasi yozib qo'yiladi va ekranga chiqadi (ko'rib chiqing);
keyingi safar natija o'zgarsa (baza yoki sqlrun o'zgarganda) — xato.

Avval o'quv klasteri ishlayotgan bo'lsin: python tools/postgresql_course/pg_local.py start
Ishga tushirish: backend/.venv/Scripts/python.exe -X utf8 tools/postgresql_course/build_sql.py
"""
from __future__ import annotations

import hashlib
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "tools" / "python_course"))
sys.path.insert(0, str(ROOT / "backend"))

import build as core  # noqa: E402
from app import sqlrun  # noqa: E402

core.configure("postgresql", HERE, "s[0-9][0-9].py", merge=False)
KESH_F = HERE / "natijalar.json"
KESH: dict[str, str] = json.loads(KESH_F.read_text(encoding="utf8")) if KESH_F.exists() else {}
ISHLATILGAN: set[str] = set()
YANGI: list[str] = []

KALIT = set("""SELECT FROM WHERE AND OR NOT AS ORDER BY ASC DESC LIMIT OFFSET GROUP HAVING DISTINCT ALL
INSERT INTO VALUES UPDATE SET DELETE CREATE TABLE DROP ALTER ADD COLUMN RENAME TO INDEX UNIQUE PRIMARY KEY
FOREIGN REFERENCES CHECK DEFAULT NULL IS IN BETWEEN LIKE GLOB ESCAPE JOIN INNER LEFT RIGHT FULL OUTER CROSS
ON USING UNION INTERSECT EXCEPT CASE WHEN THEN ELSE END EXISTS WITH RECURSIVE OVER PARTITION WINDOW ROWS
RANGE PRECEDING FOLLOWING CURRENT ROW UNBOUNDED BEGIN COMMIT ROLLBACK TRANSACTION VIEW IF TRUE FALSE
INTEGER TEXT REAL NUMERIC BLOB AUTOINCREMENT CONSTRAINT CAST COLLATE NOCASE EXPLAIN QUERY PLAN RETURNING
REPLACE CONFLICT DO NOTHING NULLS FIRST LAST FILTER ILIKE SIMILAR SERIAL VARCHAR CHAR SMALLINT BIGINT
BOOLEAN DATE TIME TIMESTAMP TIMESTAMPTZ INTERVAL JSONB JSON UUID GENERATED ALWAYS IDENTITY ARRAY ANY SOME LATERAL
FETCH NEXT ONLY TABLESAMPLE MATERIALIZED SAVEPOINT RELEASE TRUNCATE GRANT REVOKE FUNCTION RETURNS LANGUAGE""".split())
TOKEN = re.compile(r"(--[^\n]*)|('(?:[^']|'')*')|(\"(?:[^\"]|\"\")*\")|(\b\d+(?:\.\d+)?\b)|([A-Za-z_][A-Za-z0-9_]*)(\s*\()?|(.)", re.S)


def highlight_sql(code: str) -> str:
    out = []
    for m in TOKEN.finditer(code):
        izoh, satr, nom, son, soz, qavs, boshqa = m.groups()
        if izoh:
            out.append(f'<span class="c">{html.escape(izoh, quote=False)}</span>')
        elif satr:
            out.append(f'<span class="s">{html.escape(satr, quote=False)}</span>')
        elif nom or son:
            out.append(html.escape(nom or son, quote=False))
        elif soz:
            if soz.upper() in KALIT:
                out.append(f'<span class="k">{soz}</span>')
            elif qavs:
                out.append(f'<span class="t">{soz}</span>')
            else:
                out.append(soz)
            if qavs:
                out.append(html.escape(qavs, quote=False))
        else:
            out.append(html.escape(boshqa, quote=False))
    return "".join(out)


def cell(v) -> str:
    return '<i class="null">NULL</i>' if v is None else html.escape(str(v), quote=False)


def results_html(results: list[dict]) -> str:
    parts = []
    for r in results:
        if "error" in r:
            parts.append(f'<pre class="out err">XATO: {html.escape(r["error"], quote=False)}</pre>')
        elif "columns" in r:
            head = "".join(f"<th>{html.escape(c, quote=False)}</th>" for c in r["columns"])
            body = "".join("<tr>" + "".join(f"<td>{cell(v)}</td>" for v in row) + "</tr>" for row in r["rows"])
            n = len(r["rows"])
            parts.append(f'<div class="sqlres"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'
                         f'<p class="muted small">{n}{"+" if r["truncated"] else ""} qator</p></div>')
        else:
            parts.append(f'<p class="sql-status">{html.escape(r["status"])}</p>')
    return "".join(parts)


def schema_html(only: list[str]) -> str:
    tabs = [t for t in sqlrun.schema() if not only or t["name"] in only]
    out = ['<div class="sql-schema">']
    for t in tabs:
        cols = "".join(
            f'<li><code>{c["name"]}</code> <span class="muted">{c["type"]}{" · kalit" if c["pk"] else ""}</span></li>'
            for c in t["columns"])
        out.append(f'<div class="tbl"><b>🗂 {t["name"]}</b> <span class="muted small">({t["rows"]} qator)</span><ul>{cols}</ul></div>')
    out.append("</div>")
    return "".join(out)


def sql_block(where: str, block: dict) -> str:
    code = block["code"].strip("\n")
    res = sqlrun.run(code)
    text = sqlrun.as_text(res)
    # kalit — dars + kod: blok qo'shilsa yoki surilsa ham kesh adashmaydi
    where = where.split(" / ")[0] + " · " + hashlib.sha1(code.encode()).hexdigest()[:8]
    ISHLATILGAN.add(where)
    if where in KESH and KESH[where] != text:
        core.ERRORS.append(f"{where}: natija o'zgardi\n--- avval:\n{KESH[where]}\n--- endi:\n{text}")
    elif where not in KESH:
        YANGI.append(f"── {where}\n{code}\n{text}\n")
    KESH[where] = text
    err = next((r["error"] for r in res if "error" in r), None)
    want_err = block.get("error")
    if (want_err is None) != (err is None) or (want_err and want_err not in err):
        core.ERRORS.append(f"{where}: xato mos emas: kutilgan {want_err!r}, aslida {err!r}")
    if "rows" in block:
        t = sqlrun.last_table(res)
        n = len(t["rows"]) if t else None
        if n != block["rows"]:
            core.ERRORS.append(f"{where}: matnda {block['rows']} qator deyilgan, aslida {n}")
    parts = []
    if block.get("title"):
        parts.append(f'<p class="ex-title">🧪 {core.md(block["title"])}</p>')
    parts.append(f'<pre class="sql">{highlight_sql(code)}</pre>')
    lines = block.get("lines")
    if lines:
        src = code.split("\n")
        rows = []
        for num, izoh in lines:
            if not 1 <= num <= len(src):
                core.ERRORS.append(f"{where}: {num}-qator yo'q (kodda {len(src)} qator)")
                continue
            if len(izoh) < 25:
                core.ERRORS.append(f"{where}: {num}-qator izohi juda qisqa ({izoh!r})")
            rows.append(f"<tr><td>{num}</td><td><code>{highlight_sql(src[num - 1].strip())}</code></td><td>{core.md(izoh)}</td></tr>")
        parts.append('<table class="lines"><thead><tr><th>Qator</th><th>Kod</th><th>Nima qiladi</th></tr></thead><tbody>'
                     + "".join(rows) + "</tbody></table>")
    body = results_html(res)
    if block.get("hide", False):
        parts.append(f'<details class="out"><summary>▶ Natijani ko\'rish</summary>{body}</details>')
    else:
        parts.append(f'<p class="out-label">Natija:</p>{body}')
    if block.get("live", True):
        parts.append(f'<div class="sql-live" data-sql="{html.escape(code, quote=True)}"></div>')
    return "\n".join(parts)


_render = core.render_block


def render_block(where: str, b) -> str:
    if b[0] == "sql":
        return sql_block(where, b[1])
    if b[0] == "schema":
        return schema_html(b[1])
    return _render(where, b)


core.render_block = render_block
_build_lesson = core.build_lesson


def build_lesson(topic: dict, lesson: dict):
    sql_ex = [e for e in lesson["exercises"] if isinstance(e, dict)]
    lesson = {**lesson, "exercises": [e for e in lesson["exercises"] if not isinstance(e, dict)]}
    data, ans, ref = _build_lesson(topic, lesson)
    where = f"dars {lesson['id']}"
    for j, ex in enumerate(sql_ex, len(data["exercises"]) + 1):
        res = sqlrun.run(ex["sql"] + ("\n;" + ex["after"] if ex.get("after") else ""))
        t = sqlrun.last_table(res)
        if any("error" in r for r in res) or t is None:
            core.ERRORS.append(f"{where} mashq {j}: namuna so'rov ishlamadi: {res}")
            continue
        if not t["rows"] and not ex.get("empty_ok"):
            core.ERRORS.append(f"{where} mashq {j}: namuna natijasi bo'sh — mashqni tekshirib bo'lmaydi")
        if not sqlrun.check(ex["sql"], ex["sql"], ex.get("after"), ex.get("ordered", False))["correct"]:
            core.ERRORS.append(f"{where} mashq {j}: namuna o'zini o'zi o'tmadi")
        data["exercises"].append({"q": core.md(ex["vazifa"]), "kind": "sql"})
        ans["exercises"].append({k: ex[k] for k in ("sql", "after", "ordered") if k in ex})
    ref["exercises"] = len(data["exercises"])
    return data, ans, ref


core.build_lesson = build_lesson


def main() -> int:
    code = core.main()
    if code == 0:
        for k in [k for k in KESH if k not in ISHLATILGAN]:
            del KESH[k]  # o'chirilgan misollar
        KESH_F.write_text(json.dumps(KESH, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf8", newline="\n")
        if YANGI and "--jim" not in sys.argv:
            print(f"\n🆕 {len(YANGI)} ta yangi misol natijasi (ko'rib chiqing):\n")
            print("\n".join(YANGI))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
