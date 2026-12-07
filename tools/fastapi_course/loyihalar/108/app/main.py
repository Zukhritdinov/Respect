from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlmodel import SQLModel

from app.database import engine
from app.routers import orders, products


@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield


app = FastAPI(title="Do'kon API", version="4.0.0", lifespan=lifespan)
app.include_router(products.router)
app.include_router(orders.router)
