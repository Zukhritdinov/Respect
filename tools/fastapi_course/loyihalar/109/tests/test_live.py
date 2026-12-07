import pytest
from fastapi.testclient import TestClient
from starlette.websockets import WebSocketDisconnect

from app.main import app


@pytest.fixture
def jonli(baza):
    with TestClient(app) as c:
        yield c


def token(sarlavha):
    return {"token": sarlavha["Authorization"].removeprefix("Bearer ")}


def test_menejer_jonli_xabar_oladi(jonli, odam):
    xodim, ali = odam("xodim", "manager"), odam("ali")
    pid = jonli.post("/products", json={"name": "Non", "price": 5000, "stock": 9}, headers=xodim).json()["id"]
    with jonli.websocket_connect("/ws/orders") as ws:
        ws.send_json(token(xodim))
        assert ws.receive_json() == {"event": "tayyor"}
        jonli.post("/orders", json={"items": [{"product_id": pid, "quantity": 2}]}, headers=ali)
        assert ws.receive_json() == {"event": "order_created", "order_id": 1, "total": 10000}


@pytest.mark.parametrize("xabar", ['{"token": "buzuq"}', "{}", "salom", "[1]"])
def test_yaroqsiz_birinchi_xabar(jonli, xabar):
    with jonli.websocket_connect("/ws/orders") as ws:
        ws.send_text(xabar)
        with pytest.raises(WebSocketDisconnect) as e:
            ws.receive_json()
        assert e.value.code == 1008


def test_mijoz_kira_olmaydi(jonli, odam):
    with jonli.websocket_connect("/ws/orders") as ws:
        ws.send_json(token(odam("ali")))
        with pytest.raises(WebSocketDisconnect):
            ws.receive_json()


def test_admin_yaratilgan(jonli):
    r = jonli.post("/auth/login", data={"username": "admin", "password": "test-admin-paroli"})
    h = {"Authorization": f"Bearer {r.json()['access_token']}"}
    assert jonli.get("/users/me", headers=h).json()["role"] == "admin"
