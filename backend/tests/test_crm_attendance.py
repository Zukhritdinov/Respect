"""CRM 2-bosqich: darslar, davomat, baholar, bugungi darslar, onlayn natijalar."""
from datetime import date, timedelta

from tests.conftest import make_admin, register

from app.crm.attendance import scheduled_dates, today
from app.crm.models import Group


def test_jadvaldan_dars_kunlari():
    g = Group(days=[1, 3, 5], start_date=date(2026, 12, 2), end_date=date(2026, 12, 14))  # type: ignore[arg-type]
    # 2-dekabr chorshanba; 14-dekabr dushanba
    assert scheduled_dates(g, date(2026, 12, 1), date(2026, 12, 31)) == [
        date(2026, 12, 2), date(2026, 12, 4), date(2026, 12, 7), date(2026, 12, 9), date(2026, 12, 11), date(2026, 12, 14)]


async def _setup(client):
    d, h = await register(client)
    await make_admin(client, d["user"]["id"])
    t, ht = await register(client, "vali", "vali@example.com")
    m, hm = await register(client, "menejer", "m@example.com")
    t2, ht2 = await register(client, "boshqa", "b@example.com")
    s, hs = await register(client, "sardor", "s@example.com")
    for uid, roles in ((t["user"]["id"], ["teacher"]), (m["user"]["id"], ["manager"]), (t2["user"]["id"], ["teacher"])):
        await client.put(f"/api/crm/users/{uid}/roles", headers=h, json={"roles": roles})
    cid = (await client.post("/api/crm/courses", headers=h, json={"name": "Python", "monthly_price": 500000, "online_slugs": ["python"]})).json()["id"]
    start = today() - timedelta(days=40)
    g = await client.post("/api/crm/groups", headers=h, json={
        "course_id": cid, "teacher_id": t["user"]["id"], "name": "PY-1", "days": [1, 2, 3, 4, 5, 6, 7],
        "start_time": "18:00", "start_date": start.isoformat(), "capacity": 10, "status": "active"})
    gid = g.json()["id"]
    s1 = (await client.post("/api/crm/students", headers=h, json={"full_name": "Sardor Karimov", "user_id": s["user"]["id"]})).json()["id"]
    s2 = (await client.post("/api/crm/students", headers=h, json={"full_name": "Malika Aliyeva"})).json()["id"]
    await client.post(f"/api/crm/groups/{gid}/members", headers=h, json={"student_id": s1, "start_date": start.isoformat()})
    # Malika 5 kun oldin qo'shilgan — undan oldingi kunlarda u guruhda bo'lmagan
    await client.post(f"/api/crm/groups/{gid}/members", headers=h, json={"student_id": s2, "start_date": (today() - timedelta(days=5)).isoformat()})
    return dict(h=h, ht=ht, hm=hm, ht2=ht2, hs=hs, gid=gid, s1=s1, s2=s2)


