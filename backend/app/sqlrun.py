"""PostgreSQL kursi: o'quvchi yozgan so'rovni xavfsiz bajarish.

So'rovlar alohida o'quv PostgreSQL bazasida ("maktab"), cheklangan `oquvchi` roli bilan bajariladi.
Har yuborish bitta tranzaksiyada ishlaydi va oxirida doim ROLLBACK qilinadi: o'quvchi DELETE yoki
DROP TABLE qilsa ham, baza o'zgarmaydi va boshqa o'quvchilarga ta'sir qilmaydi.
O'quvchining BEGIN/COMMIT/ROLLBACK buyruqlari SAVEPOINT ga aylantiriladi (tranzaksiya darslari uchun).

Himoya qatlamlari: rol huquqlari (superuser emas, faqat maktab bazasi, set_config yopiq),
statement_timeout/lock_timeout, umumiy soat (vaqt o'tsa so'rov bekor qilinadi), qator va matn chegaralari.
Xuddi shu modul kurs yig'uvchisida ham ishlatiladi — darsdagi va saytdagi natija bir xil mexanizmdan chiqadi.

Ulanish: PG_SANDBOX_DSN muhit o'zgaruvchisi (standart — mahalliy o'quv klasteri, 5433-port).
"""
from __future__ import annotations

import os
import re
import threading
from collections import Counter
from functools import lru_cache

import psycopg2
import psycopg2.extensions

MAX_SQL = 4000          # so'rov matni, belgi
MAX_STATEMENTS = 20     # bitta yuborishdagi buyruqlar
MAX_ROWS = 200          # har natijada ko'rsatiladigan qatorlar
MAX_SECONDS = 3.0       # butun yuborish uchun (har buyruq alohida — 2 s, rol sozlamasida)
DSN = os.environ.get("PG_SANDBOX_DSN", "host=127.0.0.1 port=5433 dbname=maktab user=oquvchi connect_timeout=3")
JADVALLAR = ("fanlar", "oqituvchilar", "sinflar", "oquvchilar", "baholar")


class SqlError(Exception):
    pass


# ---------------------------------------------------------------- matnni buyruqlarga bo'lish
def _quoted_end(sql: str, i: int) -> int:
    """sql[i] — ochuvchi ' yoki ". Yopuvchi belgidan keyingi o'rinni qaytaradi ('' — ichki tirnoq)."""
    ch, j, n = sql[i], i + 1, len(sql)
    while j < n:
        if sql[j] == ch:
            if j + 1 < n and sql[j + 1] == ch:
                j += 2
                continue
            return j + 1
        j += 1
    return n


def _dollar_end(sql: str, i: int) -> int | None:
    """sql[i] — $. Agar bu $teg$ bo'lsa, yopuvchi tegdan keyingi o'rinni qaytaradi."""
    m = re.match(r"\$[A-Za-z_]*\$", sql[i:])
    if not m:
        return None
    tag = m.group(0)
    j = sql.find(tag, i + len(tag))
    return len(sql) if j < 0 else j + len(tag)


def strip_comments(sql: str) -> str:
    """-- va /* */ izohlarni olib tashlaydi; satr, "nom" va $$...$$ ichiga tegmaydi."""
    out, i, n = [], 0, len(sql)
    while i < n:
        ch = sql[i]
        if ch in "'\"":
            j = _quoted_end(sql, i)
        elif ch == "$" and (j := _dollar_end(sql, i)) is not None:
            pass
        elif sql.startswith("--", i):
            j = sql.find("\n", i)
            i = n if j < 0 else j
            continue
        elif sql.startswith("/*", i):
            j = sql.find("*/", i + 2)
            i = n if j < 0 else j + 2
            out.append(" ")
            continue
        else:
            j = i + 1
        out.append(sql[i:j])
        i = j
    return "".join(out)


def split(sql: str) -> list[str]:
    """Matnni ; bo'yicha buyruqlarga ajratadi (satr va $$ ichidagi ; hisobga olinmaydi)."""
    sql = strip_comments(sql)
    parts, start, i, n = [], 0, 0, len(sql)
    while i < n:
        ch = sql[i]
        if ch in "'\"":
            i = _quoted_end(sql, i)
        elif ch == "$" and (j := _dollar_end(sql, i)) is not None:
            i = j
        elif ch == ";":
            parts.append(sql[start:i])
            i += 1
            start = i
        else:
            i += 1
    parts.append(sql[start:])
    return [p.strip() for p in parts if p.strip()]


