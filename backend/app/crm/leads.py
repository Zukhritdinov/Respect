"""CRM 4-bosqich: arizalar (lidlar).

- Saytdagi «Ariza qoldirish» formasi: ism, telefon, kurs (kirishsiz). Spamga qarshi: IP bo'yicha chegara va
  yashirin "website" maydoni (odam uni ko'rmaydi, bot to'ldiradi). Bir telefondan 7 kun ichida ochiq ariza bo'lsa,
  yangisi ochilmaydi — eskisiga "qayta ariza" izohi yoziladi.
- Holatlar: new → contacted → student | rejected. «O'quvchi bo'ldi» faqat aylantirish orqali (profil ochiladi).
- Har o'zgarish jurnalga yoziladi; jurnalga telefon raqami yozilmaydi.
"""
from datetime import timedelta
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from pydantic import BaseModel, Field, field_validator
from sqlalchemy import func
from sqlmodel import col, select

from app.crm.audit import record
from app.crm.edu import PHONE, default_branch
from app.crm.models import Lead, LeadNote, StudentProfile
from app.crm.perms import Actor, require
from app.db import SessionDep
from app.models import User
from app.ratelimit import rate_limit
from app.security import now

router = APIRouter(tags=["CRM: arizalar"])
LeadsManage = Annotated[Actor, Depends(require("leads.manage"))]
STATUS_NAMES = {"new": "Yangi", "contacted": "Bog'lanildi", "student": "O'quvchi bo'ldi", "rejected": "Rad etdi"}
OPEN = ("new", "contacted")
DUP_DAYS = 7


def _clean(v: str) -> str:
    return " ".join(v.split())


class LeadIn(BaseModel):
    full_name: str = Field(min_length=2, max_length=120)
    phone: str = Field(pattern=PHONE)
    course: str | None = Field(default=None, max_length=80)

    @field_validator("full_name", "course")
    @classmethod
    def _space(cls, v):
        return _clean(v) if isinstance(v, str) else v


class PublicLeadIn(LeadIn):
    website: str | None = Field(default=None, max_length=200)  # yashirin maydon (bot tuzog'i)


def _digits(phone: str) -> str:
    return "".join(ch for ch in phone if ch.isdigit())


async def _find_open_duplicate(session, phone: str) -> Lead | None:
    since = now() - timedelta(days=DUP_DAYS)
    rows = (await session.exec(select(Lead).where(col(Lead.status).in_(OPEN), Lead.created_at >= since))).all()
    d = _digits(phone)
    return next((x for x in rows if _digits(x.phone)[-9:] == d[-9:]), None)


# ---------------------------------------------------------------- sayt formasi (ochiq)
@router.post("/api/leads", status_code=201, dependencies=[Depends(rate_limit("lead", 5, 3600))])
async def public_lead(data: PublicLeadIn, session: SessionDep):
    if data.website:  # bot: javob odatdagidek, lekin hech narsa saqlanmaydi
        return {"ok": True}
    t = now()
    dup = await _find_open_duplicate(session, data.phone)
    if dup:
        session.add(LeadNote(lead_id=dup.id, text=f"Saytdan qayta ariza{(': ' + data.course) if data.course else ''}", created_at=t))
        dup.updated_at = t
        session.add(dup)
        await session.commit()
        return {"ok": True}
    b = await default_branch(session)
    lead = Lead(branch_id=b.id, full_name=data.full_name, phone=data.phone.strip(), course=data.course, source="site",
                created_at=t, updated_at=t)
    session.add(lead)
    await session.flush()
    record(session, None, "lead.create", "lead", lead.id, {"source": "site", "course": lead.course})
    await session.commit()
    return {"ok": True}


# ---------------------------------------------------------------- CRM
async def _lead_out(session, x: Lead, with_notes: bool = False) -> dict:
    out = {"id": x.id, "full_name": x.full_name, "phone": x.phone, "course": x.course, "source": x.source, "status": x.status,
           "reject_reason": x.reject_reason, "student_id": x.student_id, "created_at": x.created_at.isoformat(),
           "updated_at": x.updated_at.isoformat()}
    if with_notes:
        rows = (await session.exec(select(LeadNote, User).join(User, col(User.id) == LeadNote.author_id, isouter=True)
                                   .where(LeadNote.lead_id == x.id).order_by(col(LeadNote.id).desc()))).all()
        out["notes"] = [{"id": n.id, "text": n.text, "created_at": n.created_at.isoformat(), "author": u.username if u else None}
                        for n, u in rows]
    return out


async def _get(session, lead_id: int) -> Lead:
    x = await session.get(Lead, lead_id)
    if not x:
        raise HTTPException(status_code=404, detail="Ariza topilmadi")
    return x


@router.get("/api/crm/leads/summary")
async def summary(session: SessionDep, _: LeadsManage):
    counts = dict((await session.exec(select(Lead.status, func.count()).group_by(Lead.status))).all())
    return {s: counts.get(s, 0) for s in STATUS_NAMES}


