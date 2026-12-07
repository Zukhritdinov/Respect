from concurrent.futures import ThreadPoolExecutor

import main
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine


@pytest.fixture
def client(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'test.db'}")
    main.event.listen(engine, "connect", main.tashqi_kalitlarni_yoq)
    SQLModel.metadata.create_all(engine)

    def test_sessiyasi():
        with Session(engine) as session:
            yield session

    main.app.dependency_overrides[main.get_session] = test_sessiyasi
    yield TestClient(main.app)
    main.app.dependency_overrides.clear()
    engine.dispose()


@pytest.fixture
def kitob(client):
    def yarat(**maydonlar):
        aid = client.post("/authors", json={"name": "Abdulla Qodiriy", "born_year": 1894}).json()["id"]
        return client.post("/books", json={"title": "Mehrobdan chayon", "author_id": aid, **maydonlar}).json()

    return yarat


def test_kitob_va_muallif(client, kitob):
    k = kitob(copies_total=2)
    assert k["copies_available"] == 2
    assert [b["id"] for b in client.get(f"/authors/{k['author_id']}/books").json()] == [k["id"]]


def test_yoq_muallifga_kitob_404(client):
    assert client.post("/books", json={"title": "A", "author_id": 999}).status_code == 404


def test_patch_null(client, kitob):
    k = kitob(year=1928)
    assert client.patch(f"/books/{k['id']}", json={"title": None}).status_code == 422
    assert client.patch(f"/books/{k['id']}", json={"year": None}).json()["year"] is None


def test_qidiruvda_foiz_oddiy_belgi(client, kitob):
    kitob(title="100% matematika")
    kitob(title="Fizika")
    assert len(client.get("/books", params={"q": "0%"}).json()) == 1
    assert client.get("/books", params={"q": "%%"}).json() == []


def test_olish_va_qaytarish(client, kitob):
    k = kitob()
    qarz = client.post(f"/books/{k['id']}/borrow", json={"borrower": "Ali"}).json()
    assert qarz["loaned_at"].endswith("Z")
    assert client.get(f"/books/{k['id']}").json()["copies_available"] == 0
    assert client.post(f"/books/{k['id']}/borrow", json={"borrower": "Vali"}).status_code == 409
    assert client.delete(f"/books/{k['id']}").status_code == 409
    assert [client.post(f"/loans/{qarz['id']}/return").status_code for _ in range(2)] == [200, 409]
    assert client.get(f"/books/{k['id']}").json()["copies_available"] == 1
    assert client.delete(f"/books/{k['id']}").status_code == 204
    assert client.get("/loans").json() == []


def test_parallel_olishda_ortiqcha_berilmaydi(client, kitob):
    k = kitob(copies_total=3)

    def ol(i):
        return client.post(f"/books/{k['id']}/borrow", json={"borrower": f"Oquvchi {i}"}).status_code

    with ThreadPoolExecutor(10) as p:
        kodlar = list(p.map(ol, range(10)))
    assert (kodlar.count(201), kodlar.count(409)) == (3, 7)
    assert client.get(f"/books/{k['id']}").json()["copies_available"] == 0
    assert len(client.get("/loans").json()) == 3


def test_parallel_qaytarish_bir_marta(client, kitob):
    k = kitob(copies_total=2)
    qarz = client.post(f"/books/{k['id']}/borrow", json={"borrower": "Ali"}).json()
    with ThreadPoolExecutor(8) as p:
        kodlar = list(p.map(lambda _: client.post(f"/loans/{qarz['id']}/return").status_code, range(8)))
    assert kodlar.count(200) == 1
    assert client.get(f"/books/{k['id']}").json()["copies_available"] == 2
