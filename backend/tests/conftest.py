import os

os.environ["ENV"] = "test"
os.environ["SECRET_KEY"] = "test-secret-key-test-secret-key-1234"

import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine
from sqlmodel import SQLModel
from sqlmodel.ext.asyncio.session import AsyncSession

from app import mailer
from app.db import get_session
from app.crm import models as _crm_models  # noqa: F401  (CRM jadvallari metadata'da bo'lsin)
from app.main import app
from app.ratelimit import reset_limits


# TEST_DATABASE_URL=postgresql+asyncpg://… berilsa, butun to'plam PostgreSQL'da ishlaydi (jadvallar har testda qayta yaratiladi)
TEST_DB = os.environ.get("TEST_DATABASE_URL")


@pytest.fixture
async def client(tmp_path):
    if TEST_DB:
        engine = create_async_engine(TEST_DB)
        async with engine.begin() as conn:
            await conn.run_sync(SQLModel.metadata.drop_all)
            await conn.run_sync(SQLModel.metadata.create_all)
    else:
        engine = create_async_engine(f"sqlite+aiosqlite:///{tmp_path/'t.db'}", connect_args={"check_same_thread": False})
        async with engine.begin() as conn:
            await conn.run_sync(SQLModel.metadata.create_all)

    async def override():
        async with AsyncSession(engine, expire_on_commit=False) as s:
            yield s

    app.dependency_overrides[get_session] = override
    reset_limits()
    mailer.OUTBOX.clear()
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
        c.engine = engine
        yield c
    app.dependency_overrides.clear()
    await engine.dispose()


async def register(client, name="ali", email="ali@example.com", pw="parol12345"):
    r = await client.post("/api/auth/register", json={"username": name, "email": email, "password": pw})
    assert r.status_code == 201, r.text
    d = r.json()
    return d, {"Authorization": f"Bearer {d['access_token']}"}


async def make_admin(client, user_id):
    from app.models import User
    async with AsyncSession(client.engine) as s:
        u = await s.get(User, user_id)
        u.role = "admin"
        s.add(u)
        await s.commit()
