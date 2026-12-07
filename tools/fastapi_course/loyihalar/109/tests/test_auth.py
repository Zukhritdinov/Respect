import asyncio
import time

from app import security


async def test_royxat_va_login(client):
    r = await client.post("/auth/register", json={"username": "Ali", "password": "parol1234"})
    assert r.json() == {"id": 1, "username": "ali", "role": "customer"}
    r = await client.post("/auth/login", data={"username": "ALI", "password": "parol1234"})
    h = {"Authorization": f"Bearer {r.json()['access_token']}"}
    assert (await client.get("/users/me", headers=h)).json()["username"] == "ali"
    assert (await client.post("/auth/login", data={"username": "ali", "password": "xato"})).status_code == 401
    assert (await client.post("/auth/login", data={"username": "yoq", "password": "xato"})).status_code == 401


async def test_rolni_ozi_belgilay_olmaydi(client):
    r = await client.post("/auth/register", json={"username": "ali", "password": "parol1234", "role": "admin"})
    assert r.json()["role"] == "customer"


async def test_parallel_royxat(client):
    tana = {"username": "ali", "password": "parol1234"}
    rs = await asyncio.gather(*(client.post("/auth/register", json=tana) for _ in range(4)))
    assert sorted(r.status_code for r in rs) == [201, 409, 409, 409]


async def test_xeshlash_serverni_toxtatmaydi(client, monkeypatch):
    def sekin_xesh(parol):
        time.sleep(0.5)
        return "xesh"

    async def eng_uzun_toxtash():
        natija, oxirgi = 0.0, time.perf_counter()
        while not tugadi.is_set():
            await asyncio.sleep(0.005)
            hozir = time.perf_counter()
            natija, oxirgi = max(natija, hozir - oxirgi), hozir
        return natija

    monkeypatch.setattr(security.password_hash, "hash", sekin_xesh)
    tugadi = asyncio.Event()
    vazifa = asyncio.create_task(eng_uzun_toxtash())
    await asyncio.sleep(0.02)
    await client.post("/auth/register", json={"username": "ali", "password": "parol1234"})
    tugadi.set()
    assert await vazifa < 0.4


async def test_rollar(client, odam, mahsulot):
    pid = await mahsulot()
    mijoz, admin = odam("mijoz"), odam("boshliq", "admin")
    assert (await client.patch(f"/products/{pid}", json={"price": 1})).status_code == 401
    assert (await client.patch(f"/products/{pid}", json={"price": 1}, headers=mijoz)).status_code == 403
    assert (await client.get("/orders", headers=mijoz)).status_code == 403
    assert (await client.patch("/users/2/role", json={"role": "admin"}, headers=mijoz)).status_code == 403
    assert (await client.patch("/users/2/role", json={"role": "manager"}, headers=admin)).status_code == 200
    assert (await client.patch(f"/products/{pid}", json={"price": 1}, headers=mijoz)).status_code == 200
    assert (await client.patch("/users/3/role", json={"role": "customer"}, headers=admin)).status_code == 409
    assert (await client.patch("/users/2/role", json={"role": "podshoh"}, headers=admin)).status_code == 422


async def test_patch_null(client, odam, mahsulot):
    pid = await mahsulot(description="Issiq")
    xodim = odam("xodim", "manager")
    assert (await client.patch(f"/products/{pid}", json={"price": None}, headers=xodim)).status_code == 422
    assert (await client.patch(f"/products/{pid}", json={"description": None}, headers=xodim)).json()["description"] is None
