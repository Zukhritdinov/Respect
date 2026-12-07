import re

import pytest

from tests.conftest import make_admin, register

LID = "1.1"


def fa(progress):
    return next(c for c in progress["courses"] if c["slug"] == "fastapi")


async def test_health_and_catalog(client):
    assert (await client.get("/health")).json() == {"status": "ok"}
    cat = (await client.get("/api/courses")).json()
    assert any(c["slug"] == "fastapi" and c["status"] == "ready" for c in cat)
    assert any(c["status"] == "soon" for c in cat)


async def test_course_and_lesson(client):
    c = (await client.get("/api/courses/fastapi")).json()
    assert len(c["topics"]) == 109
    assert (await client.get("/api/courses/nope")).status_code == 404
    l = (await client.get(f"/api/courses/fastapi/lessons/{LID}")).json()
    assert l["html"] and l["prev"] is None and l["next"]
    assert (await client.get("/api/courses/fastapi/lessons/..%2Fx")).status_code == 404
    assert (await client.get("/api/courses/fastapi/lessons/999.9")).status_code == 404


async def test_auth_flow(client):
    d, h = await register(client)
    assert (await client.get("/api/auth/me", headers=h)).json()["username"] == "ali"
    assert (await client.post("/api/auth/register", json={"username": "ali", "email": "b@example.com", "password": "parol12345"})).status_code == 409
    assert (await client.post("/api/auth/register", json={"username": "x", "email": "bad", "password": "1"})).status_code == 422
    r = await client.post("/api/auth/login", json={"login": "ALI@example.com", "password": "parol12345"})
    assert r.status_code == 200
    assert (await client.post("/api/auth/login", json={"login": "ali", "password": "xato"})).status_code == 401
    rt = d["refresh_token"]
    r1 = await client.post("/api/auth/refresh", json={"refresh_token": rt})
    assert r1.status_code == 200
    assert (await client.post("/api/auth/refresh", json={"refresh_token": rt})).status_code == 401  # bir martalik
    await client.post("/api/auth/logout", json={"refresh_token": r1.json()["refresh_token"]})
    assert (await client.post("/api/auth/refresh", json={"refresh_token": r1.json()["refresh_token"]})).status_code == 401
    assert (await client.get("/api/auth/me")).status_code == 401
    assert (await client.get("/api/auth/me", headers={"Authorization": "Bearer junk"})).status_code == 401


async def test_password_reset(client):
    d, _ = await register(client)
    # mavjud bo'lmagan email — javob bir xil, xat yo'q
    r = await client.post("/api/auth/forgot", json={"email": "yoq@example.com"})
    assert r.status_code == 200 and not mailer_outbox()
    r2 = await client.post("/api/auth/forgot", json={"email": "ali@example.com"})
    assert r2.json() == r.json()
    assert len(mailer_outbox()) == 1
    token = re.search(r"token=([\w\-]+)", mailer_outbox()[0]["html"]).group(1)
    assert (await client.post("/api/auth/reset", json={"token": "xato", "new_password": "yangiparol1"})).status_code == 400
    assert (await client.post("/api/auth/reset", json={"token": token, "new_password": "yangiparol1"})).status_code == 200
    assert (await client.post("/api/auth/reset", json={"token": token, "new_password": "boshqaparol1"})).status_code == 400  # qayta ishlatib bo'lmaydi
    assert (await client.post("/api/auth/login", json={"login": "ali", "password": "parol12345"})).status_code == 401
    assert (await client.post("/api/auth/login", json={"login": "ali", "password": "yangiparol1"})).status_code == 200
    assert (await client.post("/api/auth/refresh", json={"refresh_token": d["refresh_token"]})).status_code == 401  # eski sessiya yopilgan


def mailer_outbox():
    from app import mailer
    return mailer.OUTBOX


