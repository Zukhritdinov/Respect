from secrets import compare_digest
from typing import Annotated

from fastapi import Depends, HTTPException, Query
from fastapi.security import APIKeyHeader

from app.config import settings

api_key = APIKeyHeader(name="X-API-Key")


def require_admin(kalit: Annotated[str, Depends(api_key)]) -> None:
    togri = settings.admin_api_key.get_secret_value()
    if not compare_digest(kalit.encode(), togri.encode()):
        raise HTTPException(status_code=401, detail="Admin kaliti noto'g'ri", headers={"WWW-Authenticate": "APIKey"})


AdminDep = Depends(require_admin)


class Pagination:
    def __init__(
        self,
        skip: Annotated[int, Query(ge=0)] = 0,
        limit: Annotated[int, Query(ge=1, le=50)] = 10,
    ):
        self.skip = skip
        self.limit = limit


PageDep = Annotated[Pagination, Depends()]
