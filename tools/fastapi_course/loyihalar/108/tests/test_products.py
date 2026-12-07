import pytest


@pytest.mark.parametrize("kalit", [{}, {"X-API-Key": "xato"}, {"X-API-Key": ""}])
def test_admin_kaliti_shart(client, mahsulot, kalit):
    pid = mahsulot()
    assert client.post("/products", json={"name": "Sut", "price": 1}, headers=kalit).status_code == 401
    assert client.patch(f"/products/{pid}", json={"price": 1}, headers=kalit).status_code == 401
    assert client.delete(f"/products/{pid}", headers=kalit).status_code == 401
    assert client.get("/orders", headers=kalit).status_code == 401


def test_filtrlar(client, mahsulot):
    for nom, narx, soni in [("Non", 5000, 10), ("Sut", 12000, 0), ("Pishloq", 40000, 5)]:
        mahsulot(name=nom, price=narx, stock=soni)

    def nomlar(**p):
        return [x["name"] for x in client.get("/products", params=p).json()]

    assert nomlar(in_stock=True) == ["Non", "Pishloq"]
    assert nomlar(max_price=12000) == ["Non", "Sut"]
    assert nomlar(q="PISH") == ["Pishloq"]
    assert nomlar(q="%%") == []
    assert len(nomlar(limit=2)) == 2


def test_patch_null_422(client, mahsulot, admin):
    pid = mahsulot()
    assert client.patch(f"/products/{pid}", json={"price": None}, headers=admin).status_code == 422


def test_arxivlangan_korinmaydi(client, mahsulot, buyurtma, admin):
    pid = mahsulot()
    assert client.delete(f"/products/{pid}", headers=admin).status_code == 204
    assert client.get(f"/products/{pid}").status_code == 404
    assert client.get("/products").json() == []
    assert buyurtma((pid, 1)).status_code == 404
