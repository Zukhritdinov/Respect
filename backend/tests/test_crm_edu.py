"""CRM 1-bosqich: kurslar, xonalar, guruhlar, o'quvchilar, guruhga yozilish."""
from tests.conftest import make_admin, register

from app.crm.edu import GroupIn, overlaps
from app.crm.models import Group


async def _setup(client):
    """Direktor, o'qituvchi (vali) va oddiy o'quvchi akkaunti (sardor)."""
    d, h = await register(client)
    await make_admin(client, d["user"]["id"])
    t, ht = await register(client, "vali", "vali@example.com")
    await client.put(f"/api/crm/users/{t['user']['id']}/roles", headers=h, json={"roles": ["teacher"]})
    s, hs = await register(client, "sardor", "sardor@example.com")
    return h, t["user"]["id"], ht, s["user"]["id"], hs


def _group(course_id, teacher_id, **kw):
    g = {"course_id": course_id, "teacher_id": teacher_id, "name": "PY-1", "days": [1, 3, 5],
         "start_time": "18:00", "duration_min": 90, "start_date": "2026-12-01", "capacity": 3, "status": "active"}
    g.update(kw)
    return g


def test_jadval_kesishuvi():
    base = Group(days=[1, 3, 5], start_time="18:00", duration_min=90, start_date="2026-12-01", end_date=None)  # type: ignore[arg-type]
    mk = lambda **kw: GroupIn(**{"course_id": 1, "teacher_id": 1, "name": "xx", "days": [1], "start_time": "18:00", "start_date": "2026-12-01", **kw})
    base.start_date = mk().start_date
    assert overlaps(mk(days=[3], start_time="19:00"), base)          # 18:00–19:30 bilan 19:00 kesishadi
    assert not overlaps(mk(days=[3], start_time="19:30"), base)      # tegib turadi, lekin kesishmaydi
    assert not overlaps(mk(days=[2, 4], start_time="18:00"), base)   # boshqa kunlar
    assert not overlaps(mk(days=[1], start_time="18:00", start_date="2025-01-01", end_date="2025-06-01"), base)  # boshqa davr


async def test_kurs_xona_guruh(client):
    h, tid, ht, _, _ = await _setup(client)
    c = await client.post("/api/crm/courses", headers=h, json={"name": "Python dasturlash", "monthly_price": 600000, "online_slugs": ["python"]})
    assert c.status_code == 201 and c.json()["monthly_price"] == 600000
    assert (await client.post("/api/crm/courses", headers=h, json={"name": "python DASTURLASH", "monthly_price": 1})).status_code == 409
    r = await client.post("/api/crm/rooms", headers=h, json={"name": "101", "capacity": 10})
    assert r.status_code == 201
    cid, rid = c.json()["id"], r.json()["id"]

    g = await client.post("/api/crm/groups", headers=h, json=_group(cid, tid, room_id=rid))
    assert g.status_code == 201, g.text
    gid = g.json()["id"]
    assert g.json()["teacher"]["username"] == "vali" and g.json()["room"]["name"] == "101"
    # o'qituvchi emas
    bad = await client.post("/api/crm/groups", headers=h, json=_group(cid, 1, name="XX"))
    assert bad.status_code == 422 and "o'qituvchi emas" in bad.json()["detail"]
    # xona va o'qituvchi band
    clash = await client.post("/api/crm/groups", headers=h, json=_group(cid, tid, name="PY-2", days=[5], start_time="19:00", room_id=rid))
    assert clash.status_code == 409 and "Xona" in clash.json()["detail"]
    clash2 = await client.post("/api/crm/groups", headers=h, json=_group(cid, tid, name="PY-2", days=[5], start_time="19:00"))
    assert clash2.status_code == 409 and "O'qituvchi" in clash2.json()["detail"]
    ok = await client.post("/api/crm/groups", headers=h, json=_group(cid, tid, name="PY-2", days=[2, 4], start_time="18:00", room_id=rid))
    assert ok.status_code == 201
    # sig'im xonadan katta bo'lmasin
    big = await client.post("/api/crm/groups", headers=h, json=_group(cid, tid, name="PY-3", days=[6], room_id=rid, capacity=11))
    assert big.status_code == 422
    assert (await client.post("/api/crm/groups", headers=h, json=_group(cid, tid, name="YY", days=[8]))).status_code == 422
    # o'qituvchi guruhlarni ko'radi, lekin yarata olmaydi
    assert len((await client.get("/api/crm/groups", headers=ht)).json()) == 2
    assert (await client.post("/api/crm/groups", headers=ht, json=_group(cid, tid, name="ZZ", days=[7]))).status_code == 403
    assert (await client.get(f"/api/crm/groups/{gid}", headers=ht)).status_code == 200
    courses = (await client.get("/api/crm/courses", headers=h)).json()
    assert courses[0]["groups"] == 2


