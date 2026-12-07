from collections import Counter
from datetime import datetime, timezone
from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Query, status
from sqlmodel import select, update
from sqlmodel.ext.asyncio.session import AsyncSession

from app.db import SessionDep
from app.deps import CurrentUser, Staff
from app.live import manager
from app.models import Order, OrderCreate, OrderItem, OrderPublic, Product

router = APIRouter(prefix="/orders", tags=["Buyurtmalar"])


async def to_public(session: AsyncSession, orders: list[Order]) -> list[OrderPublic]:
    qatorlar: dict[int, list] = {o.id: [] for o in orders}
    stmt = select(OrderItem).where(OrderItem.order_id.in_(list(qatorlar))).order_by(OrderItem.id)
    for item in await session.exec(stmt):
        qatorlar[item.order_id].append(item.model_dump())
    return [OrderPublic(**o.model_dump(), items=qatorlar[o.id]) for o in orders]


async def get_visible_order(order_id: int, user: CurrentUser, session: SessionDep) -> Order:
    order = await session.get(Order, order_id)
    if order is None or (order.user_id != user.id and user.role == "customer"):
        raise HTTPException(status_code=404, detail="Buyurtma topilmadi")
    return order


VisibleOrder = Annotated[Order, Depends(get_visible_order)]


@router.post("", response_model=OrderPublic, status_code=status.HTTP_201_CREATED)
async def create_order(data: OrderCreate, user: CurrentUser, session: SessionDep, background: BackgroundTasks):
    kerak: Counter[int] = Counter()
    for item in data.items:
        kerak[item.product_id] += item.quantity

    order = Order(user_id=user.id, total=0, created_at=datetime.now(timezone.utc))
    session.add(order)
    await session.flush()
    for pid, soni in sorted(kerak.items()):
        r = await session.exec(
            update(Product)
            .where(Product.id == pid, Product.is_active, Product.stock >= soni)
            .values(stock=Product.stock - soni)
        )
        product = await session.get(Product, pid, populate_existing=True)
        if r.rowcount == 0:
            if product is None or not product.is_active:
                raise HTTPException(status_code=404, detail=f"Mahsulot topilmadi: {pid}")
            raise HTTPException(status_code=409, detail=f"'{product.name}' yetarli emas")
        order.total += product.price * soni
        session.add(OrderItem(order_id=order.id, product_id=pid, quantity=soni, unit_price=product.price))
    await session.commit()
    background.add_task(manager.broadcast, {"event": "order_created", "order_id": order.id, "total": order.total})
    return (await to_public(session, [order]))[0]


@router.get("", response_model=list[OrderPublic])
async def list_orders(
    staff: Staff,
    session: SessionDep,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=50)] = 20,
):
    stmt = select(Order).order_by(Order.id.desc()).offset(skip).limit(limit)
    return await to_public(session, (await session.exec(stmt)).all())


@router.get("/my", response_model=list[OrderPublic])
async def my_orders(user: CurrentUser, session: SessionDep):
    stmt = select(Order).where(Order.user_id == user.id).order_by(Order.id.desc()).limit(50)
    return await to_public(session, (await session.exec(stmt)).all())


@router.get("/{order_id}", response_model=OrderPublic)
async def read_order(order: VisibleOrder, session: SessionDep):
    return (await to_public(session, [order]))[0]


@router.post("/{order_id}/cancel", response_model=OrderPublic)
async def cancel_order(order: VisibleOrder, session: SessionDep):
    r = await session.exec(update(Order).where(Order.id == order.id, Order.status == "new").values(status="cancelled"))
    if r.rowcount == 0:
        raise HTTPException(status_code=409, detail="Faqat yangi buyurtmani bekor qilish mumkin")
    qatorlar = select(OrderItem).where(OrderItem.order_id == order.id).order_by(OrderItem.product_id)
    for item in (await session.exec(qatorlar)).all():
        await session.exec(
            update(Product).where(Product.id == item.product_id).values(stock=Product.stock + item.quantity)
        )
    await session.commit()
    await session.refresh(order)
    return (await to_public(session, [order]))[0]
