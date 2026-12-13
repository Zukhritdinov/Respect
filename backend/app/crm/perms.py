"""Rollar va huquqlar. Huquq har so'rovda SERVERDA tekshiriladi (menyuni yashirish yetarli emas).

Jadval docs/CRM_REJA.md (4-bo'lim) bilan bir xil bo'lishi kerak; tests/test_crm.py uni tekshiradi.
Qator darajasidagi cheklovlar (o'qituvchi faqat o'z guruhini, ota-ona faqat o'z farzandini) tegishli
bosqichlarda shu yerga qo'shiladi.
"""
from typing import Annotated

from fastapi import Depends, HTTPException
from sqlmodel import select

from app.crm.models import UserRole
from app.db import SessionDep
from app.deps import get_current_user
from app.models import User

ROLES: dict[str, str] = {
    "admin": "Direktor",
    "manager": "Menejer",
    "teacher": "O'qituvchi",
    "parent": "Ota-ona",
    "student": "O'quvchi",
}

# huquq -> unga ega rollar
PERMS: dict[str, frozenset[str]] = {
    "crm.view": frozenset({"admin", "manager", "teacher"}),
    "leads.manage": frozenset({"admin", "manager"}),
    "students.manage": frozenset({"admin", "manager"}),
    "teachers.manage": frozenset({"admin", "manager"}),
    "groups.view": frozenset({"admin", "manager", "teacher"}),
    "groups.manage": frozenset({"admin", "manager"}),
    "attendance.view": frozenset({"admin", "manager", "teacher"}),
    "attendance.mark": frozenset({"admin", "teacher"}),
    "payments.accept": frozenset({"admin", "manager"}),
    "payments.storno": frozenset({"admin"}),
    "debts.view": frozenset({"admin", "manager"}),
    "salary.view_all": frozenset({"admin"}),
    "salary.view_own": frozenset({"admin", "teacher"}),
    "salary.pay": frozenset({"admin"}),
    "reports.view": frozenset({"admin"}),
    "roles.manage": frozenset({"admin"}),
    "audit.view": frozenset({"admin"}),
}


async def roles_of(session, user: User) -> set[str]:
    """Foydalanuvchi rollari. Eski `user.role == "admin"` ham hisobga olinadi; roli yo'q foydalanuvchi — o'quvchi."""
    rows = (await session.exec(select(UserRole.role).where(UserRole.user_id == user.id))).all()
    roles = set(rows)
    if user.role == "admin":
        roles.add("admin")
    return roles or {"student"}


def permissions(roles: set[str]) -> list[str]:
    return sorted(p for p, allowed in PERMS.items() if roles & allowed)


def can(roles: set[str], perm: str) -> bool:
    return bool(roles & PERMS[perm])


class Actor:
    """So'rov egasi va uning rollari (huquq tekshiruvidan o'tgan)."""

    def __init__(self, user: User, roles: set[str]):
        self.user, self.roles = user, roles

    def can(self, perm: str) -> bool:
        return can(self.roles, perm)


def require(perm: str):
    if perm not in PERMS:
        raise KeyError(perm)

    async def dep(session: SessionDep, user: Annotated[User, Depends(get_current_user)]) -> Actor:
        roles = await roles_of(session, user)
        if not can(roles, perm):
            raise HTTPException(status_code=403, detail="Bu amal uchun huquqingiz yo'q")
        return Actor(user, roles)

    return dep
