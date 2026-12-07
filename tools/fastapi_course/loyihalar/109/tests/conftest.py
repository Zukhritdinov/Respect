import os

os.environ["SECRET_KEY"] = "faqat-testlar-uchun-kamida-32-belgili-kalit"
os.environ["ADMIN_PASSWORD"] = "test-admin-paroli"

import pytest
from httpx import ASGITransport, AsyncClient
from sqlmodel import Session, SQLModel, create_engine

from app import db
from app.main import app
from app.models import User
from app.security import create_access_token


@pytest.fixture
def baza(tmp_path, monkeypatch):
    fayl = (tmp_path / "test.db").as_posix()
    sinxron = create_engine(f"sqlite:///{fayl}")
    SQLModel.metadata.create_all(sinxron)
    monkeypatch.setattr(db, "engine", db.make_engine(f"sqlite+aiosqlite:///{fayl}"))
    monkeypatch.setattr(db, "SessionLocal", db.make_session(db.engine))
    yield sinxron
    sinxron.dispose()


@pytest.fixture
def odam(baza):
    def yarat(nom, rol="customer"):
        with Session(baza) as s:
            user = User(username=nom, hashed_password="kerak emas", role=rol)
            s.add(user)
            s.commit()
            return {"Authorization": f"Bearer {create_access_token(user.id)}"}

    return yarat


@pytest.fixture
async def client(baza):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
        yield c
    await db.engine.dispose()


@pytest.fixture
async def mahsulot(client, odam):
    menejer = odam("menejer", "manager")

    async def yarat(stock=10, **maydonlar):
        tana = {"name": "Non", "price": 5000, "stock": stock, **maydonlar}
        return (await client.post("/products", json=tana, headers=menejer)).json()["id"]

    return yarat
