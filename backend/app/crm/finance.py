"""CRM 3-bosqich: davomatga qarab oylik hisoblash, to'lovlar, bekor qilish, qarzdorlar, kassa hisoboti.

Hisoblash qoidasi (2026-11-28 da kelishilgan va tasdiqlangan):
  oylik summa = (narx − chegirma) × qatnashgan darslar ÷ oyning darslari
  - qatnashgan: "keldi" va "kechikdi"; "kelmadi" va "sababli" uchun to'lanmaydi;
  - oyning darslari: guruh jadvalidagi kunlar + qo'shimcha darslar − bekor qilingan darslar;
  - narx — o'quvchi yozilgan paytdagi narx (Enrollment.monthly_price), chegirma — so'm/oy (va eski foizli chegirma);
  - joriy oy summasi darslar o'tgan sari oshib boradi; summa butun so'mga yaxlitlanadi.
Hisob saqlanmaydi — har safar davomatdan hisoblanadi; to'lovlar saqlanadi va hech qachon o'chirilmaydi.
Balans = to'langan − hisoblangan (manfiy bo'lsa — qarz).
"""
from datetime import date, timedelta
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from pydantic import BaseModel, Field
from sqlalchemy import func
from sqlmodel import col, select

from app.crm.attendance import scheduled_dates, today
from app.crm.audit import record
from app.crm.models import Attendance, Course, Enrollment, Group, LessonSession, Payment, StudentProfile
from app.crm.perms import Actor, require
from app.db import SessionDep
from app.deps import CurrentUser
from app.models import User
from app.security import now

router = APIRouter(prefix="/api/crm", tags=["CRM: to'lovlar"])
METHODS = {"cash": "Naqd", "card": "Karta", "click": "Click", "payme": "Payme"}
Accept = Annotated[Actor, Depends(require("payments.accept"))]
Storno = Annotated[Actor, Depends(require("payments.storno"))]
Debts = Annotated[Actor, Depends(require("debts.view"))]


def _months(start: date, end: date):
    y, m = start.year, start.month
    while (y, m) <= (end.year, end.month):
        first = date(y, m, 1)
        nxt = date(y + (m == 12), m % 12 + 1, 1)
        yield first, nxt - timedelta(days=1)
        y, m = nxt.year, nxt.month


def share(base: int, attended: int, planned: int) -> int:
    """base × attended / planned, butun so'mga (yarmi yuqoriga) yaxlitlangan."""
    if planned <= 0:
        return 0
    attended = min(attended, planned)
    return (2 * base * attended + planned) // (2 * planned)


