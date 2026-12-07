from typing import Annotated

from fastapi import APIRouter, HTTPException, Query, status
from sqlmodel import select

from app.db import SessionDep
from app.deps import Staff
from app.models import Product, ProductCreate, ProductUpdate

router = APIRouter(prefix="/products", tags=["Mahsulotlar"])


@router.get("", response_model=list[Product])
async def list_products(
    session: SessionDep,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=50)] = 10,
):
    stmt = select(Product).where(Product.is_active).order_by(Product.id)
    return (await session.exec(stmt.offset(skip).limit(limit))).all()


@router.post("", response_model=Product, status_code=status.HTTP_201_CREATED)
async def create_product(data: ProductCreate, staff: Staff, session: SessionDep):
    product = Product(**data.model_dump())
    session.add(product)
    await session.commit()
    return product


@router.patch("/{product_id}", response_model=Product)
async def update_product(product_id: int, data: ProductUpdate, staff: Staff, session: SessionDep):
    product = await session.get(Product, product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Mahsulot topilmadi")
    product.sqlmodel_update(data.model_dump(exclude_unset=True))
    session.add(product)
    await session.commit()
    return product
