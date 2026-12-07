"""CRM 4-bosqich: arizalar."""
from tests.conftest import make_admin, register


async def _admin(client):
    d, h = await register(client)
    await make_admin(client, d["user"]["id"])
    return h


async def test_sayt_formasi_va_takror(client):
    h = await _admin(client)
    r = await client.post("/api/leads", json={"full_name": "  Sardor   Karimov ", "phone": "+998 90 123-45-67", "course": "Python"})
    assert r.status_code == 201 and r.json() == {"ok": True}
    # bot tuzog'i: javob bir xil, lekin saqlanmaydi
    assert (await client.post("/api/leads", json={"full_name": "Bot", "phone": "+998901111111", "website": "http://spam"})).status_code == 201
    # noto'g'ri telefon
    assert (await client.post("/api/leads", json={"full_name": "Ali", "phone": "salom"})).status_code == 422
    # shu raqamdan qayta ariza — yangi ariza ochilmaydi, izoh qo'shiladi
    assert (await client.post("/api/leads", json={"full_name": "Sardor", "phone": "998901234567", "course": "JavaScript"})).status_code == 201

    lst = (await client.get("/api/crm/leads", headers=h)).json()
    assert lst["total"] == 1
    x = lst["items"][0]
    assert x["full_name"] == "Sardor Karimov" and x["status"] == "new" and x["source"] == "site" and x["course"] == "Python"
    det = (await client.get(f"/api/crm/leads/{x['id']}", headers=h)).json()
    assert "qayta ariza: JavaScript" in det["notes"][0]["text"] and det["notes"][0]["author"] is None
    assert (await client.get("/api/crm/leads/summary", headers=h)).json() == {"new": 1, "contacted": 0, "student": 0, "rejected": 0}


async def test_huquq(client):
    await _admin(client)
    _, hs = await register(client, "sardor", "sardor@example.com")
    assert (await client.get("/api/crm/leads", headers=hs)).status_code == 403
    t, ht = await register(client, "vali", "vali@example.com")
    assert (await client.get("/api/crm/leads", headers=ht)).status_code == 403  # o'qituvchiga arizalar yopiq
    assert (await client.get("/api/crm/leads")).status_code == 401


async def test_holatlar_izoh_va_aylantirish(client):
    h = await _admin(client)
    r = await client.post("/api/crm/leads", headers=h, json={"full_name": "Malika Usmonova", "phone": "+998 93 555 44 33", "course": "Python"})
    assert r.status_code == 201 and r.json()["source"] == "manual"
    lid = r.json()["id"]
    # bog'lanildi
    p = await client.patch(f"/api/crm/leads/{lid}", headers=h, json={"status": "contacted"})
    assert p.status_code == 200 and p.json()["status"] == "contacted"
    assert "Yangi → Bog'lanildi" in p.json()["notes"][0]["text"]
    # izoh
    n = await client.post(f"/api/crm/leads/{lid}/notes", headers=h, json={"text": "Dushanba kuni qo'ng'iroq qilish"})
    assert n.status_code == 201 and n.json()["notes"][0]["text"] == "Dushanba kuni qo'ng'iroq qilish"
    # sababsiz rad etib bo'lmaydi
    assert (await client.patch(f"/api/crm/leads/{lid}", headers=h, json={"status": "rejected"})).status_code == 422
    # "student" holatini qo'lda qo'yib bo'lmaydi — faqat aylantirish orqali
    assert (await client.patch(f"/api/crm/leads/{lid}", headers=h, json={"status": "student"})).status_code == 422
    # aylantirish: o'quvchi profili ochiladi
    c = await client.post(f"/api/crm/leads/{lid}/convert", headers=h)
    assert c.status_code == 201
    sid = c.json()["student_id"]
    assert c.json()["lead"]["status"] == "student" and c.json()["lead"]["student_id"] == sid
    s = (await client.get(f"/api/crm/students/{sid}", headers=h)).json()
    assert s["full_name"] == "Malika Usmonova" and s["phone"] == "+998 93 555 44 33" and "Arizadan" in s["note"]
    # ikkinchi marta aylantirib ham, o'zgartirib ham bo'lmaydi
    assert (await client.post(f"/api/crm/leads/{lid}/convert", headers=h)).status_code == 409
    assert (await client.patch(f"/api/crm/leads/{lid}", headers=h, json={"status": "new"})).status_code == 409
    # jurnal: telefon raqami yozilmaydi
    log = (await client.get("/api/crm/audit?entity=lead", headers=h)).json()
    text = str(log)
    assert "lead.convert" in text and "555" not in text


async def test_rad_etish_va_qidiruv(client):
    h = await _admin(client)
    a = (await client.post("/api/crm/leads", headers=h, json={"full_name": "Aziz", "phone": "+998901112233"})).json()
    await client.post("/api/crm/leads", headers=h, json={"full_name": "Bobur", "phone": "+998907778899"})
    r = await client.patch(f"/api/crm/leads/{a['id']}", headers=h, json={"status": "rejected", "reject_reason": "Narx qimmat"})
    assert r.json()["status"] == "rejected" and r.json()["reject_reason"] == "Narx qimmat"
    assert (await client.get("/api/crm/leads?status=rejected", headers=h)).json()["total"] == 1
    assert (await client.get("/api/crm/leads?q=bob", headers=h)).json()["items"][0]["full_name"] == "Bobur"
    assert (await client.get("/api/crm/leads?q=7778", headers=h)).json()["total"] == 1
    # qayta ochish mumkin (rad etgan odam keyin qaytib kelsa)
    back = await client.patch(f"/api/crm/leads/{a['id']}", headers=h, json={"status": "new"})
    assert back.json()["status"] == "new" and back.json()["reject_reason"] is None
    assert (await client.get("/api/crm/leads/999", headers=h)).status_code == 404
