from concurrent.futures import ThreadPoolExecutor

from app import notifications


def test_narx_muzlaydi(client, mahsulot, buyurtma, ombor, admin):
    pid = mahsulot()
    r = buyurtma((pid, 3))
    assert r.status_code == 201 and r.json()["total"] == 15000
    assert ombor(pid) == 7
    client.patch(f"/products/{pid}", json={"price": 9000}, headers=admin)
    eski = client.get(f"/orders/{r.json()['id']}", headers={"X-Order-Token": r.json()["token"]}).json()
    assert eski["total"] == 15000 and eski["items"][0]["unit_price"] == 5000


def test_bittasi_yetmasa_hech_narsa_ozgarmaydi(client, mahsulot, buyurtma, ombor, admin):
    non, sut = mahsulot(), mahsulot(name="Sut", stock=1)
    assert buyurtma((non, 2), (sut, 5)).status_code == 409
    assert buyurtma((non, 2), (999, 1)).status_code == 404
    assert (ombor(non), ombor(sut)) == (10, 1)
    assert client.get("/orders", headers=admin).json() == []
    assert notifications.SENT == []


def test_takror_qatorlar_qoshiladi(mahsulot, buyurtma):
    pid = mahsulot()
    assert buyurtma((pid, 6), (pid, 6)).status_code == 409
    assert buyurtma((pid, 2), (pid, 3)).json()["total"] == 25000


def test_begona_buyurtma_404(client, mahsulot, buyurtma, ombor):
    pid = mahsulot()
    b1, b2 = buyurtma((pid, 1)).json(), buyurtma((pid, 1)).json()
    for sarlavha in [{}, {"X-Order-Token": ""}, {"X-Order-Token": b2["token"]}]:
        assert client.get(f"/orders/{b1['id']}", headers=sarlavha).status_code == 404
        assert client.post(f"/orders/{b1['id']}/cancel", headers=sarlavha).status_code == 404
    assert ombor(pid) == 8


def test_token_bir_marta_korinadi(client, mahsulot, buyurtma, admin):
    buyurtma((mahsulot(), 1))
    r = client.get("/orders", headers=admin)
    assert len(r.json()) == 1 and "token" not in r.text


def test_bekor_qilish(client, mahsulot, buyurtma, ombor):
    pid = mahsulot()
    b = buyurtma((pid, 4)).json()
    bekor = [client.post(f"/orders/{b['id']}/cancel", headers={"X-Order-Token": b["token"]}) for _ in range(2)]
    assert [r.status_code for r in bekor] == [200, 409]
    assert bekor[0].json()["status"] == "cancelled" and ombor(pid) == 10


def test_parallel_buyurtma(mahsulot, buyurtma, ombor):
    pid = mahsulot(stock=5)
    with ThreadPoolExecutor(12) as p:
        kodlar = list(p.map(lambda _: buyurtma((pid, 1)).status_code, range(12)))
    assert (kodlar.count(201), kodlar.count(409), ombor(pid)) == (5, 7, 0)


def test_parallel_bekor_bir_marta(client, mahsulot, buyurtma, ombor):
    pid = mahsulot()
    b = buyurtma((pid, 5)).json()

    def bekor(_):
        return client.post(f"/orders/{b['id']}/cancel", headers={"X-Order-Token": b["token"]}).status_code

    with ThreadPoolExecutor(8) as p:
        kodlar = list(p.map(bekor, range(8)))
    assert kodlar.count(200) == 1 and ombor(pid) == 10


def test_xat_ketmasa_ham_buyurtma_qabul(mahsulot, buyurtma, monkeypatch):
    def buzuq(*a):
        raise ConnectionError("SMTP ishlamayapti")

    pid = mahsulot()
    assert buyurtma((pid, 1)).status_code == 201
    assert notifications.SENT == [{"to": "ali@mail.uz", "subject": "Buyurtma #1", "total": 5000}]
    monkeypatch.setattr(notifications, "send_email", buzuq)
    assert buyurtma((pid, 1)).status_code == 201
