from datetime import datetime
from typing import Annotated, Literal

from pydantic import BaseModel, Field, field_validator
from sqlalchemy import CheckConstraint
from sqlmodel import Field as Ustun
from sqlmodel import SQLModel


# ---------- JADVALLAR ----------
class Product(SQLModel, table=True):
    __table_args__ = (CheckConstraint("stock >= 0"), CheckConstraint("price > 0"))
    id: int | None = Ustun(default=None, primary_key=True)
    name: str
    price: int
    stock: int = 0
    is_active: bool = True


class Order(SQLModel, table=True):
    id: int | None = Ustun(default=None, primary_key=True)
    token_hash: str
    customer_email: str = Ustun(index=True)
    status: str = "new"
    total: int
    created_at: datetime


class OrderItem(SQLModel, table=True):
    id: int | None = Ustun(default=None, primary_key=True)
    order_id: int = Ustun(foreign_key="order.id", index=True)
    product_id: int = Ustun(foreign_key="product.id")
    quantity: int
    unit_price: int


# ---------- SO'ROV VA JAVOB MODELLARI ----------
Nom = Annotated[str, Field(min_length=2, max_length=100)]
Narx = Annotated[int, Field(gt=0, le=1_000_000_000, description="so'mda")]
Son = Annotated[int, Field(ge=0, le=1_000_000)]


class ProductCreate(BaseModel):
    name: Nom
    price: Narx
    stock: Son = 0


class ProductUpdate(BaseModel):
    name: Nom | None = None
    price: Narx | None = None
    stock: Son | None = None
    is_active: bool | None = None

    @field_validator("*", mode="before")
    @classmethod
    def null_mumkin_emas(cls, v):
        if v is None:
            raise ValueError("null yuborib bo'lmaydi")
        return v


class ProductPublic(ProductCreate):
    id: int
    is_active: bool


class OrderItemIn(BaseModel):
    product_id: int
    quantity: int = Field(gt=0, le=100)


class OrderCreate(BaseModel):
    customer_email: str = Field(max_length=254, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    items: list[OrderItemIn] = Field(min_length=1, max_length=20)


class OrderItemPublic(BaseModel):
    product_id: int
    quantity: int
    unit_price: int


class OrderPublic(BaseModel):
    id: int
    customer_email: str
    status: Literal["new", "cancelled"]
    total: int
    created_at: datetime
    items: list[OrderItemPublic]


class OrderCreated(OrderPublic):
    token: str
