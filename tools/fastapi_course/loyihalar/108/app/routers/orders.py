import hashlib
import secrets
from collections import Counter
from datetime import datetime, timezone
from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Depends, Header, HTTPException, Query, status
from sqlmodel import Session, select, update

from app.database import SessionDep
from app.deps import AdminDep, PageDep
from app.models import Order, OrderCreate, OrderCreated, OrderItem, OrderPublic, Product
from app.notifications import notify_order

router = APIRouter(prefix="/orders", tags=["Buyurtmalar"])


def xesh(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def to_public(session: Session, orders: list[Order]) -> list[OrderPublic]:
    qatorlar: dict[int, list] = {o.id: [] for o in orders}
    stmt = select(OrderItem).where(OrderItem.order_id.in_(list(qatorlar))).order_by(OrderItem.id)
    for item in session.exec(stmt):
        qatorlar[item.order_id].append(item.model_dump())
    return [OrderPublic(**o.model_dump(), items=qatorlar[o.id]) for o in orders]


def get_own_order(order_id: int, session: SessionDep, x_order_token: Annotated[str, Header()] = "") -> Order:
    order = session.get(Order, order_id)
    if order is None or not secrets.compare_digest(order.token_hash, xesh(x_order_token)):
        raise HTTPException(status_code=404, detail="Buyurtma topilmadi")
    return order


OwnOrder = Annotated[Order, Depends(get_own_order)]


@router.post("", response_model=OrderCreated, status_code=status.HTTP_201_CREATED)
def create_order(data: OrderCreate, session: SessionDep, background: BackgroundTasks):
    kerak: Counter[int] = Counter()
    for item in data.items:
        kerak[item.product_id] += item.quantity

    token = secrets.token_urlsafe(24)
    hozir = datetime.now(timezone.utc)
    order = Order(token_hash=xesh(token), customer_email=data.customer_email, total=0, created_at=hozir)
    session.add(order)
    session.flush()
    for pid, soni in sorted(kerak.items()):
        r = session.exec(
            update(Product)
            .where(Product.id == pid, Product.is_active, Product.stock >= soni)
            .values(stock=Product.stock - soni)
        )
        product = session.get(Product, pid, populate_existing=True)
        if r.rowcount == 0:
            if product is None or not product.is_active:
                raise HTTPException(status_code=404, detail=f"Mahsulot topilmadi: {pid}")
            raise HTTPException(status_code=409, detail=f"'{product.name}' yetarli emas")
        order.total += product.price * soni
        session.add(OrderItem(order_id=order.id, product_id=pid, quantity=soni, unit_price=product.price))
    session.commit()

    session.refresh(order)
    background.add_task(notify_order, order.customer_email, order.id, order.total)
    return OrderCreated(**to_public(session, [order])[0].model_dump(), token=token)


@router.get("", response_model=list[OrderPublic], dependencies=[AdminDep])
def list_orders(session: SessionDep, page: PageDep, email: Annotated[str | None, Query(max_length=254)] = None):
    stmt = select(Order).order_by(Order.id.desc())
    if email:
        stmt = stmt.where(Order.customer_email == email)
    return to_public(session, session.exec(stmt.offset(page.skip).limit(page.limit)).all())


@router.get("/{order_id}", response_model=OrderPublic)
def read_order(order: OwnOrder, session: SessionDep):
    return to_public(session, [order])[0]


@router.post("/{order_id}/cancel", response_model=OrderPublic)
def cancel_order(order: OwnOrder, session: SessionDep):
    r = session.exec(update(Order).where(Order.id == order.id, Order.status == "new").values(status="cancelled"))
    if r.rowcount == 0:
        raise HTTPException(status_code=409, detail="Faqat yangi buyurtmani bekor qilish mumkin")
    qatorlar = select(OrderItem).where(OrderItem.order_id == order.id).order_by(OrderItem.product_id)
    for item in session.exec(qatorlar).all():
        session.exec(update(Product).where(Product.id == item.product_id).values(stock=Product.stock + item.quantity))
    session.commit()
    session.refresh(order)
    return to_public(session, [order])[0]
