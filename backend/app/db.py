from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import create_async_engine
from sqlmodel.ext.asyncio.session import AsyncSession

from app.config import get_settings

_url = get_settings().async_database_url
if _url.startswith("sqlite"):
    engine = create_async_engine(_url, connect_args={"check_same_thread": False})
else:
    # pool_pre_ping: Neon bo'sh turganda o'chadi, uzilib qolgan ulanish qayta ochiladi
    engine = create_async_engine(_url, pool_pre_ping=True, pool_size=5, max_overflow=5)


async def get_session():
    async with AsyncSession(engine, expire_on_commit=False) as session:
        yield session


SessionDep = Annotated[AsyncSession, Depends(get_session)]
