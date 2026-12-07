from fastapi import HTTPException, Request
from sqlmodel import delete

from app.crm.audit import record
from app.crm.models import UserRole
from app.crm.perms import ROLES, roles_of
from app.models import User
from app.security import now


async def set_roles(session, user: User, new_roles: set[str], actor: User, request: Request | None = None) -> set[str]:
    """Foydalanuvchi rollarini almashtiradi va jurnalga yozadi (commit chaqiruvchida)."""
    unknown = new_roles - ROLES.keys()
    if unknown:
        raise HTTPException(status_code=422, detail=f"Noma'lum rol: {', '.join(sorted(unknown))}")
    if not new_roles:
        new_roles = {"student"}
    old = await roles_of(session, user)
    if user.id == actor.id and "admin" in old and "admin" not in new_roles:
        raise HTTPException(status_code=400, detail="O'zingizni direktorlikdan chiqara olmaysiz")
    if old == new_roles:
        return old
    await session.exec(delete(UserRole).where(UserRole.user_id == user.id))
    for r in sorted(new_roles):
        session.add(UserRole(user_id=user.id, role=r, granted_by=actor.id, created_at=now()))
    # eski `role` ustuni saytning admin paneli uchun saqlanadi va shu bilan bir xil turadi
    user.role = "admin" if "admin" in new_roles else "student"
    session.add(user)
    record(session, actor.id, "roles.update", "user", user.id,
           {"oldin": sorted(old), "keyin": sorted(new_roles)}, request)
    return new_roles
