from typing import Annotated

from fastapi import Depends
from sqlalchemy import event
from sqlmodel import Session, create_engine

from app.config import settings

engine = create_engine(settings.database_url)


def tashqi_kalitlarni_yoq(ulanish, _):
    ulanish.execute("PRAGMA foreign_keys = ON")


if engine.dialect.name == "sqlite":
    event.listen(engine, "connect", tashqi_kalitlarni_yoq)


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