# ---------------------------------------------------------------- xatolar
_XATOLAR = [
    (r'^relation "(.+)" does not exist$', "Bunday jadval yo'q: {0}"),
    (r'^column "(.+)" of relation "(.+)" does not exist$', "{1} jadvalida bunday ustun yo'q: {0}"),
    (r'^column "(.+)" does not exist$', "Bunday ustun yo'q: {0}"),
    (r'^syntax error at or near "(.+)"$', "Sintaksis xatosi: \"{0}\" yonida"),
    (r"^syntax error at end of input$", "So'rov oxiriga yetmagan — nimadir yetishmayapti"),
    (r'^column reference "(.+)" is ambiguous$', "Ustun nomi noaniq: {0} — qaysi jadvalniki ekanini yozing (jadval.ustun)"),
    (r"^aggregate functions are not allowed in (.+)$", "Agregat funksiyani {0} ichida ishlatib bo'lmaydi (HAVING kerakmi?)"),
    (r'^column "(.+)" must appear in the GROUP BY clause or be used in an aggregate function$',
     "\"{0}\" ustuni GROUP BY da bo'lishi yoki agregat funksiya ichida bo'lishi kerak"),
    (r'^duplicate key value violates unique constraint "(.+)"$', "Takrorlanmasligi kerak bo'lgan qiymat takrorlandi ({0})"),
    (r'^null value in column "(.+)" of relation "(.+)" violates not-null constraint$', "{1}.{0} ustuni bo'sh (NULL) bo'lishi mumkin emas"),
    (r'^new row for relation "(.+)" violates check constraint "(.+)"$', "{0} jadvalida CHECK sharti bajarilmadi ({1})"),
    (r'^insert or update on table "(.+)" violates foreign key constraint "(.+)"$', "{0}: bog'langan jadvalda bunday qiymat yo'q (FOREIGN KEY {1})"),
    (r'^update or delete on table "(.+)" violates foreign key constraint "(.+)" on table "(.+)"$',
     "{0} dagi qatorga {2} jadvali bog'langan — avval o'shalarni o'zgartiring (FOREIGN KEY {1})"),
    (r"^division by zero$", "Nolga bo'lish"),
    (r'^date/time field value out of range: "(.+)"$', "Bunday sana yo'q: {0}"),
    (r'^invalid input syntax for type date: "(.*)"$', "\"{0}\" — sana emas (to'g'ri shakl: YYYY-MM-DD)"),
    (r"^operator does not exist: (.+)$", "Bunday operator yo'q: {0} — turlar mos emas, ::tur bilan aylantiring"),
    (r'^invalid input syntax for type (\w+(?: \w+)?): "(.*)"$', "\"{1}\" qiymatini {0} turiga aylantirib bo'lmaydi"),
    (r"^function (.+) does not exist$", "Bunday funksiya yo'q (yoki argument turlari mos emas): {0}"),
    (r'^temporary file size exceeds "temp_file_limit".*$', "So'rov juda ko'p joy talab qildi va to'xtatildi (cheksiz takrorlanish emasmi?)"),
    (r"^permission denied.*$", "Bu amal o'quv bazasida taqiqlangan"),
    (r"^(.+) cannot run inside a transaction block$", "{0} buyrug'ini o'quv bazasida bajarib bo'lmaydi (tranzaksiya ichida ishlamaydi)"),
    (r"^canceling statement due to (statement|lock) timeout$", "So'rov juda uzoq ishladi va to'xtatildi"),
    (r"^canceling statement due to user request$", "So'rov juda uzoq ishladi va to'xtatildi"),
]
_MASLAHAT = {
    "No function matches the given name and argument types. You might need to add explicit type casts.":
        "Bunday nom va argument turlariga mos funksiya topilmadi; kerak bo'lsa ::tur bilan aylantiring.",
    "No operator matches the given name and argument types. You might need to add explicit type casts.":
        "Bu turlar uchun bunday operator yo'q; qiymatlardan birini ::tur bilan aylantiring.",
}


def uzbekcha(msg: str, hint: str | None = None) -> str:
    """Ko'p uchraydigan PostgreSQL xatolarini o'zbekchaga o'giradi; asl matn qavsda qoladi."""
    for pat, tr in _XATOLAR:
        m = re.match(pat, msg)
        if m:
            uz = tr.format(*m.groups()) + f"  (ERROR: {msg})"
            break
    else:
        uz = f"ERROR: {msg}"
    if hint:
        m = re.match(r'^Perhaps you meant to reference the column "(.+)"\.$', hint)
        uz += f"\nMaslahat: \"{m.group(1)}\" ni nazarda tutdingizmi?" if m else f"\nMaslahat: {_MASLAHAT.get(hint, hint)}"
    return uz