async def _solve(client, quiz, slug_path, correct_for, headers=None, wrong=False):
    """Serverdan kelgan aralashtirilgan variantlardan to'g'risini matn bo'yicha topish."""
    return quiz


async def test_quiz_server_side_grading(client):
    d, h = await register(client)
    q = (await client.get(f"/api/courses/fastapi/lessons/{LID}/quiz")).json()
    assert q["questions"] and "c" not in q["questions"][0]
    n = len(q["questions"])
    # hamma javobni 0 deb yuboramiz: natija serverda hisoblanadi
    r = await client.post(f"/api/courses/fastapi/lessons/{LID}/quiz", headers=h,
                          json={"seed": q["seed"], "sig": q["sig"], "answers": [0] * n})
    assert r.status_code == 200
    res = r.json()
    assert res["total"] == n and res["saved"] is True
    # to'g'ri indekslarni qaytadan yuborish -> to'liq ball
    r = await client.post(f"/api/courses/fastapi/lessons/{LID}/quiz", headers=h,
                          json={"seed": q["seed"], "sig": q["sig"], "answers": [x["correct_index"] for x in res["results"]]})
    assert r.json()["score"] == n
    # soxta imzo
    bad = await client.post(f"/api/courses/fastapi/lessons/{LID}/quiz",
                            json={"seed": "aaaa", "sig": q["sig"], "answers": [0] * n})
    assert bad.status_code == 400
    # imzo boshqa dars uchun yaroqsiz
    other = await client.post("/api/courses/fastapi/lessons/1.2/quiz",
                              json={"seed": q["seed"], "sig": q["sig"], "answers": [0]})
    assert other.status_code == 400
    # anonim ham topshira oladi, lekin saqlanmaydi
    anon = await client.post(f"/api/courses/fastapi/lessons/{LID}/quiz",
                             json={"seed": q["seed"], "sig": q["sig"], "answers": [0] * n})
    assert anon.status_code == 200 and anon.json()["saved"] is False
    p = (await client.get("/api/me/progress", headers=h)).json()
    t1 = fa(p)["topics"][0]
    assert t1["answered"] == n and t1["correct"] == n and t1["status"] in ("mastered", "started")


async def test_topic_test_and_mastery(client):
    d, h = await register(client)
    t = (await client.get("/api/courses/fastapi/topics/1/test")).json()
    n = len(t["questions"])
    assert 1 <= n <= 20
    r = await client.post("/api/courses/fastapi/topics/1/test", headers=h,
                          json={"seed": t["seed"], "sig": t["sig"], "answers": [None] * n})
    assert r.json()["score"] == 0
    p = (await client.get("/api/me/progress", headers=h)).json()
    assert fa(p)["topics"][0]["answered"] == 0  # javobsizlar hisobga olinmaydi
    r = await client.post("/api/courses/fastapi/topics/1/test", headers=h,
                          json={"seed": t["seed"], "sig": t["sig"], "answers": [x["correct_index"] for x in r.json()["results"]]})
    assert r.json()["score"] == n
    p = (await client.get("/api/me/progress", headers=h)).json()
    top = fa(p)["topics"][0]
    assert top["accuracy"] == 1.0 and top["status"] == "mastered"
    assert len(p["recent_attempts"]) == 2


async def test_exercise_check(client):
    r = await client.post(f"/api/courses/fastapi/lessons/{LID}/exercise", json={"index": 40, "answer": "x"})
    assert r.status_code == 404
    r = await client.post(f"/api/courses/fastapi/lessons/{LID}/exercise", json={"index": 0, "answer": "zzz-noto'g'ri"})
    assert r.status_code == 200 and r.json() == {"correct": False}