async def test_davomat_belgilash(client):
    c = await _setup(client)
    h, ht, hm, gid, s1, s2 = c["h"], c["ht"], c["hm"], c["gid"], c["s1"], c["s2"]
    t = today()
    url = f"/api/crm/groups/{gid}/lesson/{t.isoformat()}"
    body = {"topic": "Ro'yxatlar", "marks": [
        {"student_id": s1, "status": "present", "grade": 5},
        {"student_id": s2, "status": "absent"}]}
    r = await client.put(url, headers=ht, json=body)
    assert r.status_code == 200, r.text
    les = r.json()
    assert les["session"]["topic"] == "Ro'yxatlar"
    assert {x["full_name"]: (x["status"], x["grade"]) for x in les["students"]} == {"Sardor Karimov": ("present", 5), "Malika Aliyeva": ("absent", None)}
    # qayta saqlash — yangilaydi, takror yozmaydi
    body["marks"][1] = {"student_id": s2, "status": "late", "grade": 4}
    assert (await client.put(url, headers=ht, json=body)).json()["students"][0]["status"] == "late"

    bad = {"marks": [{"student_id": s2, "status": "absent", "grade": 3}]}
    assert (await client.put(url, headers=ht, json=bad)).status_code == 422
    future = (t + timedelta(days=1)).isoformat()
    assert (await client.put(f"/api/crm/groups/{gid}/lesson/{future}", headers=ht, json={"marks": []})).status_code == 422
    # Malika 10 kun oldin guruhda bo'lmagan
    d10 = (t - timedelta(days=10)).isoformat()
    r = await client.put(f"/api/crm/groups/{gid}/lesson/{d10}", headers=ht, json={"marks": [{"student_id": s2, "status": "present"}]})
    assert r.status_code == 422
    assert (await client.put(f"/api/crm/groups/{gid}/lesson/{d10}", headers=ht, json={"marks": [{"student_id": s1, "status": "present"}]})).status_code == 200
    # 20 kunlik darsni o'qituvchi o'zgartira olmaydi, direktor oladi
    d20 = (t - timedelta(days=20)).isoformat()
    assert (await client.put(f"/api/crm/groups/{gid}/lesson/{d20}", headers=ht, json={"marks": [{"student_id": s1, "status": "absent"}]})).status_code == 403
    assert (await client.put(f"/api/crm/groups/{gid}/lesson/{d20}", headers=h, json={"marks": [{"student_id": s1, "status": "excused"}]})).status_code == 200
    # menejer ko'radi, belgilay olmaydi; boshqa o'qituvchi guruhni umuman ko'rmaydi
    assert (await client.get(url, headers=hm)).status_code == 200
    assert (await client.put(url, headers=hm, json=body)).status_code == 403
    assert (await client.get(url, headers=c["ht2"])).status_code == 404
    assert (await client.put(url, headers=c["ht2"], json=body)).status_code == 404

    # bekor qilingan dars: belgi bilan — xato; belgisiz — avvalgi belgilar o'chadi
    d3 = (t - timedelta(days=3)).isoformat()
    u3 = f"/api/crm/groups/{gid}/lesson/{d3}"
    await client.put(u3, headers=ht, json={"marks": [{"student_id": s1, "status": "present"}]})
    assert (await client.put(u3, headers=ht, json={"status": "cancelled", "marks": [{"student_id": s1, "status": "present"}]})).status_code == 422
    r = await client.put(u3, headers=ht, json={"status": "cancelled", "note": "Bayram"})
    assert r.json()["session"]["status"] == "cancelled" and all(x["status"] is None for x in r.json()["students"])

    j = (await client.get(f"/api/crm/groups/{gid}/journal?month={t.strftime('%Y-%m')}", headers=ht)).json()
    sardor = next(x for x in j["students"] if x["student_id"] == s1)
    assert sardor["cells"][t.isoformat()] == {"status": "present", "grade": 5, "comment": None}
    malika = next(x for x in j["students"] if x["student_id"] == s2)
    assert malika["counts"]["late"] == 1 and malika["percent"] == 100
    if (t - timedelta(days=10)).month == t.month:
        assert malika["cells"][d10] == {"status": "out"}
    day = {x["date"]: x["status"] for x in j["days"]}
    assert day[t.isoformat()] == "held" and (d3 not in day or day[d3] == "cancelled")

    actions = [x["action"] for x in (await client.get("/api/crm/audit?entity=group", headers=h)).json()["items"]]
    assert "attendance.save" in actions and "lesson.cancel" in actions


async def test_bugun_onlayn_va_kabinet(client):
    c = await _setup(client)
    ht, gid, s1 = c["ht"], c["gid"], c["s1"]
    td = (await client.get("/api/crm/today", headers=ht)).json()
    assert [x["group"]["name"] for x in td["lessons"]] == ["PY-1"] and td["lessons"][0]["marked"] is False
    assert (await client.get("/api/crm/today", headers=c["ht2"])).json()["lessons"] == []
    await client.put(f"/api/crm/groups/{gid}/lesson/{today().isoformat()}", headers=ht,
                     json={"marks": [{"student_id": s1, "status": "present", "grade": 4}]})
    assert (await client.get("/api/crm/today", headers=ht)).json()["lessons"][0]["marked"] is True

    # o'quvchi saytda Python darsini tugatadi — o'qituvchi buni ko'radi
    await client.post("/api/me/complete", headers=c["hs"], json={"course": "python", "lesson_id": "1.1"})
    on = (await client.get(f"/api/crm/groups/{gid}/online", headers=ht)).json()
    sardor = next(x for x in on["students"] if x["student_id"] == s1)
    assert sardor["courses"][0]["slug"] == "python" and sardor["courses"][0]["completed"] == 1 and sardor["last_activity"]
    malika = next(x for x in on["students"] if x["student_id"] == c["s2"])
    assert malika["has_account"] is False and malika["courses"] == []
    assert (await client.get(f"/api/crm/groups/{gid}/online", headers=c["ht2"])).status_code == 404

    mine = (await client.get("/api/crm/my-attendance", headers=c["hs"])).json()
    assert mine[0]["counts"]["present"] == 1 and mine[0]["avg_grade"] == 4.0 and mine[0]["percent"] == 100
