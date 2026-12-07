from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from pydantic import BaseModel, Field
from sqlalchemy import func
from sqlmodel import col, select

from app.crm.models import AuditLog, UserRole
from app.crm.perms import PERMS, ROLES, Actor, permissions, require, roles_of
from app.crm.service import set_roles
from app.db import SessionDep
from app.deps import CurrentUser
from app.models import User

router = APIRouter(prefix="/api/crm", tags=["CRM"])


@router.get("/me")
async def me(user: CurrentUser, session: SessionDep):
    """Joriy foydalanuvchining rollari va huquqlari — CRM menyusi shunga qarab quriladi."""
    roles = await roles_of(session, user)
    return {
        "user": {"id": user.id, "username": user.username},
        "roles": sorted(roles),
        "role_names": {r: ROLES[r] for r in sorted(roles)},
        "permissions": permissions(roles),
    }


@router.get("/roles")
async def roles_catalog(_: Annotated[Actor, Depends(require("crm.view"))]):
    return {"roles": ROLES, "permissions": {p: sorted(r) for p, r in PERMS.items()}}


@router.get("/users")
async def users(session: SessionDep, _: Annotated[Actor, Depends(require("roles.manage"))],
                q: str = Query("", max_length=60), role: str = Query("", max_length=20),
                offset: int = Query(0, ge=0), limit: int = Query(50, ge=1, le=200)):
    stmt = select(User).order_by(User.id.desc())
    if q:
        like = f"%{q.lower()}%"
        stmt = stmt.where(func.lower(User.username).like(like) | func.lower(User.email).like(like))
    if role:
        cond = col(User.id).in_(select(UserRole.user_id).where(UserRole.role == role))
        if role == "admin":
            cond = cond | (User.role == "admin")
        stmt = stmt.where(cond)
    total = (await session.exec(select(func.count()).select_from(stmt.subquery()))).one()
    rows = (await session.exec(stmt.offset(offset).limit(limit))).all()
    # rollar bitta so'rovda (har foydalanuvchi uchun alohida so'rov emas)
    pairs = (await session.exec(select(UserRole.user_id, UserRole.role).where(col(UserRole.user_id).in_([u.id for u in rows])))).all()
    by_user: dict[int, set[str]] = {}
    for uid, r in pairs:
        by_user.setdefault(uid, set()).add(r)
    items = []
    for u in rows:
        rs = by_user.get(u.id, set()) | ({"admin"} if u.role == "admin" else set())
        items.append({"id": u.id, "username": u.username, "email": u.email, "is_active": u.is_active,
                      "roles": sorted(rs or {"student"})})
    return {"total": total, "items": items}


class RolesIn(BaseModel):
    roles: list[str] = Field(max_length=5)


@router.put("/users/{user_id}/roles")
async def update_roles(user_id: int, data: RolesIn, request: Request, session: SessionDep,
                       actor: Annotated[Actor, Depends(require("roles.manage"))]):
    u = await session.get(User, user_id)
    if not u:
        raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi")
    roles = await set_roles(session, u, set(data.roles), actor.user, request)
    await session.commit()
    return {"id": u.id, "roles": sorted(roles)}


@router.get("/audit")
async def audit(session: SessionDep, _: Annotated[Actor, Depends(require("audit.view"))],
                entity: str = Query("", max_length=40), offset: int = Query(0, ge=0), limit: int = Query(50, ge=1, le=200)):
    stmt = select(AuditLog, User.username).join(User, col(User.id) == AuditLog.actor_id, isouter=True).order_by(col(AuditLog.id).desc())
    count = select(func.count()).select_from(AuditLog)
    if entity:
        stmt = stmt.where(AuditLog.entity == entity)
        count = count.where(AuditLog.entity == entity)
    total = (await session.exec(count)).one()
    rows = (await session.exec(stmt.offset(offset).limit(limit))).all()
    # "kimga" ustuni uchun: foydalanuvchi yozuvlarining nomlari bitta so'rovda
    uids = {int(a.entity_id) for a, _ in rows if a.entity == "user" and a.entity_id and a.entity_id.isdigit()}
    names = dict((await session.exec(select(User.id, User.username).where(col(User.id).in_(uids)))).all()) if uids else {}
    return {"total": total, "items": [
        {"id": a.id, "at": a.at.isoformat(), "actor": name, "action": a.action, "entity": a.entity,
         "entity_id": a.entity_id, "target": names.get(int(a.entity_id)) if a.entity == "user" and a.entity_id and a.entity_id.isdigit() else None,
         "data": a.data}
        for a, name in rows
    ]}
