import asyncio

from alembic import context
from sqlmodel import SQLModel

from app import models  # noqa: F401 - jadvallar metadata'ga yozilsin
from app.config import get_settings
from app.db import make_engine


def bajar(ulanish) -> None:
    context.configure(connection=ulanish, target_metadata=SQLModel.metadata, render_as_batch=True)
    with context.begin_transaction():
        context.run_migrations()


async def main() -> None:
    engine = make_engine(get_settings().database_url)
    async with engine.connect() as ulanish:
        await ulanish.run_sync(bajar)
        await ulanish.commit()
    await engine.dispose()


asyncio.run(main())