async def test_progress_complete(client):
    d, h = await register(client)
    assert (await client.post("/api/me/complete", json={"course": "fastapi", "lesson_id": LID})).status_code == 401
    for _ in range(2):  # idempotent
        assert (await client.post("/api/me/complete", headers=h, json={"course": "fastapi", "lesson_id": LID})).status_code == 200
    assert (await client.post("/api/me/complete", headers=h, json={"course": "fastapi", "lesson_id": "9.9.9"})).status_code == 404
    p = fa((await client.get("/api/me/progress", headers=h)).json())
    assert p["completed_lessons"] == 1 and p["completed_ids"] == [LID]
    await client.delete(f"/api/me/complete/fastapi/{LID}", headers=h)
    assert fa((await client.get("/api/me/progress", headers=h)).json())["completed_lessons"] == 0


async def test_admin(client):
    d1, h1 = await register(client, "ali", "ali@example.com")
    d2, h2 = await register(client, "vali", "vali@example.com")
    assert (await client.get("/api/admin/stats", headers=h2)).status_code == 403
    assert (await client.get("/api/admin/stats")).status_code == 401
    await make_admin(client, d1["user"]["id"])
    s = (await client.get("/api/admin/stats", headers=h1)).json()
    assert s["users"] == 2
    users = (await client.get("/api/admin/users?q=val", headers=h1)).json()
    assert users["total"] == 1 and users["items"][0]["username"] == "vali"
    uid = d2["user"]["id"]
    assert (await client.get(f"/api/admin/users/{uid}", headers=h1)).json()["progress"]["courses"]
    r = await client.patch(f"/api/admin/users/{uid}", headers=h1, json={"is_active": False})
    assert r.json()["is_active"] is False
    assert (await client.get("/api/auth/me", headers=h2)).status_code == 401  # bloklangan
    assert (await client.post("/api/auth/login", json={"login": "vali", "password": "parol12345"})).status_code == 401
    own = await client.patch(f"/api/admin/users/{d1['user']['id']}", headers=h1, json={"role": "student"})
    assert own.status_code == 400


async def test_javascript_course(client):
    cat = (await client.get("/api/courses")).json()
    assert next(c for c in cat if c["slug"] == "javascript")["status"] == "ready"
    c = (await client.get("/api/courses/javascript")).json()
    assert len(c["topics"]) == 145 and c["topics"][0]["group"] == "Fundamental"
    assert [t["id"] for t in c["topics"]][104:106] == [105, 106]  # eski tartib saqlangan, yangilari oxirida
    yangi = (await client.get("/api/courses/javascript/lessons/106.1")).json()
    assert yangi["html"] and not yangi["interactive"] and yangi["quiz_count"] >= 5
    tid = c["topics"][0]["id"]
    l = (await client.get(f"/api/courses/javascript/lessons/{tid}.1")).json()
    assert l["interactive"] is True and l["quiz_count"] >= 5
    d, h = await register(client)
    t = (await client.get(f"/api/courses/javascript/topics/{tid}/test")).json()
    assert 1 <= len(t["questions"]) <= 20
    r = await client.post(f"/api/courses/javascript/topics/{tid}/test", headers=h,
                          json={"seed": t["seed"], "sig": t["sig"], "answers": [0] * len(t["questions"])})
    res = r.json()
    assert r.status_code == 200 and all(x["explanation"] for x in res["results"] if x["explanation"] is not None) 
    assert res["total"] == len(t["questions"])
    p = (await client.get("/api/me/progress", headers=h)).json()
    js = next(x for x in p["courses"] if x["slug"] == "javascript")
    assert js["total_lessons"] == 154 and js["topics"][0]["answered"] == len(t["questions"])


