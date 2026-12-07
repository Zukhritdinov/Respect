from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy.exc import IntegrityError

from app import db, live
from app.config import get_settings
from app.models import User
from app.routers import auth, orders, products
from app.security import hash_password


async def seed_admin() -> None:
    s = get_settings()
    async with db.SessionLocal() as session:
        parol = await hash_password(s.admin_password.get_secret_value())
        session.add(User(username=s.admin_username, hashed_password=parol, role="admin"))
        try:
            await session.commit()
        except IntegrityError:
            pass  # admin allaqachon bor


@asynccontextmanager
async def lifespan(app: FastAPI):
    await seed_admin()
    yield
    await db.engine.dispose()


app = FastAPI(title="Do'kon Pro", version="5.0.0", lifespan=lifespan)
app.include_router(auth.router)
app.include_router(products.router)
app.include_router(orders.router)
app.include_router(live.router)


@app.get("/health", tags=["Umumiy"])
async def health():
    return {"status": "ok"}
