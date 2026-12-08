"""CRM 5-bosqich: o'qituvchi maoshi — tushumdan foiz, FIFO taqsimlash, huquqlar."""
from tests.conftest import make_admin, register

from app.crm.attendance import today
from app.crm.finance import share
from app.crm.salary import _salary


def test_maosh_yaxlitlash():
    assert _salary(500000, 40) == 200000
    assert _salary(333333, 30) == 100000       # 99999.9 → 100000
    assert _salary(100000, 0) == 0


async def _teacher(client, h, username):
    u, hu = await register(client, username, f"{username}@example.com")
    await client.put(f"/api/crm/users/{u['user']['id']}/roles", headers=h, json={"roles": ["teacher"]})
    return u["user"]["id"], hu


async def _group(client, h, cid, teacher_id, name, first):
    return (await client.post("/api/crm/groups", headers=h, json={
        "course_id": cid, "teacher_id": teacher_id, "name": name, "days": [1, 2, 3, 4, 5, 6, 7],
        "start_time": "18:00", "start_date": first.isoformat(), "capacity": 10, "status": "active"})).json()["id"]


async def _enroll_present_pay(client, h, ht, gid, full_name, amount):
    sid = (await client.post("/api/crm/students", headers=h, json={"full_name": full_name})).json()["id"]
    first = today().replace(day=1)
    await client.post(f"/api/crm/groups/{gid}/members", headers=h, json={"student_id": sid, "start_date": first.isoformat()})
    await client.put(f"/api/crm/groups/{gid}/lesson/{today().isoformat()}", headers=ht,
                     json={"marks": [{"student_id": sid, "status": "present"}]})
    if amount:
        await client.post("/api/crm/payments", headers=h,
                          json={"student_id": sid, "amount": amount, "method": "cash", "paid_at": today().isoformat()})
    return sid


async def test_maosh_tushumdan_foiz(client):
    d, h = await register(client)
    await make_admin(client, d["user"]["id"])
    tid, ht = await _teacher(client, h, "oqituvchi")
    cid = (await client.post("/api/crm/courses", headers=h, json={"name": "Python", "monthly_price": 600000})).json()["id"]
    first = today().replace(day=1)
    gid = await _group(client, h, cid, tid, "PY-1", first)

    # o'quvchi keldi va to'liq to'ladi -> tushum = hisoblangan summa
    sid = await _enroll_present_pay(client, h, ht, gid, "Sardor Karimov", 0)
    bal = (await client.get(f"/api/crm/students/{sid}/balance", headers=h)).json()
    charged = bal["charged"]
    assert charged == share(600000, 1, bal["lines"][0]["planned"])
    await client.post("/api/crm/payments", headers=h,
                      json={"student_id": sid, "amount": charged, "method": "cash", "paid_at": today().isoformat()})

    month = today().strftime("%Y-%m")
    # foiz belgilanmagan -> 0
    row = next(x for x in (await client.get(f"/api/crm/salary?month={month}", headers=h)).json()["items"] if x["teacher"]["id"] == tid)
    assert row["revenue"] == charged and row["percent"] == 0 and row["salary"] == 0

    # foizni direktor belgilaydi; o'qituvchi o'zi belgilay olmaydi
    assert (await client.put(f"/api/crm/teachers/{tid}/salary-rate", headers=ht, json={"percent": 40})).status_code == 403
    assert (await client.put(f"/api/crm/teachers/{tid}/salary-rate", headers=h, json={"percent": 40})).status_code == 200

    data = (await client.get(f"/api/crm/salary?month={month}", headers=h)).json()
    row = next(x for x in data["items"] if x["teacher"]["id"] == tid)
    assert row["percent"] == 40 and row["revenue"] == charged and row["salary"] == (charged * 40 + 50) // 100
    assert data["total_revenue"] == charged

    # o'qituvchi o'z maoshini ko'radi; hammaniki emas
    mine = (await client.get(f"/api/crm/salary/my?month={month}", headers=ht)).json()
    assert mine["salary"] == row["salary"] and mine["groups"][0]["group"]["id"] == gid
    assert (await client.get(f"/api/crm/salary?month={month}", headers=ht)).status_code == 403

    # to'langan deb belgilash: direktor; takrori -> 409; o'qituvchi -> 403
    payout = {"teacher_id": tid, "month": month, "amount": row["salary"], "paid_at": today().isoformat()}
    assert (await client.post("/api/crm/salary/payout", headers=ht, json=payout)).status_code == 403
    assert (await client.post("/api/crm/salary/payout", headers=h, json=payout)).status_code == 201
    assert (await client.post("/api/crm/salary/payout", headers=h, json=payout)).status_code == 409
    data = (await client.get(f"/api/crm/salary?month={month}", headers=h)).json()
    assert next(x for x in data["items"] if x["teacher"]["id"] == tid)["payout"]["amount"] == row["salary"]
    assert data["total_paid"] == row["salary"]

    # audit
    actions = [x["action"] for x in (await client.get("/api/crm/audit?limit=200", headers=h)).json()["items"]]
    assert "salary.rate" in actions and "salary.payout" in actions


async def test_tushum_fifo_eski_qarzdan(client):
    """Bitta o'quvchi ikki o'qituvchida; qisman to'lov eng eski (kichik id) guruhga avval tushadi."""
    d, h = await register(client)
    await make_admin(client, d["user"]["id"])
    t1, h1 = await _teacher(client, h, "akmal")
    t2, h2 = await _teacher(client, h, "vali")
    cid = (await client.post("/api/crm/courses", headers=h, json={"name": "Math", "monthly_price": 500000})).json()["id"]
    first = today().replace(day=1)
    g1 = await _group(client, h, cid, t1, "M-1", first)
    g2 = await _group(client, h, cid, t2, "M-2", first)

    sid = (await client.post("/api/crm/students", headers=h, json={"full_name": "Umid Toshmatov"})).json()["id"]
    for g, hx in ((g1, h1), (g2, h2)):
        await client.post(f"/api/crm/groups/{g}/members", headers=h, json={"student_id": sid, "start_date": first.isoformat()})
        await client.put(f"/api/crm/groups/{g}/lesson/{today().isoformat()}", headers=hx,
                         json={"marks": [{"student_id": sid, "status": "present"}]})
    bal = (await client.get(f"/api/crm/students/{sid}/balance", headers=h)).json()
    per_group = bal["lines"][0]["amount"]           # ikkala guruh bir xil narx/davomat
    assert bal["charged"] == per_group * 2

    # faqat bitta guruh summasini to'ladi -> hammasi kichik id'li guruhga (g1, t1) tushadi
    await client.post("/api/crm/payments", headers=h,
                      json={"student_id": sid, "amount": per_group, "method": "cash", "paid_at": today().isoformat()})
    month = today().strftime("%Y-%m")
    items = {x["teacher"]["id"]: x for x in (await client.get(f"/api/crm/salary?month={month}", headers=h)).json()["items"]}
    assert items[t1]["revenue"] == per_group and items[t2]["revenue"] == 0