async def test_oquvchilar_statistikasi(client):
    h, tid, ht, sardor_id, hs = await _setup(client)
    cid = (await client.post("/api/crm/courses", headers=h, json={"name": "Python", "monthly_price": 500000})).json()["id"]
    gid = (await client.post("/api/crm/groups", headers=h, json=_group(cid, tid, capacity=5))).json()["id"]
    s1 = await client.post("/api/crm/students", headers=h, json={"full_name": "Sardor Karimov", "user_id": sardor_id})
    await client.post("/api/crm/students", headers=h, json={"full_name": "Malika Aliyeva"})   # akkauntsiz, guruhsiz
    await client.post("/api/crm/students", headers=h, json={"full_name": "Jasur Nazarov"})     # akkauntsiz, guruhsiz
    await client.post(f"/api/crm/groups/{gid}/members", headers=h, json={"student_id": s1.json()["id"], "start_date": "2026-12-01"})

    st = (await client.get("/api/crm/students/stats", headers=h)).json()
    assert st["active"] == 3 and st["archived"] == 0
    assert st["with_account"] == 1           # faqat sardor
    assert st["no_group"] == 2               # Malika va Jasur guruhsiz
    assert st["new_this_month"] == 3         # hammasi hozir yaratildi
    # o'qituvchi statistikani ko'ra olmaydi
    assert (await client.get("/api/crm/students/stats", headers=ht)).status_code == 403


async def test_oquvchi_va_yozilish(client):
    h, tid, ht, sardor_id, hs = await _setup(client)
    cid = (await client.post("/api/crm/courses", headers=h, json={"name": "Python", "monthly_price": 500000})).json()["id"]
    gid = (await client.post("/api/crm/groups", headers=h, json=_group(cid, tid, capacity=2))).json()["id"]

    found = (await client.get("/api/crm/site-users?q=sard", headers=h)).json()
    assert [u["username"] for u in found] == ["sardor"]
    s1 = await client.post("/api/crm/students", headers=h, json={"full_name": "Sardor Karimov", "phone": "+998 90 123 45 67", "user_id": sardor_id})
    assert s1.status_code == 201 and s1.json()["account"]["username"] == "sardor"
    assert (await client.get("/api/crm/site-users?q=sard", headers=h)).json() == []  # endi bog'langan
    dup = await client.post("/api/crm/students", headers=h, json={"full_name": "Boshqa", "user_id": sardor_id})
    assert dup.status_code == 409
    assert (await client.post("/api/crm/students", headers=h, json={"full_name": "Telefon xato", "phone": "abc"})).status_code == 422
    s2 = await client.post("/api/crm/students", headers=h, json={"full_name": "Malika Aliyeva"})  # akkauntsiz
    s3 = await client.post("/api/crm/students", headers=h, json={"full_name": "Jasur Nazarov"})
    sid1, sid2, sid3 = s1.json()["id"], s2.json()["id"], s3.json()["id"]

    url = f"/api/crm/groups/{gid}/members"
    assert (await client.post(url, headers=h, json={"student_id": sid1, "start_date": "2026-12-01"})).status_code == 201
    assert (await client.post(url, headers=h, json={"student_id": sid1, "start_date": "2026-12-01"})).status_code == 409
    assert (await client.post(url, headers=h, json={"student_id": sid2, "start_date": "2026-12-01", "discount_percent": 10})).status_code == 201
    full = await client.post(url, headers=h, json={"student_id": sid3, "start_date": "2026-12-01"})
    assert full.status_code == 409 and "to'la" in full.json()["detail"]

    detail = (await client.get(f"/api/crm/groups/{gid}", headers=h)).json()
    assert detail["members"] == 2 and {e["student"]["full_name"] for e in detail["enrollments"]} == {"Sardor Karimov", "Malika Aliyeva"}
    # o'qituvchi guruh a'zolarini ko'radi, lekin telefonlarini emas; o'quvchilar ro'yxatiga kira olmaydi
    td = (await client.get(f"/api/crm/groups/{gid}", headers=ht)).json()
    assert all(e["student"]["phone"] is None for e in td["enrollments"])
    assert (await client.get("/api/crm/students", headers=ht)).status_code == 403

    # o'quvchi o'z guruhini kabinetida ko'radi
    mine = (await client.get("/api/crm/my-groups", headers=hs)).json()
    assert [g["name"] for g in mine] == ["PY-1"] and mine[0]["teacher"]["username"] == "vali"
    assert (await client.get("/api/crm/my-groups", headers=ht)).json() == []

    # guruhdan chiqish: o'chirilmaydi, tarix qoladi; joy bo'shaydi
    e_id = next(e["id"] for e in detail["enrollments"] if e["student"]["id"] == sid2)
    assert (await client.post(f"/api/crm/enrollments/{e_id}/leave", headers=h, json={"end_date": "2026-11-01"})).status_code == 422
    assert (await client.post(f"/api/crm/enrollments/{e_id}/leave", headers=h, json={"end_date": "2026-12-20", "reason": "Ko'chib ketdi"})).status_code == 200
    assert (await client.post(url, headers=h, json={"student_id": sid3, "start_date": "2026-12-21"})).status_code == 201
    st = (await client.get(f"/api/crm/students/{sid2}", headers=h)).json()
    assert st["enrollments"][0]["status"] == "left"
    # sig'imni a'zolardan kam qilib bo'lmaydi
    g = _group(cid, tid, capacity=1)
    assert (await client.patch(f"/api/crm/groups/{gid}", headers=h, json=g)).status_code == 422

    actions = [x["action"] for x in (await client.get("/api/crm/audit?limit=200", headers=h)).json()["items"]]
    for a in ("course.create", "group.create", "student.create", "enrollment.create", "enrollment.leave"):
        assert a in actions, a
    upd = await client.patch(f"/api/crm/students/{sid1}", headers=h, json={"full_name": "Sardor Karimov", "phone": "+998 91 000 00 00", "user_id": sardor_id})
    assert upd.status_code == 200
    log = (await client.get("/api/crm/audit?entity=student", headers=h)).json()["items"][0]
    assert log["action"] == "student.update" and log["data"] == {"phone": ["…", "…"]}  # raqam jurnalga yozilmaydi
