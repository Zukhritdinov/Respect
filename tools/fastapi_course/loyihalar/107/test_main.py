import os
from concurrent.futures import ThreadPoolExecutor

os.environ["SECRET_KEY"] = "faqat-testlar-uchun-kamida-32-belgili-kalit"

import jwt
import main
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine

KALIT = os.environ["SECRET_KEY"]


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


def royxat(client, nom="ali", parol="parol1234"):
    return client.post("/auth/register", json={"username": nom, "password": parol})


def kir(client, nom="ali", parol="parol1234"):
    return client.post("/auth/login", data={"username": nom, "password": parol})


@pytest.fixture
def ali(client):
    royxat(client)
    return {"Authorization": f"Bearer {kir(client).json()['access_token']}"}


@pytest.fixture
def vali(client):
    royxat(client, "vali")
    return {"Authorization": f"Bearer {kir(client, 'vali').json()['access_token']}"}


def post(client, kim, **maydonlar):
    return client.post("/posts", json={"title": "Salom", "body": "Matn", **maydonlar}, headers=kim).json()["id"]


def test_royxat_parolni_qaytarmaydi(client):
    r = royxat(client)
    assert r.status_code == 201
    assert r.json() == {"id": 1, "username": "ali"}


@pytest.mark.parametrize(("nom", "parol"), [("ab", "parol1234"), ("ab!", "parol1234"), ("ali vali", "parol1234"), ("ali", "qisqa")])
def test_yaroqsiz_royxat_422(client, nom, parol):
    assert royxat(client, nom, parol).status_code == 422


def test_katta_harf_bilan_qayta_olish_mumkin_emas(client):
    royxat(client, "ali")
    assert royxat(client, "ALI").status_code == 409
    assert kir(client, "Ali").status_code == 200


def test_parallel_royxat_bittasi_otadi(client):
    with ThreadPoolExecutor(4) as p:
        kodlar = list(p.map(lambda _: royxat(client).status_code, range(4)))
    assert sorted(kodlar) == [201, 409, 409, 409]


def test_xato_login_bir_xil_javob(client):
    royxat(client)
    a, b = kir(client, "ali", "xato-parol"), kir(client, "yoq_odam", "xato-parol")
    assert a.status_code == b.status_code == 401
    assert a.json() == b.json()


@pytest.mark.parametrize(
    "token",
    [
        jwt.encode({"sub": "1", "exp": 1}, KALIT, algorithm="HS256"),
        jwt.encode({"sub": "1", "exp": 9999999999}, "boshqa-kalit-boshqa-kalit-boshqa-kalit", algorithm="HS256"),
        jwt.encode({"sub": "1", "exp": 9999999999}, "", algorithm="none"),
        jwt.encode({"sub": "1"}, KALIT, algorithm="HS256"),
        jwt.encode({"sub": "admin", "exp": 9999999999}, KALIT, algorithm="HS256"),
        jwt.encode({"sub": "77", "exp": 9999999999}, KALIT, algorithm="HS256"),
        "buzuq",
    ],
    ids=["muddati otgan", "boshqa kalit", "imzosiz", "muddatsiz", "sub son emas", "yoq foydalanuvchi", "buzuq"],
)
def test_yaroqsiz_token_401(client, ali, token):
    r = client.get("/users/me", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 401 and r.headers["www-authenticate"] == "Bearer"


def test_faqat_muallif_tahrirlaydi(client, ali, vali):
    pid = post(client, ali, published=True)
    assert client.patch(f"/posts/{pid}", json={"title": "X"}).status_code == 401
    assert client.patch(f"/posts/{pid}", json={"title": "X"}, headers=vali).status_code == 403
    assert client.delete(f"/posts/{pid}", headers=vali).status_code == 403
    assert client.patch(f"/posts/{pid}", json={"title": "X"}, headers=ali).json()["title"] == "X"


def test_qoralama_begonaga_yoq(client, ali, vali):
    pid = post(client, ali)
    for javob in [client.get(f"/posts/{pid}"), client.patch(f"/posts/{pid}", json={}, headers=vali), client.delete(f"/posts/{pid}", headers=vali)]:
        assert javob.status_code == 404
    assert client.get("/posts").json() == []
    assert [p["id"] for p in client.get("/users/me/posts", headers=ali).json()] == [pid]


def test_muallifni_ozi_belgilay_olmaydi(client, ali, vali):
    pid = post(client, vali, author_id=1, published=True)
    assert client.get(f"/posts/{pid}").json()["author_id"] == 2


def test_patch_null_422(client, ali):
    pid = post(client, ali, published=True)
    assert client.patch(f"/posts/{pid}", json={"title": None}, headers=ali).status_code == 422


def test_post_ochsa_izohlar_ham(client, ali, vali):
    pid = post(client, ali, published=True)
    assert client.post(f"/posts/{pid}/comments", json={"text": "Zo'r!"}, headers=vali).status_code == 201
    assert client.delete(f"/posts/{pid}", headers=ali).status_code == 204
    assert client.get(f"/posts/{pid}/comments").status_code == 404
