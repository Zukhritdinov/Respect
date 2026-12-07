"""CRM 3-bosqich: davomatga qarab hisoblash, to'lovlar, bekor qilish, qarzdorlar, kassa."""
from datetime import timedelta

from tests.conftest import make_admin, register

from app.crm.attendance import today
from app.crm.finance import share


def test_ulush_yaxlitlash():
    assert share(600000, 6, 12) == 300000
    assert share(600000, 12, 12) == 600000
    assert share(600000, 13, 12) == 600000      # qo'shimcha dars 100% dan oshirmaydi
    assert share(500000, 1, 3) == 166667        # 166666.67 → 166667
    assert share(500000, 0, 12) == 0 and share(500000, 3, 0) == 0


async def _setup(client):
    d, h = await register(client)
    await make_admin(client, d["user"]["id"])
    t, ht = await register(client, "vali", "vali@example.com")
    m, hm = await register(client, "menejer", "m@example.com")
    s, hs = await register(client, "sardor", "s@example.com")
    await client.put(f"/api/crm/users/{t['user']['id']}/roles", headers=h, json={"roles": ["teacher"]})
    await client.put(f"/api/crm/users/{m['user']['id']}/roles", headers=h, json={"roles": ["manager"]})
    cid = (await client.post("/api/crm/courses", headers=h, json={"name": "Python", "monthly_price": 600000})).json()["id"]
    # guruh har kuni; joriy oy boshidan — oyning hamma kuni dars kuni
    first = today().replace(day=1)
    gid = (await client.post("/api/crm/groups", headers=h, json={
        "course_id": cid, "teacher_id": t["user"]["id"], "name": "PY-1", "days": [1, 2, 3, 4, 5, 6, 7],
        "start_time": "18:00", "start_date": first.isoformat(), "capacity": 10, "status": "active"})).json()["id"]
    sid = (await client.post("/api/crm/students", headers=h, json={"full_name": "Sardor Karimov", "user_id": s["user"]["id"]})).json()["id"]
    r = await client.post(f"/api/crm/groups/{gid}/members", headers=h, json={"student_id": sid, "start_date": first.isoformat(), "discount_amount": 100000})
    assert r.status_code == 201
    return dict(h=h, ht=ht, hm=hm, hs=hs, gid=gid, sid=sid, first=first, cid=cid)


