"""PostgreSQL kursining o'quv bazasini ("maktab") Neon'ga (yoki istalgan PostgreSQL serveriga) o'rnatish.

Neon'da o'quv bazasi uchun ALOHIDA loyiha oching (masalan "respect-maktab"): o'quvchi so'rovlari ilova
bazasi bilan bir serverda ishlamasin. Shu loyihaning ulanish manzilini (Connection string, pooler'siz)
skript so'raydi — ekranda ko'rinmaydi va hech qayerga yozilmaydi.

Skript nima qiladi (qayta ishga tushirsa ham bo'ladi — baza qaytadan yaratiladi):
  1. `oquvchi` rolini yaratadi (yangi tasodifiy parol bilan) va vaqt/xotira chegaralarini qo'yadi;
  2. `maktab` bazasini yaratadi (C lokali — mahalliy klaster bilan bir xil saralash), maktab.sql ni yuklaydi;
  3. huquqlarni beradi (pg_local.py dagi GRANTS bilan bir xil);
  4. `oquvchi` bilan ulanib tekshiradi va Render uchun PG_SANDBOX_DSN qiymatini chiqaradi.

Neon superuser bermaydi, shuning uchun ba'zi buyruqlar (temp_file_limit, set_config ni yopish) o'tmasligi mumkin —
skript ularni ogohlantirish bilan o'tkazib yuboradi. set_config ochiq qolsa ham, sqlrun.py dagi umumiy soat
(3 s) so'rovni baribir to'xtatadi.

    backend/.venv/Scripts/python.exe -X utf8 tools/postgresql_course/neon_setup.py
"""
from __future__ import annotations

import getpass
import os
import secrets
import sys
from pathlib import Path

import psycopg2
from psycopg2 import sql
from psycopg2.extensions import make_dsn, parse_dsn

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pg_local import GRANTS, SEED  # noqa: E402  (huquqlar ikki joyda bir xil bo'lsin)

BAZA = os.environ.get("MAKTAB_DB", "maktab")
ROL = "oquvchi"
ROL_SOZLAMALARI = [
    ("statement_timeout", "2s"),
    ("lock_timeout", "1s"),
    ("idle_in_transaction_session_timeout", "10s"),
    ("work_mem", "4MB"),
    ("temp_file_limit", "20MB"),  # superuser talab qiladi — Neon'da o'tmasligi mumkin
]
ogohlantirishlar: list[str] = []


def bajar(cur, buyruq, izoh: str, majburiy: bool = True) -> None:
    try:
        cur.execute("SAVEPOINT s")
        cur.execute(buyruq)
        cur.execute("RELEASE SAVEPOINT s")
    except psycopg2.Error as e:
        cur.execute("ROLLBACK TO SAVEPOINT s")
        if majburiy:
            raise SystemExit(f"❌ {izoh}: {e.pgerror or e}")
        ogohlantirishlar.append(f"{izoh}: {(e.pgerror or str(e)).strip().splitlines()[0]}")


def main() -> None:
    dsn = os.environ.get("NEON_ADMIN_DSN") or getpass.getpass(
        "Neon (respect-maktab) ulanish manzili — postgresql://... (ekranda ko'rinmaydi): ").strip()
    if not dsn:
        raise SystemExit("Manzil kiritilmadi.")
    admin = parse_dsn(dsn)
    admin_baza = admin.get("dbname", "postgres")
    parol = secrets.token_urlsafe(24)

    # 1. Rol va baza (CREATE DATABASE tranzaksiya ichida bo'lmaydi — autocommit)
    con = psycopg2.connect(dsn)
    con.autocommit = True
    cur = con.cursor()
    cur.execute("SELECT 1 FROM pg_roles WHERE rolname = %s", (ROL,))
    if cur.fetchone():
        cur.execute(sql.SQL("ALTER ROLE {} WITH LOGIN PASSWORD %s").format(sql.Identifier(ROL)), (parol,))
    else:
        cur.execute(sql.SQL("CREATE ROLE {} LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT "
                            "CONNECTION LIMIT 30 PASSWORD %s").format(sql.Identifier(ROL)), (parol,))
    cur.execute(sql.SQL("DROP DATABASE IF EXISTS {} WITH (FORCE)").format(sql.Identifier(BAZA)))
    cur.execute(sql.SQL("CREATE DATABASE {} TEMPLATE template0 ENCODING 'UTF8' LC_COLLATE 'C' LC_CTYPE 'C'")
                .format(sql.Identifier(BAZA)))
    con.autocommit = False
    for nom, qiymat in ROL_SOZLAMALARI:
        bajar(cur, sql.SQL("ALTER ROLE {} SET {} = {}").format(sql.Identifier(ROL), sql.Identifier(nom),
                                                              sql.Literal(qiymat)),
              f"ALTER ROLE {ROL} SET {nom}", majburiy=False)
    # o'quvchi boshqa bazalarga ulana olmasin
    for b in {admin_baza, "postgres", "template1"}:
        bajar(cur, sql.SQL("REVOKE CONNECT ON DATABASE {} FROM PUBLIC").format(sql.Identifier(b)),
              f"REVOKE CONNECT ON DATABASE {b}", majburiy=False)
    con.commit()
    con.close()

    # 2-3. Jadvallar, ma'lumotlar va huquqlar
    con = psycopg2.connect(make_dsn(dsn, dbname=BAZA))
    cur = con.cursor()
    bajar(cur, SEED.read_text(encoding="utf8"), "maktab.sql ni yuklash")
    for buyruq in (q.strip().replace("DATABASE maktab", f'DATABASE "{BAZA}"') for q in GRANTS.split(";")):
        if buyruq:
            bajar(cur, buyruq, buyruq.split(" ON ")[0] + " …", majburiy=not buyruq.startswith("REVOKE EXECUTE"))
    con.commit()
    con.close()

    # 4. Tekshiruv: oquvchi sifatida
    oquvchi = {k: v for k, v in admin.items() if k not in ("user", "password", "dbname")}
    oquvchi.update(user=ROL, password=parol, dbname=BAZA, connect_timeout="10")
    sandbox_dsn = make_dsn(**oquvchi)
    con = psycopg2.connect(sandbox_dsn)
    cur = con.cursor()
    cur.execute("SELECT count(*) FROM oquvchilar")
    soni = cur.fetchone()[0]
    cur.execute("SHOW statement_timeout")
    timeout = cur.fetchone()[0]
    cur.execute("SELECT has_function_privilege('pg_catalog.set_config(text, text, boolean)', 'EXECUTE')")
    if cur.fetchone()[0]:
        ogohlantirishlar.append("set_config() o'quvchiga ochiq qoldi (superuser yo'q) — vaqtni sqlrun.py dagi umumiy soat cheklaydi")
    con.close()
    try:
        psycopg2.connect(make_dsn(sandbox_dsn, dbname=admin_baza)).close()
        ogohlantirishlar.append(f"oquvchi '{admin_baza}' bazasiga ham ulana oldi (kutilmagan)")
    except psycopg2.Error:
        pass

    print(f"\n✅ '{BAZA}' bazasi tayyor: oquvchilar jadvalida {soni} qator, oquvchi uchun statement_timeout = {timeout}")
    for o in ogohlantirishlar:
        print("⚠️ ", o)
    print("\nRender → respect-api → Environment → PG_SANDBOX_DSN ga shu qatorni qo'ying (parol faqat shu yerda ko'rinadi):\n")
    print(sandbox_dsn)


if __name__ == "__main__":
    main()
