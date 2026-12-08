"""CRM 5-bosqich: o'qituvchi maoshi — tushumdan foiz.

Qoida (2026-12-08 tasdiqlangan):
- maosh = o'qituvchi guruhlariga tushgan tushum × foiz;
- "tushum" — haqiqatan to'langan pul (hisoblangan emas): o'quvchi to'lamasa, o'qituvchiga ham tushmaydi;
- to'lov guruhga emas, o'quvchiga bog'langan, shuning uchun har o'quvchining to'lovlari
  ENG ESKI qarzdan boshlab (FIFO) oylik hisoblariga taqsimlanadi (finance.billing() oyma-oy, guruhma-guruh
  hisoblaydi). Taqsimdan o'qituvchi guruhiga, o'sha oyga tushgan ulush — maosh bazasi.
- foiz tarix bilan saqlanadi (SalaryRate): o'zgarsa, eski oylar o'zgarmaydi;
- maosh butun so'mga yaxlitlanadi (yarmi yuqoriga). To'langani SalaryPayout da (o'chirilmaydi).
"""
from calendar import monthrange
from collections import defaultdict
from datetime import date
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from pydantic import BaseModel, Field
from sqlmodel import col, select

from app.crm.attendance import today
from app.crm.audit import record
from app.crm.finance import billing
from app.crm.models import Group, SalaryPayout, SalaryRate, StudentProfile, UserRole
from app.crm.perms import Actor, require
from app.db import SessionDep
from app.deps import CurrentUser
from app.models import User
from app.security import now

router = APIRouter(prefix="/api/crm", tags=["CRM: maosh"])
ViewAll = Annotated[Actor, Depends(require("salary.view_all"))]
Pay = Annotated[Actor, Depends(require("salary.pay"))]


def _month_bounds(month: str) -> tuple[date, date]:
    try:
        y, m = (int(x) for x in month.split("-"))
        return date(y, m, 1), date(y, m, monthrange(y, m)[1])
    except (ValueError, TypeError):
        raise HTTPException(status_code=422, detail="Oy YYYY-MM shaklida bo'lsin")


def _allocate(b: dict) -> list[tuple[str, int, int]]:
    """Bitta o'quvchi: to'langan pulni oylik hisoblarga FIFO taqsimlaydi.
    Qaytaradi: (oy "YYYY-MM", guruh_id, shu oy-guruhga tushgan summa)."""
    lines = sorted(b["lines"], key=lambda ln: (ln["month"], ln["group"]["id"]))
    pool = b["paid"]  # bekor qilinganlar kirmaydi (billing shunday hisoblaydi)
    out: list[tuple[str, int, int]] = []
    for ln in lines:
        if pool <= 0:
            break
        take = min(pool, ln["amount"])
        if take > 0:
            out.append((ln["month"], ln["group"]["id"], take))
            pool -= take
    return out


async def revenue_by_group(session, month: str) -> dict[int, int]:
    """Shu oyda har guruhga tushgan tushum (hamma o'quvchining to'lovlari taqsimidan)."""
    rev: dict[int, int] = defaultdict(int)
    student_ids = (await session.exec(select(StudentProfile.id))).all()
    for sid in student_ids:
        b = await billing(session, sid)
        for m, gid, take in _allocate(b):
            if m == month:
                rev[gid] += take
    return rev


async def _teacher_groups(session) -> dict[int, list[Group]]:
    """teacher_id -> uning guruhlari."""
    out: dict[int, list[Group]] = defaultdict(list)
    for g in (await session.exec(select(Group))).all():
        out[g.teacher_id].append(g)
    return out


async def rate_percent(session, teacher_id: int, upto: date) -> int:
    """`upto` sanasida amal qilayotgan foiz (effective_from <= upto; eng so'nggisi). Yo'q bo'lsa 0."""
    row = (await session.exec(
        select(SalaryRate).where(SalaryRate.teacher_id == teacher_id, SalaryRate.effective_from <= upto)
        .order_by(col(SalaryRate.effective_from).desc(), col(SalaryRate.id).desc()).limit(1))).first()
    return row.percent if row else 0


def _salary(revenue: int, percent: int) -> int:
    """revenue × percent%, butun so'mga (yarmi yuqoriga)."""
    return (revenue * percent + 50) // 100


async def _teachers(session) -> list[User]:
    return (await session.exec(
        select(User).join(UserRole, col(UserRole.user_id) == User.id)
        .where(UserRole.role == "teacher").order_by(User.username))).all()


async def _payouts(session, month: str) -> dict[int, SalaryPayout]:
    rows = (await session.exec(select(SalaryPayout).where(SalaryPayout.month == month))).all()
    return {p.teacher_id: p for p in rows}


def _payout_out(p: SalaryPayout | None) -> dict | None:
    if not p:
        return None
    return {"amount": p.amount, "paid_at": p.paid_at.isoformat(), "note": p.note}


