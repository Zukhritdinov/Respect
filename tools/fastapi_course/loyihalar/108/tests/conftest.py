import os

os.environ["ADMIN_API_KEY"] = "faqat-testlar-uchun-admin-kaliti"

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine

from app import notifications
from app.database import event, get_session, tashqi_kalitlarni_yoq
from app.main import app


@pytest.fixture
def client(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'test.db'}")
    event.listen(engine, "connect", tashqi_kalitlarni_yoq)
    SQLModel.metadata.create_all(engine)

    def test_sessiyasi():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = test_sessiyasi
    notifications.SENT.clear()
    yield TestClient(app)
    app.dependency_overrides.clear()
    engine.dispose()


@pytest.fixture
def admin():
    return {"X-API-Key": os.environ["ADMIN_API_KEY"]}


@pytest.fixture
def mahsulot(client, admin):
    def yarat(**maydonlar):
        tana = {"name": "Non", "price": 5000, "stock": 10, **maydonlar}
        return client.post("/products", json=tana, headers=admin).json()["id"]

    return yarat


@pytest.fixture
def ombor(client):
    return lambda pid: client.get(f"/products/{pid}").json()["stock"]


@pytest.fixture
def buyurtma(client):
    def ber(*qatorlar):
        items = [{"product_id": pid, "quantity": soni} for pid, soni in qatorlar]
        return client.post("/orders", json={"customer_email": "ali@mail.uz", "items": items})

    return ber