async def test_js_boshlangich_course(client):
    import json
    from pathlib import Path

    cat = (await client.get("/api/courses")).json()
    slugs = [c["slug"] for c in cat]
    assert slugs.index("js-boshlangich") < slugs.index("javascript")  # boshlang'ich chuqurdan oldin
    assert next(c for c in cat if c["slug"] == "javascript")["title"] == "JavaScript: chuqur"
    c = (await client.get("/api/courses/js-boshlangich")).json()
    assert c["status"] == "ready" and len(c["topics"]) == 33
    assert sum(len(t["lessons"]) for t in c["topics"]) == 506
    # savolli dars: test ishlaydi, to'g'ri javob brauzerga ketmaydi
    l = (await client.get("/api/courses/js-boshlangich/lessons/1.1")).json()
    assert 'class="js-live"' in l["html"] and l["quiz_count"] == 5
    q = (await client.get("/api/courses/js-boshlangich/lessons/1.1/quiz")).json()
    assert "correct" not in json.dumps(q) and len(q["questions"]) == 5
    # savoli hali yozilmagan dars ham ochiladi
    oxirgi = c["topics"][-1]["lessons"][-1]
    l2 = (await client.get(f"/api/courses/js-boshlangich/lessons/{oxirgi['id']}")).json()
    assert l2["html"] and l2["next"] is None
    # rasmlar to'g'ri manzilga ko'chirilgan
    root = Path(__file__).resolve().parents[2]
    html_all = "".join(p.read_text(encoding="utf8") for p in (root / "backend/content/js-boshlangich/lessons").glob("*.json"))
    assert 'src=\\"img/' not in html_all
    for m in set(re.findall(r"/media/js-boshlangich/([\w.-]+)", html_all)):
        assert (root / "frontend/public/media/js-boshlangich" / m).exists(), m


async def test_python_course(client):
    import json
    from pathlib import Path

    cat = (await client.get("/api/courses")).json()
    assert next(c for c in cat if c["slug"] == "python")["status"] == "ready"
    c = (await client.get("/api/courses/python")).json()
    assert c["topics"][0]["lessons"][0]["id"] == "1.1"
    l = (await client.get("/api/courses/python/lessons/1.1")).json()
    assert l["html"] and l["quiz_count"] >= 5 and l["prev"] is None and l["next"] == "1.2"
    # to'g'ri javoblar dars faylida va test so'rovida bo'lmasligi kerak
    root = Path(__file__).resolve().parent.parent / "content" / "python"
    for p in (root / "lessons").glob("*.json"):
        data = json.loads(p.read_text(encoding="utf8"))
        assert all(set(q) == {"q", "options"} for q in data["quiz"]), p.name
        assert all(set(e) == {"q"} for e in data["exercises"]), p.name
    q = (await client.get("/api/courses/python/lessons/1.1/quiz")).json()
    assert all(set(x) == {"key", "q", "options"} for x in q["questions"])
    d, h = await register(client)
    r = await client.post("/api/courses/python/lessons/1.1/quiz", headers=h,
                          json={"seed": q["seed"], "sig": q["sig"], "answers": [0] * len(q["questions"])})
    assert r.status_code == 200 and all(x["explanation"] for x in r.json()["results"])
    ok = await client.post("/api/courses/python/lessons/1.3/exercise", json={"index": 0, "answer": "abc"})
    assert ok.json()["correct"] is True
    t = (await client.get("/api/courses/python/topics/3/test")).json()
    assert 1 <= len(t["questions"]) <= 20



def _pg_ishlaydi() -> bool:
    import psycopg2
    from app import sqlrun

    try:
        psycopg2.connect(sqlrun.DSN).close()
        return True
    except psycopg2.OperationalError:
        return False


PG = pytest.mark.skipif(not _pg_ishlaydi(), reason="o'quv PostgreSQL klasteri ishlamayapti (pg_local.py start)")


