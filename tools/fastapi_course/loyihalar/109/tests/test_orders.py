import asyncio


async def buyurtma(client, kim, *qatorlar):
    items = [{"product_id": p, "quantity": n} for p, n in qatorlar]
    return await client.post("/orders", json={"items": items}, headers=kim)


async def ombor(client):
    return {p["id"]: p["stock"] for p in (await client.get("/products")).json()}


async def test_parallel_buyurtma(client, odam, mahsulot):
    pid, ali = await mahsulot(stock=3), odam("ali")
    rs = await asyncio.gather(*(buyurtma(client, ali, (pid, 1)) for _ in range(10)))
    kodlar = [r.status_code for r in rs]
    assert (kodlar.count(201), kodlar.count(409)) == (3, 7)
    assert await ombor(client) == {pid: 0}


async def test_bittasi_yetmasa_hammasi_qaytadi(client, odam, mahsulot):
    non, sut, ali = await mahsulot(stock=5), await mahsulot(stock=1), odam("ali")
    assert (await buyurtma(client, ali, (non, 2), (sut, 3))).status_code == 409
    assert (await buyurtma(client, ali, (non, 2), (999, 1))).status_code == 404
    assert await ombor(client) == {non: 5, sut: 1}
    assert (await client.get("/orders/my", headers=ali)).json() == []


async def test_begona_buyurtma_404(client, odam, mahsulot):
    pid, ali, vali = await mahsulot(), odam("ali"), odam("vali")
    oid = (await buyurtma(client, ali, (pid, 1))).json()["id"]
    assert (await client.get(f"/orders/{oid}", headers=vali)).status_code == 404
    assert (await client.post(f"/orders/{oid}/cancel", headers=vali)).status_code == 404
    assert (await client.get(f"/orders/{oid}", headers=odam("xodim", "manager"))).status_code == 200


async def test_parallel_bekor_bir_marta(client, odam, mahsulot):
    pid, ali = await mahsulot(stock=10), odam("ali")
    oid = (await buyurtma(client, ali, (pid, 4))).json()["id"]
    rs = await asyncio.gather(*(client.post(f"/orders/{oid}/cancel", headers=ali) for _ in range(6)))
    kodlar = [r.status_code for r in rs]
    assert (kodlar.count(200), kodlar.count(409)) == (1, 5)
    assert await ombor(client) == {pid: 10}
