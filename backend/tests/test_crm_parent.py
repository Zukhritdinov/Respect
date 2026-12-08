"""CRM 6-bosqich (6A): ota-ona kabineti — biriktirish, egalik, huquqlar."""
from tests.conftest import make_admin, register

from app.crm.attendance import today


async def _teacher(client, h, username):
    u, hu = await register(client, username, f"{username}@example.com")
    await client.put(f"/api/crm/users/{u['user']['id']}/roles", headers=h, json={"roles": ["teacher"]})
    return u["user"]["id"], hu


async def _group(client, h, cid, teacher_id, name, first):
    return (await client.post("/api/crm/groups", headers=h, json={
        "course_id": cid, "teacher_id": teacher_id, "name": name, "days": [1, 2, 3, 4, 5, 6, 7],
        "start_time": "18:00", "start_date": first.isoformat(), "capacity": 10, "status": "active"})).json()["id"]


async def _enroll_present(client, h, ht, gid, full_name):
    sid = (await client.post("/api/crm/students", headers=h, json={"full_name": full_name})).json()["id"]
    first = today().replace(day=1)
    await client.post(f"/api/crm/groups/{gid}/members", headers=h, json={"student_id": sid, "start_date": first.isoformat()})
    await client.put(f"/api/crm/groups/{gid}/lesson/{today().isoformat()}", headers=ht,
                     json={"marks": [{"student_id": sid, "status": "present", "grade": 5}]})
    return sid


async def test_ota_ona_kabinet(client):
    d, h = await register(client)
    await make_admin(client, d["user"]["id"])
    tid, ht = await _teacher(client, h, "oqituvchi")
    cid = (await client.post("/api/crm/courses", headers=h, json={"name": "Python", "monthly_price": 600000})).json()["id"]
    first = today().replace(day=1)
    gid = await _group(client, h, cid, tid, "PY-1", first)
    sid = await _enroll_present(client, h, ht, gid, "Sardor Karimov")
    # o'quvchi to'ladi
    charged = (await client.get(f"/api/crm/students/{sid}/balance", headers=h)).json()["charged"]
    await client.post("/api/crm/payments", headers=h,
                      json={"student_id": sid, "amount": charged, "method": "cash", "paid_at": today().isoformat()})

    # ota-ona akkaunti
    pu, hp = await register(client, "ota", "ota@example.com")

    # biriktirishdan oldin farzandi yo'q
    assert (await client.get("/api/crm/my-children", headers=hp)).json() == []

    # o'qituvchi/ota-ona biriktira olmaydi (students.manage kerak)
    assert (await client.post(f"/api/crm/students/{sid}/parents", headers=ht, json={"login": "ota"})).status_code == 403
    assert (await client.post(f"/api/crm/students/{sid}/parents", headers=hp, json={"login": "ota"})).status_code == 403
    # yo'q akkaunt -> 404
    assert (await client.post(f"/api/crm/students/{sid}/parents", headers=h, json={"login": "yoq"})).status_code == 404

    # menejer/direktor biriktiradi (email bilan ham topiladi)
    r = await client.post(f"/api/crm/students/{sid}/parents", headers=h, json={"login": "OTA@example.com"})
    assert r.status_code == 201, r.text
    assert r.json()["id"] == pu["user"]["id"]
    # takror -> 409
    assert (await client.post(f"/api/crm/students/{sid}/parents", headers=h, json={"login": "ota"})).status_code == 409

    # biriktirilganda "parent" roli berildi
    parents = (await client.get("/api/crm/users?role=parent", headers=h)).json()["items"]
    assert any(u["id"] == pu["user"]["id"] and "parent" in u["roles"] for u in parents)

    # ota-ona kabineti: farzandning ma'lumoti ko'rinadi
    kids = (await client.get("/api/crm/my-children", headers=hp)).json()
    assert len(kids) == 1
    kid = kids[0]
    assert kid["student"]["id"] == sid and kid["student"]["full_name"] == "Sardor Karimov"
    assert kid["balance"]["charged"] == charged and kid["balance"]["balance"] >= 0
    assert kid["groups"][0]["id"] == gid
    assert kid["attendance"][0]["avg_grade"] == 5

    # menejer biriktirilgan ota-onalarni ko'radi
    listed = (await client.get(f"/api/crm/students/{sid}/parents", headers=h)).json()
    assert [u["id"] for u in listed] == [pu["user"]["id"]]

    # audit
    actions = [x["action"] for x in (await client.get("/api/crm/audit?limit=200", headers=h)).json()["items"]]
    assert "parent.link" in actions

    # uzish -> kabinet bo'shaydi
    assert (await client.delete(f"/api/crm/students/{sid}/parents/{pu['user']['id']}", headers=h)).status_code == 204
    assert (await client.get("/api/crm/my-children", headers=hp)).json() == []
    assert (await client.delete(f"/api/crm/students/{sid}/parents/{pu['user']['id']}", headers=h)).status_code == 404


async def test_ota_ona_faqat_oziniki(client):
    """Ota-ona faqat o'ziga biriktirilgan farzandni ko'radi."""
    d, h = await register(client)
    await make_admin(client, d["user"]["id"])
    tid, ht = await _teacher(client, h, "oqituvchi")
    cid = (await client.post("/api/crm/courses", headers=h, json={"name": "Math", "monthly_price": 500000})).json()["id"]
    first = today().replace(day=1)
    gid = await _group(client, h, cid, tid, "M-1", first)
    s1 = await _enroll_present(client, h, ht, gid, "Ali Valiyev")
    s2 = await _enroll_present(client, h, ht, gid, "Vali Aliyev")

    _, hp = await register(client, "ota", "ota@example.com")
    await client.post(f"/api/crm/students/{s1}/parents", headers=h, json={"login": "ota"})

    kids = (await client.get("/api/crm/my-children", headers=hp)).json()
    ids = {k["student"]["id"] for k in kids}
    assert ids == {s1} and s2 not in ids


async def test_ikki_farzand(client):
    """Bitta ota-onaga ikki farzand biriktiriladi."""
    d, h = await register(client)
    await make_admin(client, d["user"]["id"])
    tid, ht = await _teacher(client, h, "oqituvchi")
    cid = (await client.post("/api/crm/courses", headers=h, json={"name": "Eng", "monthly_price": 400000})).json()["id"]
    first = today().replace(day=1)
    gid = await _group(client, h, cid, tid, "E-1", first)
    s1 = await _enroll_present(client, h, ht, gid, "Birinchi Farzand")
    s2 = await _enroll_present(client, h, ht, gid, "Ikkinchi Farzand")

    _, hp = await register(client, "ota", "ota@example.com")
    await client.post(f"/api/crm/students/{s1}/parents", headers=h, json={"login": "ota"})
    await client.post(f"/api/crm/students/{s2}/parents", headers=h, json={"login": "ota"})

    kids = (await client.get("/api/crm/my-children", headers=hp)).json()
    assert {k["student"]["id"] for k in kids} == {s1, s2}