async def test_davomatga_qarab_hisob(client):
    c = await _setup(client)
    h, ht, gid, sid = c["h"], c["ht"], c["gid"], c["sid"]
    t = today()
    b = (await client.get(f"/api/crm/students/{sid}/balance", headers=h)).json()
    assert b["charged"] == 0 and b["balance"] == 0  # hali dars belgilanmagan — hisob yo'q
    line = b["lines"][0]
    assert line["price"] == 600000 and line["base"] == 500000 and line["discount"] == 100000
    planned = line["planned"]
    # bugun keldi, kecha (shu oyda bo'lsa) kechikdi, undan oldin sababli
    marks = [(t, "present"), (t - timedelta(days=1), "late"), (t - timedelta(days=2), "excused")]
    marks = [(d, st) for d, st in marks if d >= c["first"]]
    for d, st in marks:
        r = await client.put(f"/api/crm/groups/{gid}/lesson/{d.isoformat()}", headers=ht, json={"marks": [{"student_id": sid, "status": st}]})
        assert r.status_code == 200, r.text
    came = sum(1 for _, st in marks if st in ("present", "late"))
    b = (await client.get(f"/api/crm/students/{sid}/balance", headers=h)).json()
    assert b["lines"][0]["attended"] == came and b["lines"][0]["planned"] == planned
    assert b["charged"] == share(500000, came, planned) and b["balance"] == -b["charged"]
    # bekor qilingan dars oyning darslaridan chiqadi
    if t.day >= 4:
        d4 = (t - timedelta(days=3)).isoformat()
        await client.put(f"/api/crm/groups/{gid}/lesson/{d4}", headers=ht, json={"status": "cancelled"})
        b = (await client.get(f"/api/crm/students/{sid}/balance", headers=h)).json()
        assert b["lines"][0]["planned"] == planned - 1

    debt = -b["balance"]
    # qarzdorlar ro'yxatida bor; o'qituvchi ko'rmaydi
    dl = (await client.get("/api/crm/debtors", headers=c["hm"])).json()
    assert dl["items"][0]["student"]["id"] == sid and dl["items"][0]["debt"] == debt
    assert (await client.get("/api/crm/debtors", headers=ht)).status_code == 403

    # to'lov: menejer qabul qiladi, o'qituvchi yo'q; kelajak sanasi — xato
    pay = {"student_id": sid, "amount": debt + 50000, "method": "cash", "paid_at": t.isoformat(), "note": "keyingi oy uchun ham"}
    assert (await client.post("/api/crm/payments", headers=ht, json=pay)).status_code == 403
    assert (await client.post("/api/crm/payments", headers=c["hm"], json={**pay, "paid_at": (t + timedelta(days=1)).isoformat()})).status_code == 422
    assert (await client.post("/api/crm/payments", headers=c["hm"], json={**pay, "amount": 0})).status_code == 422
    assert (await client.post("/api/crm/payments", headers=c["hm"], json={**pay, "method": "bitcoin"})).status_code == 422
    r = await client.post("/api/crm/payments", headers=c["hm"], json=pay)
    assert r.status_code == 201 and r.json()["balance"] == 50000 and r.json()["received_by"] == "menejer"
    pid = r.json()["id"]
    assert (await client.get("/api/crm/debtors", headers=h)).json()["items"] == []
    await client.post("/api/crm/payments", headers=h, json={**pay, "amount": 20000, "method": "click"})

    # kassa hisoboti
    kassa = (await client.get(f"/api/crm/payments?from={t.isoformat()}&to={t.isoformat()}", headers=c["hm"])).json()
    assert kassa["total"] == debt + 70000 and kassa["by_method"]["cash"] == debt + 50000 and kassa["by_method"]["click"] == 20000

    # bekor qilish: faqat direktor, sababi bilan; to'lov o'chmaydi, jamidan chiqadi
    assert (await client.post(f"/api/crm/payments/{pid}/void", headers=c["hm"], json={"reason": "xato summa"})).status_code == 403
    assert (await client.post(f"/api/crm/payments/{pid}/void", headers=h, json={"reason": "x"})).status_code == 422
    r = await client.post(f"/api/crm/payments/{pid}/void", headers=h, json={"reason": "Summa xato kiritildi"})
    assert r.status_code == 200 and r.json()["voided"] is True
    assert (await client.post(f"/api/crm/payments/{pid}/void", headers=h, json={"reason": "yana bir bor"})).status_code == 409
    kassa = (await client.get("/api/crm/payments", headers=h)).json()
    assert kassa["total"] == 20000 and len(kassa["items"]) == 2
    b = (await client.get(f"/api/crm/students/{sid}/balance", headers=h)).json()
    assert b["balance"] == 20000 - debt and b["paid"] == 20000

    # chegirmani o'zgartirish — hisob qayta hisoblanadi, jurnalga yoziladi
    eid = b["lines"][0]["enrollment_id"]
    assert (await client.post(f"/api/crm/enrollments/{eid}/discount", headers=h, json={"discount_amount": 0, "reason": "imtiyoz tugadi"})).status_code == 200
    b2 = (await client.get(f"/api/crm/students/{sid}/balance", headers=h)).json()
    assert b2["lines"][0]["base"] == 600000 and b2["charged"] == share(600000, came, b2["lines"][0]["planned"])

    actions = [x["action"] for x in (await client.get("/api/crm/audit?limit=200", headers=h)).json()["items"]]
    for a in ("payment.create", "payment.void", "discount.update"):
        assert a in actions

    # o'quvchi o'z hisobini kabinetida ko'radi; boshqalarning CRM balansini ko'rmaydi
    mine = (await client.get("/api/crm/my-balance", headers=c["hs"])).json()
    assert mine["balance"] == b2["balance"] and len(mine["payments"]) == 2
    assert (await client.get(f"/api/crm/students/{sid}/balance", headers=c["hs"])).status_code == 403
    summ = (await client.get("/api/crm/finance/summary", headers=h)).json()
    assert summ["today"] == 20000 and summ["debtors"] == (1 if b2["balance"] < 0 else 0)


async def test_narx_ozgarsa_eski_hisob_saqlanadi(client):
    c = await _setup(client)
    h, ht, gid, sid = c["h"], c["ht"], c["gid"], c["sid"]
    await client.put(f"/api/crm/groups/{gid}/lesson/{today().isoformat()}", headers=ht, json={"marks": [{"student_id": sid, "status": "present"}]})
    before = (await client.get(f"/api/crm/students/{sid}/balance", headers=h)).json()["charged"]
    await client.patch(f"/api/crm/courses/{c['cid']}", headers=h, json={"name": "Python", "monthly_price": 900000})
    after = (await client.get(f"/api/crm/students/{sid}/balance", headers=h)).json()
    assert after["charged"] == before and after["lines"][0]["price"] == 600000
    s2 = (await client.post("/api/crm/students", headers=h, json={"full_name": "Malika Aliyeva"})).json()["id"]
    big = await client.post(f"/api/crm/groups/{gid}/members", headers=h, json={"student_id": s2, "start_date": today().isoformat(), "discount_amount": 10_000_000})
    assert big.status_code == 422