# ---------------------------------------------------------------- bajarish
TAQIQ = re.compile(r"^(COPY|VACUUM|CHECKPOINT|LOAD|ALTER\s+SYSTEM|PREPARE\s+TRANSACTION|COMMIT\s+PREPARED|"
                   r"ROLLBACK\s+PREPARED|LISTEN|NOTIFY|UNLISTEN)\b", re.I)


@lru_cache
def _oids() -> tuple[int, ...]:
    con = psycopg2.connect(DSN)
    try:
        with con.cursor() as cur:
            cur.execute("SELECT oid FROM pg_type")
            return tuple(r[0] for r in cur.fetchall())
    finally:
        con.close()


def _connect():
    con = psycopg2.connect(DSN, application_name="rs-sandbox")
    # Hamma qiymat PostgreSQL bergan matn ko'rinishida olinadi (psql dagidek): 4.00, t, 2025-10-08, 1 day…
    psycopg2.extensions.register_type(psycopg2.extensions.new_type(_oids(), "MATN", lambda v, c: v), con)
    return con


def _tx(st: str) -> tuple[str | None, str | None]:
    """O'quvchining tranzaksiya buyrug'i → savepoint. Qaytaradi: (bajariladigan SQL, ko'rsatiladigan holat)."""
    s = re.sub(r"\s+", " ", st.strip().upper())
    if re.match(r"^(BEGIN|START TRANSACTION)\b", s):
        return "SAVEPOINT oquvchi_tx", "BEGIN"
    if re.match(r"^(COMMIT|END)( WORK| TRANSACTION)?$", s):
        return "RELEASE SAVEPOINT oquvchi_tx", "COMMIT"
    if re.match(r"^(ROLLBACK|ABORT)( WORK| TRANSACTION)?$", s):
        return "ROLLBACK TO SAVEPOINT oquvchi_tx; RELEASE SAVEPOINT oquvchi_tx", "ROLLBACK"
    return None, None


def _execute(con, parts: list[str]) -> list[dict]:
    results = []
    cur = con.cursor()
    for st in parts:
        if TAQIQ.match(st):
            results.append({"error": f"Bu buyruq o'quv bazasida taqiqlangan: {st.split()[0].upper()}"})
            break
        sql, shown = _tx(st)
        try:
            cur.execute(sql or st)
            if shown:
                results.append({"status": shown})
            elif cur.description:
                rows = cur.fetchmany(MAX_ROWS + 1)
                results.append({
                    "columns": [d[0] for d in cur.description],
                    "rows": [list(r) for r in rows[:MAX_ROWS]],
                    "truncated": len(rows) > MAX_ROWS,
                })
            else:
                results.append({"status": cur.statusmessage})
        except psycopg2.Error as e:
            d = e.diag
            msg = d.message_primary or str(e).strip().splitlines()[0]
            results.append({"error": uzbekcha(msg, d.message_hint)})
            break
    return results


def run(sql: str) -> list[dict]:
    """Buyruqlarni ketma-ket bajaradi va oxirida hammasini bekor qiladi (ROLLBACK).
    Natija: [{"columns", "rows", "truncated"} | {"status": "INSERT 0 1"} | {"error": "..."}].
    """
    if len(sql) > MAX_SQL:
        return [{"error": f"So'rov juda uzun (ko'pi bilan {MAX_SQL} belgi)"}]
    parts = split(sql)
    if not parts:
        return [{"error": "Bo'sh so'rov"}]
    if len(parts) > MAX_STATEMENTS:
        return [{"error": f"Bir yuborishda ko'pi bilan {MAX_STATEMENTS} ta buyruq"}]
    try:
        con = _connect()
    except psycopg2.OperationalError:
        return [{"error": "O'quv bazasi hozir ishlamayapti — birozdan keyin urinib ko'ring"}]
    soat = threading.Timer(MAX_SECONDS, con.cancel)  # SET statement_timeout = 0 qilinsa ham, umumiy vaqt cheklangan
    soat.daemon = True
    soat.start()
    try:
        with con.cursor() as cur:  # IDENTITY hisoblagichlari: misollardagi yangi id lar har safar bir xil chiqsin
            cur.execute(";".join(f"SELECT setval(pg_get_serial_sequence('{t}', 'id'), (SELECT max(id) FROM {t}))"
                                 for t in JADVALLAR))
        return _execute(con, parts)
    finally:
        soat.cancel()
        try:
            con.rollback()
        finally:
            con.close()