@router.get("/salary")
async def salary_list(session: SessionDep, _: ViewAll, month: str = Query(..., max_length=7)):
    """Direktor paneli: shu oyda har o'qituvchining tushumi, foizi, maoshi va to'langani."""
    _, end = _month_bounds(month)
    rev = await revenue_by_group(session, month)
    tgroups = await _teacher_groups(session)
    payouts = await _payouts(session, month)
    items = []
    for u in await _teachers(session):
        groups = tgroups.get(u.id, [])
        revenue = sum(rev.get(g.id, 0) for g in groups)
        percent = await rate_percent(session, u.id, end)
        items.append({"teacher": {"id": u.id, "username": u.username}, "percent": percent,
                      "revenue": revenue, "salary": _salary(revenue, percent),
                      "payout": _payout_out(payouts.get(u.id))})
    items.sort(key=lambda x: -x["salary"])
    return {"month": month, "items": items,
            "total_revenue": sum(x["revenue"] for x in items),
            "total_salary": sum(x["salary"] for x in items),
            "total_paid": sum(p.amount for p in payouts.values())}


async def _own_salary(session, teacher_id: int, month: str) -> dict:
    start, end = _month_bounds(month)
    rev = await revenue_by_group(session, month)
    groups = (await session.exec(select(Group).where(Group.teacher_id == teacher_id).order_by(Group.name))).all()
    lines = [{"group": {"id": g.id, "name": g.name}, "revenue": rev.get(g.id, 0)} for g in groups]
    revenue = sum(ln["revenue"] for ln in lines)
    percent = await rate_percent(session, teacher_id, end)
    payout = (await session.exec(select(SalaryPayout).where(
        SalaryPayout.teacher_id == teacher_id, SalaryPayout.month == month))).first()
    return {"month": month, "percent": percent, "revenue": revenue, "salary": _salary(revenue, percent),
            "groups": [ln for ln in lines if ln["revenue"] > 0], "payout": _payout_out(payout)}


@router.get("/salary/my")
async def my_salary(user: CurrentUser, session: SessionDep,
                    actor: Annotated[Actor, Depends(require("salary.view_own"))],
                    month: str = Query(..., max_length=7)):
    """O'qituvchining o'z maoshi (qaysi guruhdan qancha)."""
    return await _own_salary(session, user.id, month)


async def _check_teacher(session, teacher_id: int) -> User:
    u = await session.get(User, teacher_id)
    is_teacher = (await session.exec(select(UserRole).where(
        UserRole.user_id == teacher_id, UserRole.role == "teacher"))).first()
    if not u or not is_teacher:
        raise HTTPException(status_code=404, detail="O'qituvchi topilmadi")
    return u


class RateIn(BaseModel):
    percent: int = Field(ge=0, le=100)
    effective_from: date | None = None


@router.put("/teachers/{teacher_id}/salary-rate")
async def set_rate(teacher_id: int, data: RateIn, request: Request, session: SessionDep, actor: Pay):
    u = await _check_teacher(session, teacher_id)
    eff = data.effective_from or today()
    current = await rate_percent(session, teacher_id, today())
    session.add(SalaryRate(teacher_id=teacher_id, percent=data.percent, effective_from=eff,
                           created_by=actor.user.id, created_at=now()))
    record(session, actor.user.id, "salary.rate", "user", teacher_id,
           {"teacher": u.username, "oldin": current, "keyin": data.percent, "from": str(eff)}, request)
    await session.commit()
    return {"teacher_id": teacher_id, "percent": data.percent, "effective_from": eff.isoformat()}


class PayoutIn(BaseModel):
    teacher_id: int
    month: str = Field(max_length=7)
    amount: int = Field(gt=0, le=1_000_000_000)
    paid_at: date
    note: str | None = Field(default=None, max_length=200)


@router.post("/salary/payout", status_code=201)
async def mark_paid(data: PayoutIn, request: Request, session: SessionDep, actor: Pay):
    u = await _check_teacher(session, data.teacher_id)
    _month_bounds(data.month)  # oy formatini tekshiradi
    if data.paid_at > today():
        raise HTTPException(status_code=422, detail="To'lov sanasi kelajakda bo'lishi mumkin emas")
    exists = (await session.exec(select(SalaryPayout).where(
        SalaryPayout.teacher_id == data.teacher_id, SalaryPayout.month == data.month))).first()
    if exists:
        raise HTTPException(status_code=409, detail="Bu oy uchun maosh allaqachon belgilangan")
    p = SalaryPayout(**data.model_dump(), paid_by=actor.user.id, created_at=now())
    session.add(p)
    record(session, actor.user.id, "salary.payout", "user", data.teacher_id,
           {"teacher": u.username, "month": data.month, "amount": data.amount}, request)
    await session.commit()
    return {"teacher_id": data.teacher_id, "month": data.month, "amount": data.amount, "paid_at": data.paid_at.isoformat()}
