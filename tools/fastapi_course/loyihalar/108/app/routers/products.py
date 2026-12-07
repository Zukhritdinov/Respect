from typing import Annotated

from fastapi import APIRouter, HTTPException, Query, status
from sqlmodel import Session, select

from app.database import SessionDep
from app.deps import AdminDep, PageDep
from app.models import Product, ProductCreate, ProductPublic, ProductUpdate

router = APIRouter(prefix="/products", tags=["Mahsulotlar"])


def get_or_404(session: Session, product_id: int) -> Product:
    product = session.get(Product, product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Mahsulot topilmadi")
    return product


def saqla(session: Session, product: Product) -> Product:
    session.add(product)
    session.commit()
    session.refresh(product)
    return product


@router.get("", response_model=list[ProductPublic])
def list_products(
    session: SessionDep,
    page: PageDep,
    q: Annotated[str | None, Query(min_length=2, max_length=50)] = None,
    max_price: Annotated[int | None, Query(gt=0)] = None,
    in_stock: bool = False,
):
    stmt = select(Product).where(Product.is_active)
    if q:
        stmt = stmt.where(Product.name.icontains(q, autoescape=True))
    if max_price is not None:
        stmt = stmt.where(Product.price <= max_price)
    if in_stock:
        stmt = stmt.where(Product.stock > 0)
    return session.exec(stmt.order_by(Product.id).offset(page.skip).limit(page.limit)).all()


@router.get("/{product_id}", response_model=ProductPublic)
def read_product(product_id: int, session: SessionDep):
    product = get_or_404(session, product_id)
    if not product.is_active:
        raise HTTPException(status_code=404, detail="Mahsulot topilmadi")
    return product


@router.post("", response_model=ProductPublic, status_code=status.HTTP_201_CREATED, dependencies=[AdminDep])
def create_product(data: ProductCreate, session: SessionDep):
    return saqla(session, Product(**data.model_dump()))


@router.patch("/{product_id}", response_model=ProductPublic, dependencies=[AdminDep])
def update_product(product_id: int, data: ProductUpdate, session: SessionDep):
    product = get_or_404(session, product_id)
    product.sqlmodel_update(data.model_dump(exclude_unset=True))
    return saqla(session, product)


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[AdminDep])
def archive_product(product_id: int, session: SessionDep):
    product = get_or_404(session, product_id)
    product.is_active = False
    saqla(session, product)
