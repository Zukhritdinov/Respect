from datetime import datetime
from typing import Annotated, Literal

from pydantic import BaseModel, Field, StringConstraints, field_validator
from sqlalchemy import CheckConstraint
from sqlmodel import Field as Ustun
from sqlmodel import SQLModel

Rol = Literal["customer", "manager", "admin"]


# ---------- JADVALLAR ----------
class User(SQLModel, table=True):
    id: int | None = Ustun(default=None, primary_key=True)
    username: str = Ustun(unique=True, index=True)
    hashed_password: str
    role: str = "customer"


class Product(SQLModel, table=True):
    __table_args__ = (CheckConstraint("stock >= 0", name="ombor_manfiy_emas"),)
    id: int | None = Ustun(default=None, primary_key=True)
    name: str
    price: int
    stock: int = 0
    is_active: bool = True
    description: str | None = None


class Order(SQLModel, table=True):
    id: int | None = Ustun(default=None, primary_key=True)
    user_id: int = Ustun(foreign_key="user.id", index=True)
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
class UserCreate(BaseModel):
    username: Annotated[str, StringConstraints(min_length=3, max_length=30, pattern=r"^[a-zA-Z0-9_]+$", to_lower=True)]
    password: str = Field(min_length=8, max_length=100)


class UserPublic(BaseModel):
    id: int
    username: str
    role: Rol


class RoleUpdate(BaseModel):
    role: Rol


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class ProductCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    price: int = Field(gt=0, le=1_000_000_000)
    stock: int = Field(default=0, ge=0, le=1_000_000)
    description: str | None = Field(default=None, max_length=500)


class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    price: int | None = Field(default=None, gt=0, le=1_000_000_000)
    stock: int | None = Field(default=None, ge=0, le=1_000_000)
    is_active: bool | None = None
    description: str | None = Field(default=None, max_length=500)

    @field_validator("name", "price", "stock", "is_active", mode="before")
    @classmethod
    def null_mumkin_emas(cls, v):
        if v is None:
            raise ValueError("null yuborib bo'lmaydi")
        return v


class OrderItemIn(BaseModel):
    product_id: int
    quantity: int = Field(gt=0, le=100)


class OrderCreate(BaseModel):
    items: list[OrderItemIn] = Field(min_length=1, max_length=20)


class OrderItemPublic(BaseModel):
    product_id: int
    quantity: int
    unit_price: int


class OrderPublic(BaseModel):
    id: int
    user_id: int
    status: str
    total: int
    created_at: datetime
    items: list[OrderItemPublic]
