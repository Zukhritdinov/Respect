from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from app import sqlrun
from app.ratelimit import rate_limit

router = APIRouter(prefix="/api/sql", tags=["PostgreSQL kursi"])


class SqlIn(BaseModel):
    sql: str = Field(max_length=sqlrun.MAX_SQL)


# Oddiy `def`: so'rov 2 soniyagacha ishlashi mumkin, FastAPI uni alohida oqimda bajaradi
@router.post("/run", dependencies=[Depends(rate_limit("sql", 120, 300))])
def run(data: SqlIn):
    """So'rovni o'quv PostgreSQL bazasida bajaradi va bekor qiladi (ROLLBACK — hech narsa saqlanmaydi)."""
    return {"results": sqlrun.run(data.sql)}


@router.get("/schema")
def schema():
    return {"tables": sqlrun.schema()}
