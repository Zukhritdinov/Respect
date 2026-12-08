"""CRM 6-bosqich (6A): ota-ona kabineti.

- Menejer o'quvchi sahifasida ota-onaning akkauntini farzandga biriktiradi (ParentLink).
  Biriktirilganda o'sha akkauntga "parent" roli beriladi (bo'lmasa).
- Ota-ona kabinetida (saytdagi /kabinet) faqat O'Z farzandlarining ma'lumotini ko'radi:
  davomat, baho, to'lov va qarz. Egalik har so'rovda ParentLink orqali tekshiriladi.
"""
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import BaseModel, Field
from sqlalchemy import func, or_
from sqlmodel import col, delete, select

from app.crm.attendance import attendance_summary
from app.crm.audit import record
from app.crm.edu import student_groups
from app.crm.finance import billing
from app.crm.models import ParentLink, StudentProfile, UserRole
from app.crm.perms import Actor, require
from app.db import SessionDep
from app.deps import CurrentUser
from app.models import User
from app.security import now

router = APIRouter(prefix="/api/crm", tags=["CRM: ota-ona"])
Manage = Annotated[Actor, Depends(require("students.manage"))]


def _parent_out(u: User) -> dict:
    return {"id": u.id, "username": u.username, "email": u.email}


async def _get_student(session, student_id: int) -> StudentProfile:
    s = await session.get(StudentProfile, student_id)
    if not s:
        raise HTTPException(status_code=404, detail="O'quvchi topilmadi")
    return s


# ---------------------------------------------------------------- menejer: biriktirish
@router.get("/students/{student_id}/parents")
async def list_parents(student_id: int, session: SessionDep, _: Manage):
    await _get_student(session, student_id)
    rows = (await session.exec(
        select(User).join(ParentLink, col(ParentLink.parent_id) == User.id)
        .where(ParentLink.student_id == student_id).order_by(User.username))).all()
    return [_parent_out(u) for u in rows]


class LinkIn(BaseModel):
    login: str = Field(min_length=3, max_length=120)  # ota-ona akkaunti: foydalanuvchi nomi yoki email


@router.post("/students/{student_id}/parents", status_code=201)
async def link_parent(student_id: int, data: LinkIn, request: Request, session: SessionDep, actor: Manage):
    s = await _get_student(session, student_id)
    login = data.login.strip().lower()
    parent = (await session.exec(select(User).where(
        or_(func.lower(User.username) == login, func.lower(User.email) == login)))).first()
    if not parent:
        raise HTTPException(status_code=404, detail="Bunday akkaunt topilmadi. Ota-ona avval ro'yxatdan o'tsin.")
    if s.user_id and s.user_id == parent.id:
        raise HTTPException(status_code=422, detail="O'quvchining o'z akkauntini ota-ona qilib bo'lmaydi")
    exists = (await session.exec(select(ParentLink).where(
        ParentLink.parent_id == parent.id, ParentLink.student_id == student_id))).first()
    if exists:
        raise HTTPException(status_code=409, detail="Bu ota-ona allaqachon biriktirilgan")
    session.add(ParentLink(parent_id=parent.id, student_id=student_id, created_by=actor.user.id, created_at=now()))
    # "parent" rolini beramiz (bo'lmasa) — boshqa rollari saqlanadi
    has_role = (await session.exec(select(UserRole).where(
        UserRole.user_id == parent.id, UserRole.role == "parent"))).first()
    if not has_role:
        session.add(UserRole(user_id=parent.id, role="parent", granted_by=actor.user.id, created_at=now()))
    record(session, actor.user.id, "parent.link", "student", str(student_id),
           {"student": s.full_name, "parent": parent.username}, request)
    await session.commit()
    return _parent_out(parent)


@router.delete("/students/{student_id}/parents/{parent_id}", status_code=204)
async def unlink_parent(student_id: int, parent_id: int, request: Request, session: SessionDep, actor: Manage):
    s = await _get_student(session, student_id)
    link = (await session.exec(select(ParentLink).where(
        ParentLink.parent_id == parent_id, ParentLink.student_id == student_id))).first()
    if not link:
        raise HTTPException(status_code=404, detail="Bog'lanish topilmadi")
    parent = await session.get(User, parent_id)
    await session.exec(delete(ParentLink).where(
        ParentLink.parent_id == parent_id, ParentLink.student_id == student_id))
    record(session, actor.user.id, "parent.unlink", "student", str(student_id),
           {"student": s.full_name, "parent": parent.username if parent else parent_id}, request)
    await session.commit()


# ---------------------------------------------------------------- ota-ona: o'z farzandlari
async def _children(session, parent_id: int) -> list[StudentProfile]:
    return (await session.exec(
        select(StudentProfile).join(ParentLink, col(ParentLink.student_id) == StudentProfile.id)
        .where(ParentLink.parent_id == parent_id).order_by(StudentProfile.full_name))).all()


async def _child_or_403(session, parent_id: int, student_id: int) -> StudentProfile:
    s = (await session.exec(
        select(StudentProfile).join(ParentLink, col(ParentLink.student_id) == StudentProfile.id)
        .where(ParentLink.parent_id == parent_id, StudentProfile.id == student_id))).first()
    if not s:
        raise HTTPException(status_code=404, detail="Farzand topilmadi")
    return s


async def _child_card(session, s: StudentProfile) -> dict:
    b = await billing(session, s.id)
    b["payments"] = [{k: p[k] for k in ("amount", "method_name", "paid_at", "voided")} for p in b["payments"]]
    return {
        "student": {"id": s.id, "full_name": s.full_name},
        "balance": b,
        "groups": await student_groups(session, s.id),
        "attendance": await attendance_summary(session, s.id),
    }


@router.get("/my-children")
async def my_children(user: CurrentUser, session: SessionDep):
    """Ota-ona kabineti: har farzandning guruhlari, davomati/baholari, to'lov va qarzi."""
    kids = await _children(session, user.id)
    return [await _child_card(session, s) for s in kids]