@PG
async def test_postgresql_course(client):
    import json
    from pathlib import Path

    cat = (await client.get("/api/courses")).json()
    assert next(c for c in cat if c["slug"] == "postgresql")["status"] == "ready"
    l = (await client.get("/api/courses/postgresql/lessons/2.1")).json()
    assert "sql-live" in l["html"] and l["exercise_kinds"] == ["sql"] * len(l["exercises"])
    # namuna so'rovlar dars faylida ham, API javobida ham bo'lmasligi kerak
    root = Path(__file__).resolve().parent.parent / "content" / "postgresql"
    for p in (root / "lessons").glob("*.json"):
        data = json.loads(p.read_text(encoding="utf8"))
        assert all(set(e) <= {"q", "kind"} for e in data["exercises"]), p.name
    url = "/api/courses/postgresql/lessons/2.1/exercise"
    ok = (await client.post(url, json={"index": 0, "answer": "SELECT ism, familiya FROM oquvchilar WHERE shahar = 'Buxoro';"})).json()
    assert ok["correct"] is True and ok["result"]["rows"]
    bad = (await client.post(url, json={"index": 0, "answer": "SELECT ism FROM oquvchilar"})).json()
    assert bad["correct"] is False and "Ustunlar soni" in bad["hint"]
    err = (await client.post(url, json={"index": 0, "answer": "SELEC 1"})).json()
    assert err["correct"] is False and err["hint"].startswith("Xato")


@PG
async def test_postgresql_sandbox(client):
    run = lambda q: client.post("/api/sql/run", json={"sql": q})
    r = (await run("DELETE FROM baholar; SELECT count(*) FROM baholar")).json()["results"]
    assert r[0] == {"status": "DELETE 420"} and r[1]["rows"] == [["0"]]
    r = (await run("SELECT count(*) FROM baholar")).json()["results"]
    assert r[0]["rows"] == [["420"]]  # oldingi DELETE bekor qilindi (ROLLBACK)
    r = (await run("BEGIN; DELETE FROM fanlar WHERE id = 8; ROLLBACK; SELECT count(*) FROM fanlar")).json()["results"]
    assert [x.get("status") for x in r[:3]] == ["BEGIN", "DELETE 1", "ROLLBACK"] and r[3]["rows"] == [["8"]]
    assert "bajarib bo'lmaydi" in (await run("CREATE DATABASE x")).json()["results"][0]["error"]
    for q in ("SELECT pg_read_file('postgresql.conf')", "SELECT set_config('statement_timeout', '0', false)", "CREATE ROLE x"):
        assert "taqiqlangan" in (await run(q)).json()["results"][0]["error"], q
    assert "taqiqlangan" in (await run("COPY oquvchilar TO STDOUT")).json()["results"][0]["error"]
    r = (await run("SET statement_timeout = 0; SELECT pg_sleep(10)")).json()["results"]
    assert "to'xtatildi" in r[1]["error"]
    r = (await run("SELECT * FROM baholar")).json()["results"][0]
    assert len(r["rows"]) == 200 and r["truncated"] is True
    assert (await run("x" * 5000)).status_code == 422
    s = (await client.get("/api/sql/schema")).json()["tables"]
    assert [t["name"] for t in s] == ["fanlar", "oqituvchilar", "sinflar", "oquvchilar", "baholar"]


def test_db_url_hosting_formats():
    """Neon/Render manzili (sslmode, channel_binding) asyncpg va psycopg2 uchun to'g'ri moslanadi."""
    from app.config import db_url

    neon = "postgresql://u:p%40x@ep-1.neon.tech/neondb?sslmode=require&channel_binding=require"
    assert db_url(neon, "asyncpg") == "postgresql+asyncpg://u:p%40x@ep-1.neon.tech/neondb?ssl=require"
    assert db_url(neon, "psycopg2") == "postgresql+psycopg2://u:p%40x@ep-1.neon.tech/neondb?sslmode=require&channel_binding=require"
    assert db_url("postgres://u:p@h:5432/db", "asyncpg") == "postgresql+asyncpg://u:p@h:5432/db"
    assert db_url("postgresql+asyncpg://r:r@db:5432/r", "psycopg2") == "postgresql+psycopg2://r:r@db:5432/r"
    assert db_url("sqlite+aiosqlite:///./x.db", "asyncpg") == "sqlite+aiosqlite:///./x.db"
