import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import select

from app.config import get_settings
from app.db import engine
from app.db import AsyncSession
from sqlmodel import SQLModel

from app.models import User
from app.crm import attendance as crm_att
from app.crm import edu as crm_edu
from app.crm import finance as crm_fin
from app.crm import leads as crm_leads
from app.crm import parent as crm_parent
from app.crm import reports as crm_reports
from app.crm import router as crm
from app.crm import salary as crm_salary
from app.routers import admin, auth, courses, progress, quiz, sql
from app.security import now, password_hash

log = logging.getLogger("respect")


async def seed_admin():
    s = get_settings()
    if not (s.admin_email and s.admin_password):
        return
    async with AsyncSession(engine) as session:
        exists = (await session.exec(select(User).where(User.email == s.admin_email.lower()))).first()
        if exists:
            return
        session.add(User(
            username=s.admin_username, email=s.admin_email.lower(), role="admin",
            hashed_password=password_hash.hash(s.admin_password), created_at=now(),
        ))
        await session.commit()
        log.info("Admin yaratildi: %s", s.admin_email)


@asynccontextmanager
async def lifespan(app: FastAPI):
    if get_settings().env == "dev":  # prod'da alembic ishlatiladi
        async with engine.begin() as conn:
            await conn.run_sync(SQLModel.metadata.create_all)
    await seed_admin()
    yield


def create_app() -> FastAPI:
    s = get_settings()
    # Prod'da API hujjatlari yopiladi (butun sxema internetda ochilmasin); dev'da ochiq qoladi.
    docs = {"docs_url": None, "redoc_url": None, "openapi_url": None} if s.env == "prod" else {}
    app = FastAPI(title="Respect School API", version="1.0.0", lifespan=lifespan, **docs)
    app.add_middleware(
        CORSMiddleware, allow_origins=s.origins, allow_credentials=False,
        allow_methods=["*"], allow_headers=["*"],
    )
    for r in (auth, courses, quiz, progress, admin, sql, crm, crm_edu, crm_att, crm_fin, crm_leads, crm_salary, crm_parent, crm_reports):
        app.include_router(r.router)

    @app.get("/health", tags=["Tizim"])
    async def health():
        return {"status": "ok"}

    return app


app = create_app()