def last_table(results: list[dict]) -> dict | None:
    for r in reversed(results):
        if "columns" in r:
            return r
    return None


def check(student: str, reference: str, after: str | None = None, ordered: bool = False) -> dict:
    """O'quvchi so'rovining natijasini namuna bilan solishtiradi (ustun nomlari emas, qiymatlar).

    after — o'zgartiruvchi mashqlarda (INSERT/UPDATE) natijani ko'rish uchun keyin bajariladigan SELECT.
    ordered — tartib ham muhimmi (ORDER BY mashqlari).
    """
    ref = run(reference + (";\n" + after if after else ""))
    want = last_table(ref)
    if want is None or any("error" in r for r in ref):
        raise SqlError(f"namuna so'rov ishlamadi: {ref}")
    got_all = run(student + (";\n" + after if after else ""))
    err = next((r["error"] for r in got_all if "error" in r), None)
    shown = last_table(run(student)) if after else last_table(got_all)
    base = {"result": shown}
    if err:
        return {**base, "correct": False, "hint": "Xato: " + err}
    got = last_table(got_all)
    if got is None:
        return {**base, "correct": False, "hint": "So'rov jadval qaytarmadi — SELECT kerak"}
    if len(got["columns"]) != len(want["columns"]):
        return {**base, "correct": False,
                "hint": f"Ustunlar soni mos emas: kerak {len(want['columns'])} ta, sizda {len(got['columns'])} ta"}
    a = [tuple(r) for r in got["rows"]]
    b = [tuple(r) for r in want["rows"]]
    if len(a) != len(b):
        return {**base, "correct": False, "hint": f"Qatorlar soni mos emas: kerak {len(b)} ta, sizda {len(a)} ta"}
    if ordered:
        if a == b:
            return {**base, "correct": True}
        if Counter(a) == Counter(b):
            return {**base, "correct": False, "hint": "Qatorlar to'g'ri, lekin tartibi boshqacha"}
    elif Counter(a) == Counter(b):
        return {**base, "correct": True}
    return {**base, "correct": False, "hint": "Qiymatlar mos emas"}


@lru_cache
def schema() -> list[dict]:
    """Jadvallar, ustunlar va turlari (o'quvchiga "Jadvallar" oynasi uchun)."""
    con = psycopg2.connect(DSN)
    try:
        with con.cursor() as cur:
            out = []
            for t in JADVALLAR:
                cur.execute("""
                    SELECT a.attname, format_type(a.atttypid, a.atttypmod), a.attnotnull,
                           coalesce(a.attnum = ANY (i.indkey), false)
                    FROM pg_attribute a
                    LEFT JOIN pg_index i ON i.indrelid = a.attrelid AND i.indisprimary
                    WHERE a.attrelid = %s::regclass AND a.attnum > 0 AND NOT a.attisdropped
                    ORDER BY a.attnum""", (t,))
                cols = [{"name": n, "type": typ, "notnull": nn, "pk": pk} for n, typ, nn, pk in cur.fetchall()]
                cur.execute(f'SELECT count(*) FROM "{t}"')
                out.append({"name": t, "rows": cur.fetchone()[0], "columns": cols})
            return out
    finally:
        con.close()


def as_text(results: list[dict]) -> str:
    """Natijani psql uslubidagi matnga aylantiradi (kurs yig'uvchisi solishtiradi)."""
    out = []
    for r in results:
        if "error" in r:
            out.append("XATO: " + r["error"])
        elif "columns" in r:
            cols = r["columns"]
            vals = [["NULL" if v is None else str(v) for v in row] for row in r["rows"]]
            w = [max([len(c)] + [len(row[i]) for row in vals]) for i, c in enumerate(cols)]
            out.append(" | ".join(c.ljust(w[i]) for i, c in enumerate(cols)).rstrip())
            out.append("-+-".join("-" * x for x in w))
            for row in vals:
                out.append(" | ".join(v.ljust(w[i]) for i, v in enumerate(row)).rstrip())
            out.append(f"({len(vals)} qator{'+' if r['truncated'] else ''})")
        else:
            out.append(r["status"])
        out.append("")
    return "\n".join(out).rstrip("\n")