async def billing(session, student_id: int) -> dict:
    t = today()
    rows = (await session.exec(
        select(Enrollment, Group, Course).join(Group, col(Group.id) == Enrollment.group_id)
        .join(Course, col(Course.id) == Group.course_id).where(Enrollment.student_id == student_id)
        .order_by(Enrollment.start_date))).all()
    lines = []
    for e, g, c in rows:
        price = e.monthly_price if e.monthly_price is not None else c.monthly_price
        base = max(0, (price * (100 - e.discount_percent) + 50) // 100 - e.discount_amount)
        last = min(e.end_date or t, t)
        if last < e.start_date:
            continue
        sessions = (await session.exec(select(LessonSession).where(
            LessonSession.group_id == g.id, LessonSession.date >= e.start_date.replace(day=1), LessonSession.date <= last))).all()
        by_date = {s.date: s for s in sessions}
        att = (await session.exec(select(LessonSession.date).join(Attendance, col(Attendance.session_id) == LessonSession.id)
                                  .where(LessonSession.group_id == g.id, Attendance.student_id == student_id,
                                         col(Attendance.status).in_(("present", "late"))))).all()
        attended_days = set(att)
        for m_start, m_end in _months(e.start_date, last):
            plan = set(scheduled_dates(g, m_start, m_end)) | {d for d, s in by_date.items() if m_start <= d <= m_end and s.status == "held"}
            plan -= {d for d, s in by_date.items() if m_start <= d <= m_end and s.status == "cancelled"}
            if not plan:
                continue
            came = sum(1 for d in attended_days if m_start <= d <= m_end and e.start_date <= d <= (e.end_date or t))
            amount = share(base, came, len(plan))
            lines.append({"month": m_start.strftime("%Y-%m"), "group": {"id": g.id, "name": g.name}, "enrollment_id": e.id,
                          "price": price, "discount": price - base, "base": base, "planned": len(plan), "attended": came,
                          "amount": amount, "current": m_start <= t <= m_end})
    pays = (await session.exec(select(Payment).where(Payment.student_id == student_id).order_by(col(Payment.paid_at).desc(), col(Payment.id).desc()))).all()
    charged = sum(x["amount"] for x in lines)
    paid = sum(p.amount for p in pays if p.voided_at is None)
    return {"lines": lines, "charged": charged, "paid": paid, "balance": paid - charged,
            "payments": [await _payment_out(session, p) for p in pays]}


async def _payment_out(session, p: Payment, student: StudentProfile | None = None) -> dict:
    who = await session.get(User, p.received_by)
    out = {"id": p.id, "student_id": p.student_id, "amount": p.amount, "method": p.method, "method_name": METHODS[p.method],
           "paid_at": p.paid_at.isoformat(), "note": p.note, "received_by": who.username if who else None,
           "voided": p.voided_at is not None, "void_reason": p.void_reason}
    if student:
        out["student"] = {"id": student.id, "full_name": student.full_name}
    return out


@router.get("/students/{student_id}/balance")
async def student_balance(student_id: int, session: SessionDep, actor: Annotated[Actor, Depends(require("crm.view"))]):
    if not (actor.can("payments.accept") or actor.can("debts.view")):
        raise HTTPException(status_code=403, detail="Bu amal uchun huquqingiz yo'q")
    if not await session.get(StudentProfile, student_id):
        raise HTTPException(status_code=404, detail="O'quvchi topilmadi")
    return await billing(session, student_id)


class PaymentIn(BaseModel):
    student_id: int
    amount: int = Field(gt=0, le=100_000_000)
    method: str = Field(pattern="^(cash|card|click|payme)$")
    paid_at: date
    note: str | None = Field(default=None, max_length=200)


@router.post("/payments", status_code=201)
async def create_payment(data: PaymentIn, request: Request, session: SessionDep, actor: Accept):
    s = await session.get(StudentProfile, data.student_id)
    if not s:
        raise HTTPException(status_code=404, detail="O'quvchi topilmadi")
    if data.paid_at > today():
        raise HTTPException(status_code=422, detail="To'lov sanasi kelajakda bo'lishi mumkin emas")
    if data.paid_at < today() - timedelta(days=31) and "admin" not in actor.roles:
        raise HTTPException(status_code=403, detail="Bir oydan eski to'lovni faqat direktor kirita oladi")
    p = Payment(**data.model_dump(), received_by=actor.user.id, created_at=now())
    session.add(p)
    await session.flush()
    record(session, actor.user.id, "payment.create", "payment", p.id,
           {"student": s.full_name, "student_id": s.id, "amount": p.amount, "method": p.method, "paid_at": str(p.paid_at)}, request)
    await session.commit()
    return {**await _payment_out(session, p, s), "balance": (await billing(session, s.id))["balance"]}


class VoidIn(BaseModel):
    reason: str = Field(min_length=3, max_length=200)


@router.post("/payments/{payment_id}/void")
async def void_payment(payment_id: int, data: VoidIn, request: Request, session: SessionDep, actor: Storno):
    p = await session.get(Payment, payment_id)
    if not p:
        raise HTTPException(status_code=404, detail="To'lov topilmadi")
    if p.voided_at is not None:
        raise HTTPException(status_code=409, detail="To'lov allaqachon bekor qilingan")
    p.voided_at, p.voided_by, p.void_reason = now(), actor.user.id, data.reason
    session.add(p)
    s = await session.get(StudentProfile, p.student_id)
    record(session, actor.user.id, "payment.void", "payment", p.id,
           {"student": s.full_name, "amount": p.amount, "method": p.method, "reason": data.reason}, request)
    await session.commit()
    return await _payment_out(session, p, s)


@router.get("/payments")
async def payments(session: SessionDep, _: Accept, date_from: date | None = Query(None, alias="from"),
                   date_to: date | None = Query(None, alias="to"), method: str = Query("", max_length=10),
                   student_id: int | None = None):
    """Kassa hisoboti: davrdagi to'lovlar va usul bo'yicha jamilar (bekor qilinganlar jamiga kirmaydi)."""
    t = today()
    date_from, date_to = date_from or t, date_to or t
    if date_to < date_from:
        raise HTTPException(status_code=422, detail="Davr noto'g'ri")
    stmt = (select(Payment, StudentProfile).join(StudentProfile, col(StudentProfile.id) == Payment.student_id)
            .where(Payment.paid_at >= date_from, Payment.paid_at <= date_to).order_by(col(Payment.paid_at).desc(), col(Payment.id).desc()))
    if method:
        stmt = stmt.where(Payment.method == method)
    if student_id:
        stmt = stmt.where(Payment.student_id == student_id)
    rows = (await session.exec(stmt)).all()
    items = [await _payment_out(session, p, s) for p, s in rows]
    by_method = {k: 0 for k in METHODS}
    for p, _ in rows:
        if p.voided_at is None:
            by_method[p.method] += p.amount
    return {"from": date_from.isoformat(), "to": date_to.isoformat(), "items": items,
            "total": sum(by_method.values()), "by_method": by_method, "count": sum(1 for p, _ in rows if p.voided_at is None)}


@router.get("/debtors")
async def debtors(session: SessionDep, _: Debts):
    """Qarzdorlar: balansi manfiy bo'lgan o'quvchilar (eng katta qarz birinchi)."""
    out = []
    for s in (await session.exec(select(StudentProfile).order_by(StudentProfile.full_name))).all():
        b = await billing(session, s.id)
        if b["balance"] < 0:
            last = next((p for p in b["payments"] if not p["voided"]), None)
            groups = sorted({ln["group"]["name"] for ln in b["lines"]})
            out.append({"student": {"id": s.id, "full_name": s.full_name, "phone": s.phone, "parent_phone": s.parent_phone,
                                    "status": s.status},
                        "debt": -b["balance"], "groups": groups, "last_payment": last})
    out.sort(key=lambda x: -x["debt"])
    return {"total": sum(x["debt"] for x in out), "items": out}


class DiscountIn(BaseModel):
    discount_amount: int = Field(ge=0, le=100_000_000)
    reason: str | None = Field(default=None, max_length=200)


@router.post("/enrollments/{enrollment_id}/discount")
async def set_discount(enrollment_id: int, data: DiscountIn, request: Request, session: SessionDep,
                       actor: Annotated[Actor, Depends(require("students.manage"))]):
    e = await session.get(Enrollment, enrollment_id)
    if not e:
        raise HTTPException(status_code=404, detail="A'zolik topilmadi")
    old = e.discount_amount
    if old == data.discount_amount:
        return {"id": e.id, "discount_amount": e.discount_amount}
    e.discount_amount = data.discount_amount
    session.add(e)
    s = await session.get(StudentProfile, e.student_id)
    record(session, actor.user.id, "discount.update", "student", s.id,
           {"student": s.full_name, "group_id": e.group_id, "oldin": old, "keyin": data.discount_amount, "reason": data.reason}, request)
    await session.commit()
    return {"id": e.id, "discount_amount": e.discount_amount}


@router.get("/my-balance")
async def my_balance(user: CurrentUser, session: SessionDep):
    """O'quvchining o'z hisobi (kabinet uchun)."""
    s = (await session.exec(select(StudentProfile).where(StudentProfile.user_id == user.id))).first()
    if not s:
        return None
    b = await billing(session, s.id)
    b["payments"] = [{k: p[k] for k in ("amount", "method_name", "paid_at", "voided")} for p in b["payments"]]
    return b


@router.get("/finance/summary")
async def finance_summary(session: SessionDep, _: Debts):
    """Bosh panel uchun: bugungi tushum va jami qarz."""
    t = today()
    paid_today = (await session.exec(select(func.coalesce(func.sum(Payment.amount), 0))
                                     .where(Payment.paid_at == t, col(Payment.voided_at).is_(None)))).one()
    month_start = t.replace(day=1)
    paid_month = (await session.exec(select(func.coalesce(func.sum(Payment.amount), 0))
                                     .where(Payment.paid_at >= month_start, Payment.paid_at <= t, col(Payment.voided_at).is_(None)))).one()
    d = await debtors(session, _)
    return {"today": int(paid_today), "month": int(paid_month), "debt_total": d["total"], "debtors": len(d["items"])}
