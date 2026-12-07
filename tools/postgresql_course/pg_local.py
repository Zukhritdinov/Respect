"""Kurs uchun alohida mahalliy PostgreSQL klasteri (o'rnatilgan PostgreSQL dasturlari bilan).

Kompyuterdagi asosiy PostgreSQL xizmatiga (5432) tegmaydi: ma'lumotlar D:/respect-school/.pgdata da,
port 5433, faqat 127.0.0.1 dan, parolsiz (trust) — faqat o'quv/ishlab chiqish uchun.

    python tools/postgresql_course/pg_local.py init    # bir marta: klaster yaratish
    python tools/postgresql_course/pg_local.py start   # ishga tushirish
    python tools/postgresql_course/pg_local.py seed    # maktab bazasini (qayta) yaratish
    python tools/postgresql_course/pg_local.py stop
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / ".pgdata"
PORT = os.environ.get("PG_LOCAL_PORT", "5433")
BIN = Path(os.environ.get("PG_BIN", r"C:\Program Files\PostgreSQL\18\bin"))
SEED = ROOT / "backend" / "content" / "postgresql" / "maktab.sql"
ADMIN = "rs_admin"


def run(*args: str, check: bool = True, **kw) -> subprocess.CompletedProcess:
    return subprocess.run([str(BIN / args[0]), *args[1:]], check=check, text=True, errors="replace", **kw)


def psql(sql: str, db: str = "postgres") -> None:
    run("psql.exe", "-v", "ON_ERROR_STOP=1", "-q", "-h", "127.0.0.1", "-p", PORT, "-U", ADMIN, "-d", db, input=sql,
        encoding="utf8")


def init() -> None:
    if DATA.exists():
        print("Klaster allaqachon bor:", DATA)
        return
    # C lokal: natijalar tartibi har kompyuterda bir xil; xabarlar inglizcha (o'zbekchaga biz o'giramiz)
    run("initdb.exe", "-D", str(DATA), "-U", ADMIN, "-E", "UTF8", "--locale=C", "--lc-messages=C",
        "--auth-local=trust", "--auth-host=trust")
    conf = DATA / "postgresql.conf"
    conf.write_text(conf.read_text(encoding="utf8") + f"\nport = {PORT}\nlisten_addresses = '127.0.0.1'\n"
                    "max_connections = 40\nlog_min_messages = warning\n", encoding="utf8")
    print("✅ Klaster yaratildi:", DATA)


def start() -> None:
    r = run("pg_isready.exe", "-h", "127.0.0.1", "-p", PORT, check=False, capture_output=True)
    if r.returncode == 0:
        print("Allaqachon ishlayapti")
        return
    # Chiqish oqimlari ulanmaydi: aks holda server ularni meros qilib oladi va bu buyruq hech qachon tugamaydi
    run("pg_ctl.exe", "-D", str(DATA), "-l", str(DATA / "server.log"), "-w", "start",
        stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("✅ Ishga tushdi: 127.0.0.1:" + PORT)


def stop() -> None:
    run("pg_ctl.exe", "-D", str(DATA), "-m", "fast", "stop")


# O'quvchi so'rovlari faqat `oquvchi` roli bilan bajariladi: superuser emas, boshqa bazaga ulana olmaydi,
# set_config() orqali vaqt chegarasini o'chira olmaydi. Har so'rov tranzaksiyada bajarilib, oxirida ROLLBACK qilinadi.
ROLES = """
DO $$ BEGIN
  IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'oquvchi') THEN
    CREATE ROLE oquvchi LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT CONNECTION LIMIT 30;
  END IF;
END $$;
ALTER ROLE oquvchi SET statement_timeout = '2s';
ALTER ROLE oquvchi SET lock_timeout = '1s';
ALTER ROLE oquvchi SET idle_in_transaction_session_timeout = '10s';
ALTER ROLE oquvchi SET temp_file_limit = '20MB';
ALTER ROLE oquvchi SET work_mem = '4MB';
REVOKE CONNECT ON DATABASE postgres FROM PUBLIC;
REVOKE CONNECT ON DATABASE template1 FROM PUBLIC;
"""

GRANTS = """
REVOKE ALL ON DATABASE maktab FROM PUBLIC;
GRANT CONNECT, TEMPORARY ON DATABASE maktab TO oquvchi;
REVOKE CREATE ON SCHEMA public FROM PUBLIC;
GRANT USAGE, CREATE ON SCHEMA public TO oquvchi;
GRANT SELECT, INSERT, UPDATE, DELETE, TRUNCATE, REFERENCES ON ALL TABLES IN SCHEMA public TO oquvchi;
GRANT USAGE, SELECT, UPDATE ON ALL SEQUENCES IN SCHEMA public TO oquvchi;
REVOKE EXECUTE ON FUNCTION pg_catalog.set_config(text, text, boolean) FROM PUBLIC;
"""


def seed() -> None:
    psql(ROLES)
    psql("DROP DATABASE IF EXISTS maktab WITH (FORCE);")
    psql("CREATE DATABASE maktab;")
    psql(SEED.read_text(encoding="utf8"), db="maktab")
    psql(GRANTS, db="maktab")
    print("✅ maktab bazasi yaratildi")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "start"
    {"init": init, "start": start, "stop": stop, "seed": seed}[cmd]()