@router.get("/api/crm/leads")
async def leads(session: SessionDep, _: LeadsManage, status: str = Query("", max_length=10), q: str = Query("", max_length=60),
                offset: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=200)):
    stmt = select(Lead).order_by(col(Lead.created_at).desc())
    if status:
        stmt = stmt.where(Lead.status == status)
    if q:
        stmt = stmt.where(func.lower(Lead.full_name).like(f"%{q.lower()}%") | col(Lead.phone).like(f"%{q}%"))
    total = (await session.exec(select(func.count()).select_from(stmt.subquery()))).one()
    rows = (await session.exec(stmt.offset(offset).limit(limit))).all()
    return {"total": total, "items": [await _lead_out(session, x) for x in rows]}


@router.post("/api/crm/leads", status_code=201)
async def create_lead(data: LeadIn, request: Request, session: SessionDep, actor: LeadsManage):
    t = now()
    b = await default_branch(session)
    x = Lead(branch_id=b.id, source="manual", created_at=t, updated_at=t, **data.model_dump())
    session.add(x)
    await session.flush()
    record(session, actor.user.id, "lead.create", "lead", x.id, {"source": "manual", "course": x.course}, request)
    await session.commit()
    return await _lead_out(session, x, True)


@router.get("/api/crm/leads/{lead_id}")
async def lead_detail(lead_id: int, session: SessionDep, _: LeadsManage):
    return await _lead_out(session, await _get(session, lead_id), True)


class LeadPatch(BaseModel):
    full_name: str | None = Field(default=None, min_length=2, max_length=120)
    phone: str | None = Field(default=None, pattern=PHONE)
    course: str | None = Field(default=None, max_length=80)
    status: str | None = Field(default=None, pattern="^(new|contacted|rejected)$")
    reject_reason: str | None = Field(default=None, max_length=200)


@router.patch("/api/crm/leads/{lead_id}")
async def update_lead(lead_id: int, data: LeadPatch, request: Request, session: SessionDep, actor: LeadsManage):
    x = await _get(session, lead_id)
    if x.status == "student":
        raise HTTPException(status_code=409, detail="Bu ariza allaqachon o'quvchiga aylantirilgan")
    patch = data.model_dump(exclude_unset=True)
    diff: dict = {}
    for k in ("full_name", "phone", "course"):
        if k in patch and patch[k] is not None and patch[k] != getattr(x, k):
            diff[k] = "…" if k == "phone" else [getattr(x, k), patch[k]]
            setattr(x, k, _clean(patch[k]) if k != "phone" else patch[k].strip())
    new_status = patch.get("status")
    if new_status and new_status != x.status:
        reason = (patch.get("reject_reason") or "").strip()
        if new_status == "rejected" and not reason:
            raise HTTPException(status_code=422, detail="Rad etish sababini yozing")
        session.add(LeadNote(lead_id=x.id, author_id=actor.user.id, created_at=now(),
                             text=f"Holat: {STATUS_NAMES[x.status]} → {STATUS_NAMES[new_status]}" + (f" ({reason})" if reason else "")))
        diff["status"] = [x.status, new_status]
        x.status = new_status
        x.reject_reason = reason if new_status == "rejected" else None
    if diff:
        x.updated_at = now()
        session.add(x)
        record(session, actor.user.id, "lead.update", "lead", x.id, diff, request)
        await session.commit()
    return await _lead_out(session, x, True)


class NoteIn(BaseModel):
    text: str = Field(min_length=1, max_length=500)


@router.post("/api/crm/leads/{lead_id}/notes", status_code=201)
async def add_note(lead_id: int, data: NoteIn, session: SessionDep, actor: LeadsManage):
    x = await _get(session, lead_id)
    text = data.text.strip()
    if not text:
        raise HTTPException(status_code=422, detail="Izoh bo'sh")
    session.add(LeadNote(lead_id=x.id, author_id=actor.user.id, text=text, created_at=now()))
    x.updated_at = now()
    session.add(x)
    await session.commit()
    return await _lead_out(session, x, True)


@router.post("/api/crm/leads/{lead_id}/convert", status_code=201)
async def convert(lead_id: int, request: Request, session: SessionDep, actor: LeadsManage):
    """Arizani o'quvchiga aylantiradi: o'quvchi profili ochiladi, ariza «O'quvchi bo'ldi» holatiga o'tadi."""
    x = await _get(session, lead_id)
    if x.status == "student":
        raise HTTPException(status_code=409, detail="Bu ariza allaqachon o'quvchiga aylantirilgan")
    if len(x.full_name) < 3:
        raise HTTPException(status_code=422, detail="O'quvchi profili uchun to'liq ism kerak (kamida 3 harf)")
    t = now()
    s = StudentProfile(branch_id=x.branch_id, full_name=x.full_name, phone=x.phone, created_at=t,
                       note=f"Arizadan (#{x.id}){': ' + x.course if x.course else ''}")
    session.add(s)
    await session.flush()
    session.add(LeadNote(lead_id=x.id, author_id=actor.user.id, created_at=t,
                         text=f"Holat: {STATUS_NAMES[x.status]} → {STATUS_NAMES['student']}"))
    old = x.status
    x.status, x.student_id, x.reject_reason, x.updated_at = "student", s.id, None, t
    session.add(x)
    record(session, actor.user.id, "lead.convert", "lead", x.id, {"status": [old, "student"], "student_id": s.id}, request)
    record(session, actor.user.id, "student.create", "student", s.id, {"full_name": s.full_name, "lead_id": x.id}, request)
    await session.commit()
    return {"lead": await _lead_out(session, x, True), "student_id": s.id}
