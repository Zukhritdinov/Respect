"""CRM poydevori: rollar, huquqlar matritsasi, jurnal."""
from tests.conftest import make_admin, register

from app.crm.perms import PERMS, ROLES, can


def test_huquqlar_matritsasi_rejaga_mos():
    # docs/CRM_REJA.md, 4-bo'lim: kim nimani qila oladi
    kutilgan = {
        "leads.manage": {"admin", "manager"},
        "students.manage": {"admin", "manager"},
        "teachers.manage": {"admin", "manager"},
        "attendance.mark": {"admin", "teacher"},
        "payments.accept": {"admin", "manager"},
        "payments.storno": {"admin"},
        "salary.view_all": {"admin"},
        "salary.view_own": {"admin", "teacher"},
        "salary.pay": {"admin"},
        "roles.manage": {"admin"},
        "audit.view": {"admin"},
    }
    for perm, rollar in kutilgan.items():
        assert set(PERMS[perm]) == rollar, perm
    assert set(ROLES) == {"admin", "manager", "teacher", "parent", "student"}
    # ota-ona va o'quvchi CRM paneliga kirmaydi; hech qanday pul amalini bajara olmaydi
    for r in ("parent", "student"):
        assert not can({r}, "crm.view") and not can({r}, "payments.accept")
    assert all(PERMS[p] <= set(ROLES) for p in PERMS)


async def test_rollar_va_jurnal(client):
    d, h = await register(client)
    assert (await client.get("/api/crm/me", headers=h)).json()["roles"] == ["student"]
    assert (await client.get("/api/crm/users", headers=h)).status_code == 403
    assert (await client.get("/api/crm/me")).status_code == 401
    await make_admin(client, d["user"]["id"])
    me = (await client.get("/api/crm/me", headers=h)).json()
    assert me["roles"] == ["admin"] and "roles.manage" in me["permissions"]

    d2, h2 = await register(client, "vali", "vali@example.com")
    uid = d2["user"]["id"]
    r = await client.put(f"/api/crm/users/{uid}/roles", headers=h, json={"roles": ["teacher", "manager"]})
    assert r.status_code == 200 and r.json()["roles"] == ["manager", "teacher"]
    m2 = (await client.get("/api/crm/me", headers=h2)).json()
    assert "crm.view" in m2["permissions"] and "payments.accept" in m2["permissions"]
    assert "payments.storno" not in m2["permissions"] and "roles.manage" not in m2["permissions"]
    # menejer rollarni o'zgartira olmaydi
    assert (await client.put(f"/api/crm/users/{uid}/roles", headers=h2, json={"roles": ["admin"]})).status_code == 403
    assert (await client.put(f"/api/crm/users/{uid}/roles", headers=h, json={"roles": ["boss"]})).status_code == 422
    # o'zini direktorlikdan chiqara olmaydi
    me_id = d["user"]["id"]
    assert (await client.put(f"/api/crm/users/{me_id}/roles", headers=h, json={"roles": ["teacher"]})).status_code == 400

    teachers = (await client.get("/api/crm/users?role=teacher", headers=h)).json()
    assert [u["username"] for u in teachers["items"]] == ["vali"]
    log = (await client.get("/api/crm/audit", headers=h)).json()
    assert log["total"] == 1
    e = log["items"][0]
    assert e["action"] == "roles.update" and e["actor"] == "ali" and e["entity_id"] == str(uid) and e["target"] == "vali"
    assert e["data"] == {"oldin": ["student"], "keyin": ["manager", "teacher"]}
    assert (await client.get("/api/crm/audit", headers=h2)).status_code == 403


async def test_admin_paneli_rollar_bilan_sinxron(client):
    d, h = await register(client)
    await make_admin(client, d["user"]["id"])
    d2, _ = await register(client, "vali", "vali@example.com")
    uid = d2["user"]["id"]
    await client.put(f"/api/crm/users/{uid}/roles", headers=h, json={"roles": ["teacher"]})
    r = await client.patch(f"/api/admin/users/{uid}", headers=h, json={"role": "admin"})
    assert r.status_code == 200 and r.json()["role"] == "admin"
    u = (await client.get("/api/crm/users?q=vali", headers=h)).json()["items"][0]
    assert u["roles"] == ["admin", "teacher"]  # o'qituvchi roli yo'qolmadi
    await client.patch(f"/api/admin/users/{uid}", headers=h, json={"role": "student", "is_active": False})
    u = (await client.get("/api/crm/users?q=vali", headers=h)).json()["items"][0]
    assert u["roles"] == ["teacher"] and u["is_active"] is False
    actions = [x["action"] for x in (await client.get("/api/crm/audit", headers=h)).json()["items"]]
    assert actions == ["user.block", "roles.update", "roles.update", "roles.update"]


async def test_menejer_oqituvchi_qoshadi_oquvchini_arxivlaydi(client):
    d, h = await register(client)  # ali — direktor
    await make_admin(client, d["user"]["id"])
    dm, hm = await register(client, "mira", "mira@example.com")  # menejer
    await client.put(f"/api/crm/users/{dm['user']['id']}/roles", headers=h, json={"roles": ["manager"]})
    dt, ht = await register(client, "tim", "tim@example.com")  # bo'lajak o'qituvchi
    tid = dt["user"]["id"]

    # oddiy foydalanuvchi o'qituvchi qo'sha olmaydi
    assert (await client.post("/api/crm/teachers", headers=ht, json={"user_id": tid})).status_code == 403
    # menejer o'qituvchi qo'shadi — faqat teacher roli qo'shiladi, boshqa rollari saqlanadi
    assert (await client.post("/api/crm/teachers", headers=hm, json={"user_id": tid})).status_code == 201
    assert set((await client.get("/api/crm/me", headers=ht)).json()["roles"]) == {"student", "teacher"}
    assert "tim" in [u["username"] for u in (await client.get("/api/crm/users?role=teacher", headers=h)).json()["items"]]
    # menejer baribir admin/menejer rol bera olmaydi (to'liq rollar endpointi yopiq)
    assert (await client.put(f"/api/crm/users/{tid}/roles", headers=hm, json={"roles": ["admin"]})).status_code == 403
    # menejer o'qituvchi rolini olib tashlaydi
    assert (await client.delete(f"/api/crm/teachers/{tid}", headers=hm)).status_code == 200
    assert "teacher" not in (await client.get("/api/crm/me", headers=ht)).json()["roles"]

    # menejer o'quvchi qo'shadi va arxivlaydi (o'chirish = arxivlash)
    sid = (await client.post("/api/crm/students", headers=hm, json={"full_name": "Olim Olimov"})).json()["id"]
    assert (await client.patch(f"/api/crm/students/{sid}", headers=hm,
                               json={"full_name": "Olim Olimov", "status": "archived"})).status_code == 200
    assert sid not in [s["id"] for s in (await client.get("/api/crm/students", headers=hm)).json()["items"]]
    assert sid in [s["id"] for s in (await client.get("/api/crm/students?status=archived", headers=hm)).json()["items"]]
