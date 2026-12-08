"""CRM 7-bosqich: direktor hisobotlari — tushum, qarz, davomat, arizalar konversiyasi."""
from tests.conftest import make_admin, register

from app.crm.attendance import today


async def test_hisobotlar(client):
    d, h = await register(client)
    await make_admin(client, d["user"]["id"])
    # o'qituvchi
    tu, ht = await register(client, "oqituvchi", "oq@example.com")
    await client.put(f"/api/crm/users/{tu['user']['id']}/roles", headers=h, json={"roles": ["teacher"]})
    cid = (await client.post("/api/crm/courses", headers=h, json={"name": "Python", "monthly_price": 600000})).json()["id"]
    first = today().replace(day=1)
    gid = (await client.post("/api/crm/groups", headers=h, json={
        "course_id": cid, "teacher_id": tu["user"]["id"], "name": "PY-1", "days": [1, 2, 3, 4, 5, 6, 7],
        "start_time": "18:00", "start_date": first.isoformat(), "capacity": 10, "status": "active"})).json()["id"]
    sid = (await client.post("/api/crm/students", headers=h, json={"full_name": "Sardor"})).json()["id"]
    await client.post(f"/api/crm/groups/{gid}/members", headers=h, json={"student_id": sid, "start_date": first.isoformat()})
    await client.put(f"/api/crm/groups/{gid}/lesson/{today().isoformat()}", headers=ht,
                     json={"marks": [{"student_id": sid, "status": "present", "grade": 5}]})
    await client.post("/api/crm/payments", headers=h,
                      json={"student_id": sid, "amount": 300000, "method": "cash", "paid_at": today().isoformat()})
    # ariza: yangi -> o'quvchi (konversiya)
    await client.post("/api/crm/leads", headers=h, json={"full_name": "Lola", "phone": "+998901112233"})

    r = await client.get("/api/crm/reports", headers=h)
    assert r.status_code == 200, r.text
    data = r.json()

    # tushum
    assert data["finance"]["today"] == 300000
    assert len(data["revenue_by_month"]) == 6
    assert data["revenue_by_month"][-1] == {"month": today().strftime("%Y-%m"), "amount": 300000}
    # davomat: 1 ta keldi -> 100%
    assert data["attendance"]["total"] == 1 and data["attendance"]["percent"] == 100
    assert data["attendance"]["counts"]["present"] == 1
    # arizalar
    assert data["leads"]["total"] == 1 and data["leads"]["counts"]["new"] == 1

    # o'qituvchi hisobotni ko'ra olmaydi (faqat direktor)
    assert (await client.get("/api/crm/reports", headers=ht)).status_code == 403


async def test_hisobot_bosh(client):
    """Ma'lumot yo'q bo'lsa ham hisobot ishlaydi (nol/none)."""
    d, h = await register(client)
    await make_admin(client, d["user"]["id"])
    data = (await client.get("/api/crm/reports", headers=h)).json()
    assert data["finance"]["today"] == 0
    assert data["attendance"]["percent"] is None
    assert data["leads"]["conversion"] is None
    assert all(x["amount"] == 0 for x in data["revenue_by_month"])
