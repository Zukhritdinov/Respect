"""CRM 1-bosqich: kurslar, xonalar, guruhlar, o'quvchilar va guruhga yozilish.

Qoidalar:
- har o'zgarish jurnalga yoziladi (audit.record), o'zgarish bilan bir tranzaksiyada;
- o'qituvchi faqat o'z guruhlarini ko'radi (groups.manage huquqi bo'lmasa);
- bitta xona yoki bitta o'qituvchi bir vaqtda ikki faol guruhga band qilinmaydi;
- guruh sig'imidan ortiq o'quvchi yozilmaydi; a'zolik o'chirilmaydi — "left" holatiga o'tadi.
"""
from datetime import date
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from pydantic import BaseModel, Field, field_validator
from sqlalchemy import func
from sqlmodel import col, select

from app.crm.audit import record
from app.crm.models import Branch, Course, Enrollment, Group, Room, StudentProfile, UserRole
from app.crm.perms import Actor, require
from app.crm.service import grant_teacher, revoke_teacher
from app.db import SessionDep
from app.deps import CurrentUser
from app.models import User
from app.security import now

router = APIRouter(prefix="/api/crm", tags=["CRM: o'quv jarayoni"])
GroupsView = Annotated[Actor, Depends(require("groups.view"))]
GroupsManage = Annotated[Actor, Depends(require("groups.manage"))]
StudentsManage = Annotated[Actor, Depends(require("students.manage"))]
TeachersManage = Annotated[Actor, Depends(require("teachers.manage"))]
TIME = r"^([01]\d|2[0-3]):[0-5]\d$"
PHONE = r"^\+?[0-9 ()-]{7,20}$"
STATUSES = ("planned", "active", "finished", "cancelled")


async def default_branch(session) -> Branch:
    b = (await session.exec(select(Branch).order_by(Branch.id))).first()
    if b is None:  # migratsiyasiz yaratilgan baza (testlar) uchun
        b = Branch(name="Asosiy filial")
        session.add(b)
        await session.flush()
    return b


def _changes(obj, data: dict) -> dict:
    """Obyektga o'zgarishlarni yozadi va jurnal uchun {maydon: [oldin, keyin]} qaytaradi."""
    diff = {}
    for k, v in data.items():
        old = getattr(obj, k)
        if old != v:
            diff[k] = [str(old) if isinstance(old, date) else old, str(v) if isinstance(v, date) else v]
            setattr(obj, k, v)
    return diff


# ---------------------------------------------------------------- filial va kurslar
@router.get("/branches")
async def branches(session: SessionDep, _: GroupsView):
    await default_branch(session)
    await session.commit()
    rows = (await session.exec(select(Branch).order_by(Branch.id))).all()
    return [{"id": b.id, "name": b.name, "address": b.address, "is_active": b.is_active} for b in rows]


class CourseIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    monthly_price: int = Field(ge=0, le=100_000_000)
    duration_months: int = Field(default=6, ge=1, le=60)
    description: str | None = Field(default=None, max_length=500)
    online_slugs: list[str] = Field(default_factory=list, max_length=10)
    is_active: bool = True


def _course(c: Course, groups: int = 0) -> dict:
    return {"id": c.id, "name": c.name, "monthly_price": c.monthly_price, "duration_months": c.duration_months,
            "description": c.description, "online_slugs": c.online_slugs, "is_active": c.is_active, "groups": groups}


@router.get("/courses")
async def courses(session: SessionDep, _: GroupsView):
    counts = dict((await session.exec(
        select(Group.course_id, func.count()).where(col(Group.status).in_(("planned", "active"))).group_by(Group.course_id))).all())
    rows = (await session.exec(select(Course).order_by(col(Course.is_active).desc(), Course.name))).all()
    return [_course(c, counts.get(c.id, 0)) for c in rows]


async def _unique_name(session, model, name: str, skip_id: int | None = None):
    q = select(model).where(func.lower(model.name) == name.lower())
    found = (await session.exec(q)).first()
    if found and found.id != skip_id:
        raise HTTPException(status_code=409, detail=f"«{name}» nomi band")


@router.post("/courses", status_code=201)
async def create_course(data: CourseIn, request: Request, session: SessionDep, actor: GroupsManage):
    await _unique_name(session, Course, data.name)
    c = Course(**data.model_dump(), created_at=now())
    session.add(c)
    await session.flush()
    record(session, actor.user.id, "course.create", "course", c.id, data.model_dump(), request)
    await session.commit()
    return _course(c)


@router.patch("/courses/{course_id}")
async def update_course(course_id: int, data: CourseIn, request: Request, session: SessionDep, actor: GroupsManage):
    c = await session.get(Course, course_id)
    if not c:
        raise HTTPException(status_code=404, detail="Kurs topilmadi")
    await _unique_name(session, Course, data.name, c.id)
    diff = _changes(c, data.model_dump())
    if diff:
        session.add(c)
        record(session, actor.user.id, "course.update", "course", c.id, diff, request)
        await session.commit()
    return _course(c)


# ---------------------------------------------------------------- xonalar
class RoomIn(BaseModel):
    name: str = Field(min_length=1, max_length=40)
    capacity: int = Field(default=12, ge=1, le=500)
    is_active: bool = True


@router.get("/rooms")
async def rooms(session: SessionDep, _: GroupsView):
    rows = (await session.exec(select(Room).order_by(Room.name))).all()
    return [{"id": r.id, "name": r.name, "capacity": r.capacity, "is_active": r.is_active, "branch_id": r.branch_id} for r in rows]


@router.post("/rooms", status_code=201)
async def create_room(data: RoomIn, request: Request, session: SessionDep, actor: GroupsManage):
    b = await default_branch(session)
    if (await session.exec(select(Room).where(Room.branch_id == b.id, func.lower(Room.name) == data.name.lower()))).first():
        raise HTTPException(status_code=409, detail=f"«{data.name}» xonasi bor")
    r = Room(branch_id=b.id, **data.model_dump())
    session.add(r)
    await session.flush()
    record(session, actor.user.id, "room.create", "room", r.id, data.model_dump(), request)
    await session.commit()
    return {"id": r.id, "name": r.name, "capacity": r.capacity, "is_active": r.is_active, "branch_id": r.branch_id}


@router.patch("/rooms/{room_id}")
async def update_room(room_id: int, data: RoomIn, request: Request, session: SessionDep, actor: GroupsManage):
    r = await session.get(Room, room_id)
    if not r:
        raise HTTPException(status_code=404, detail="Xona topilmadi")
    diff = _changes(r, data.model_dump())
    if diff:
        session.add(r)
        record(session, actor.user.id, "room.update", "room", r.id, diff, request)
        await session.commit()
    return {"id": r.id, "name": r.name, "capacity": r.capacity, "is_active": r.is_active, "branch_id": r.branch_id}


# ---------------------------------------------------------------- o'qituvchilar
@router.get("/teachers")
async def teachers(session: SessionDep, _: GroupsView):
    rows = (await session.exec(
        select(User).join(UserRole, col(UserRole.user_id) == User.id).where(UserRole.role == "teacher", User.is_active).order_by(User.username))).all()
    return [{"id": u.id, "username": u.username} for u in rows]


@router.get("/teacher-candidates")
async def teacher_candidates(session: SessionDep, _: TeachersManage, q: str = Query(min_length=2, max_length=60)):
    """Hali o'qituvchi bo'lmagan, saytda ro'yxatdan o'tgan akkauntlar (o'qituvchi qilib tayinlash uchun)."""
    like = f"%{q.lower()}%"
    already = select(UserRole.user_id).where(UserRole.role == "teacher")
    rows = (await session.exec(select(User).where(func.lower(User.username).like(like) | func.lower(User.email).like(like))
                               .where(col(User.id).not_in(already), User.is_active).order_by(User.username).limit(10))).all()
    return [{"id": u.id, "username": u.username, "email": u.email} for u in rows]


class TeacherIn(BaseModel):
    user_id: int


@router.post("/teachers", status_code=201)
async def add_teacher(data: TeacherIn, request: Request, session: SessionDep, actor: TeachersManage):
    """Menejer/direktor sayt akkauntiga o'qituvchi rolini beradi (boshqa rollari saqlanadi)."""
    u = await session.get(User, data.user_id)
    if not u or not u.is_active:
        raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi")
    await grant_teacher(session, u, actor.user, request)
    await session.commit()
    return {"id": u.id, "username": u.username}


@router.delete("/teachers/{user_id}")
async def remove_teacher(user_id: int, request: Request, session: SessionDep, actor: TeachersManage):
    """O'qituvchi rolini olib tashlaydi. Faol/rejadagi guruhga biriktirilgan bo'lsa — rad etiladi."""
    u = await session.get(User, user_id)
    if not u:
        raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi")
    busy = (await session.exec(select(Group).where(Group.teacher_id == user_id, col(Group.status).in_(("planned", "active"))))).first()
    if busy:
        raise HTTPException(status_code=409, detail=f"O'qituvchi «{busy.name}» guruhiga biriktirilgan. Avval guruhga boshqa o'qituvchi tayinlang.")
    await revoke_teacher(session, u, actor.user, request)
    await session.commit()
    return {"ok": True}


# ---------------------------------------------------------------- guruhlar
class GroupIn(BaseModel):
    course_id: int
    teacher_id: int
    room_id: int | None = None
    name: str = Field(min_length=2, max_length=80)
    days: list[int] = Field(min_length=1, max_length=7)
    start_time: str = Field(pattern=TIME)
    duration_min: int = Field(default=90, ge=30, le=360)
    start_date: date
    end_date: date | None = None
    capacity: int = Field(default=12, ge=1, le=500)
    status: str = Field(default="planned", pattern="^(planned|active|finished|cancelled)$")

    @field_validator("days")
    @classmethod
    def _days(cls, v):
        if any(d < 1 or d > 7 for d in v) or len(set(v)) != len(v):
            raise ValueError("hafta kunlari 1–7, takrorlanmasin")
        return sorted(v)


def _minutes(t: str) -> int:
    h, m = t.split(":")
    return int(h) * 60 + int(m)


def overlaps(a: Group | GroupIn, b: Group) -> bool:
    """Ikki guruh jadvali kesishadimi: umumiy hafta kuni, vaqt oralig'i va sana oralig'i."""
    if not set(a.days) & set(b.days):
        return False
    a1, b1 = _minutes(a.start_time), _minutes(b.start_time)
    if not (a1 < b1 + b.duration_min and b1 < a1 + a.duration_min):
        return False
    a_end, b_end = a.end_date or date.max, b.end_date or date.max
    return a.start_date <= b_end and b.start_date <= a_end


async def _check_group(session, data: GroupIn, skip_id: int | None = None):
    if not await session.get(Course, data.course_id):
        raise HTTPException(status_code=422, detail="Kurs topilmadi")
    is_teacher = (await session.exec(select(UserRole).where(UserRole.user_id == data.teacher_id, UserRole.role == "teacher"))).first()
    if not is_teacher:
        raise HTTPException(status_code=422, detail="Tanlangan foydalanuvchi o'qituvchi emas (avval «O'qituvchi» rolini bering)")
    if data.room_id is not None:
        room = await session.get(Room, data.room_id)
        if not room:
            raise HTTPException(status_code=422, detail="Xona topilmadi")
        if data.capacity > room.capacity:
            raise HTTPException(status_code=422, detail=f"Guruh sig'imi xonadan katta: xonada {room.capacity} o'rin")
    if data.end_date and data.end_date < data.start_date:
        raise HTTPException(status_code=422, detail="Tugash sanasi boshlanishdan oldin bo'lmasin")
    if data.status not in ("planned", "active"):
        return
    others = (await session.exec(select(Group).where(col(Group.status).in_(("planned", "active"))))).all()
    for g in others:
        if g.id == skip_id or not overlaps(data, g):
            continue
        if data.room_id is not None and g.room_id == data.room_id:
            raise HTTPException(status_code=409, detail=f"Xona shu vaqtda band: «{g.name}» guruhi")
        if g.teacher_id == data.teacher_id:
            raise HTTPException(status_code=409, detail=f"O'qituvchi shu vaqtda band: «{g.name}» guruhi")


async def _group_out(session, g: Group, members: int | None = None) -> dict:
    course = await session.get(Course, g.course_id)
    teacher = await session.get(User, g.teacher_id)
    room = await session.get(Room, g.room_id) if g.room_id else None
    if members is None:
        members = (await session.exec(select(func.count()).select_from(Enrollment).where(Enrollment.group_id == g.id, Enrollment.status == "active"))).one()
    return {"id": g.id, "name": g.name, "course": {"id": course.id, "name": course.name, "monthly_price": course.monthly_price},
            "teacher": {"id": teacher.id, "username": teacher.username}, "room": {"id": room.id, "name": room.name} if room else None,
            "days": g.days, "start_time": g.start_time, "duration_min": g.duration_min,
            "start_date": g.start_date.isoformat(), "end_date": g.end_date.isoformat() if g.end_date else None,
            "capacity": g.capacity, "members": members, "status": g.status}


def _own_only(actor: Actor) -> bool:
    return not actor.can("groups.manage")


async def _get_group(session, group_id: int, actor: Actor) -> Group:
    g = await session.get(Group, group_id)
    if not g or (_own_only(actor) and g.teacher_id != actor.user.id):
        raise HTTPException(status_code=404, detail="Guruh topilmadi")
    return g


@router.get("/groups")
async def groups(session: SessionDep, actor: GroupsView, status: str = Query("", max_length=12),
                 course_id: int | None = None, teacher_id: int | None = None):
    stmt = select(Group).order_by(Group.start_time, Group.name)
    if _own_only(actor):
        stmt = stmt.where(Group.teacher_id == actor.user.id)
    if status:
        stmt = stmt.where(Group.status == status)
    if course_id:
        stmt = stmt.where(Group.course_id == course_id)
    if teacher_id:
        stmt = stmt.where(Group.teacher_id == teacher_id)
    rows = (await session.exec(stmt)).all()
    counts = dict((await session.exec(select(Enrollment.group_id, func.count()).where(Enrollment.status == "active").group_by(Enrollment.group_id))).all())
    return [await _group_out(session, g, counts.get(g.id, 0)) for g in rows]


@router.post("/groups", status_code=201)
async def create_group(data: GroupIn, request: Request, session: SessionDep, actor: GroupsManage):
    await _check_group(session, data)
    b = await default_branch(session)
    g = Group(branch_id=b.id, created_at=now(), **data.model_dump())
    session.add(g)
    await session.flush()
    record(session, actor.user.id, "group.create", "group", g.id, data.model_dump(mode="json"), request)
    await session.commit()
    return await _group_out(session, g, 0)


@router.patch("/groups/{group_id}")
async def update_group(group_id: int, data: GroupIn, request: Request, session: SessionDep, actor: GroupsManage):
    g = await _get_group(session, group_id, actor)
    await _check_group(session, data, g.id)
    active = (await session.exec(select(func.count()).select_from(Enrollment).where(Enrollment.group_id == g.id, Enrollment.status == "active"))).one()
    if data.capacity < active:
        raise HTTPException(status_code=422, detail=f"Guruhda {active} o'quvchi bor — sig'im undan kam bo'lmasin")
    diff = _changes(g, data.model_dump())
    if diff:
        session.add(g)
        record(session, actor.user.id, "group.update", "group", g.id, diff, request)
        await session.commit()
    return await _group_out(session, g)


@router.get("/groups/{group_id}")
async def group_detail(group_id: int, session: SessionDep, actor: GroupsView):
    g = await _get_group(session, group_id, actor)
    rows = (await session.exec(
        select(Enrollment, StudentProfile).join(StudentProfile, col(StudentProfile.id) == Enrollment.student_id)
        .where(Enrollment.group_id == g.id).order_by(col(Enrollment.status), StudentProfile.full_name))).all()
    out = await _group_out(session, g)
    see_contacts = actor.can("students.manage")
    out["enrollments"] = [{
        "id": e.id, "status": e.status, "start_date": e.start_date.isoformat(), "end_date": e.end_date.isoformat() if e.end_date else None,
        "discount_percent": e.discount_percent, "discount_amount": e.discount_amount, "left_reason": e.left_reason,
        "student": {"id": s.id, "full_name": s.full_name, "phone": s.phone if see_contacts else None, "has_account": s.user_id is not None},
    } for e, s in rows]
    return out


# ---------------------------------------------------------------- o'quvchilar
class StudentIn(BaseModel):
    full_name: str = Field(min_length=3, max_length=120)
    phone: str | None = Field(default=None, pattern=PHONE)
    birth_date: date | None = None
    parent_name: str | None = Field(default=None, max_length=120)
    parent_phone: str | None = Field(default=None, pattern=PHONE)
    note: str | None = Field(default=None, max_length=500)
    user_id: int | None = None
    status: str = Field(default="active", pattern="^(active|archived)$")


async def _student_out(session, s: StudentProfile, with_groups: bool = False) -> dict:
    user = await session.get(User, s.user_id) if s.user_id else None
    out = {"id": s.id, "full_name": s.full_name, "phone": s.phone, "birth_date": s.birth_date.isoformat() if s.birth_date else None,
           "parent_name": s.parent_name, "parent_phone": s.parent_phone, "note": s.note, "status": s.status,
           "account": {"id": user.id, "username": user.username} if user else None, "created_at": s.created_at.isoformat()}
    if with_groups:
        rows = (await session.exec(select(Enrollment, Group).join(Group, col(Group.id) == Enrollment.group_id)
                                   .where(Enrollment.student_id == s.id).order_by(col(Enrollment.id).desc()))).all()
        out["enrollments"] = [{"id": e.id, "status": e.status, "start_date": e.start_date.isoformat(),
                               "end_date": e.end_date.isoformat() if e.end_date else None, "discount_percent": e.discount_percent,
                               "discount_amount": e.discount_amount, "monthly_price": e.monthly_price,
                               "group": {"id": g.id, "name": g.name, "days": g.days, "start_time": g.start_time}} for e, g in rows]
    return out


async def _check_link(session, user_id: int | None, skip_id: int | None = None):
    if user_id is None:
        return
    if not await session.get(User, user_id):
        raise HTTPException(status_code=422, detail="Sayt akkaunti topilmadi")
    taken = (await session.exec(select(StudentProfile).where(StudentProfile.user_id == user_id))).first()
    if taken and taken.id != skip_id:
        raise HTTPException(status_code=409, detail=f"Bu akkaunt allaqachon «{taken.full_name}» profiliga bog'langan")


@router.get("/students")
async def students(session: SessionDep, _: StudentsManage, q: str = Query("", max_length=60),
                   status: str = Query("active", max_length=12), offset: int = Query(0, ge=0), limit: int = Query(50, ge=1, le=200)):
    stmt = select(StudentProfile).order_by(StudentProfile.full_name)
    if status:
        stmt = stmt.where(StudentProfile.status == status)
    if q:
        like = f"%{q.lower()}%"
        stmt = stmt.where(func.lower(StudentProfile.full_name).like(like) | col(StudentProfile.phone).like(f"%{q}%"))
    total = (await session.exec(select(func.count()).select_from(stmt.subquery()))).one()
    rows = (await session.exec(stmt.offset(offset).limit(limit))).all()
    groups_n = dict((await session.exec(select(Enrollment.student_id, func.count()).where(Enrollment.status == "active").group_by(Enrollment.student_id))).all())
    items = []
    for s in rows:
        o = await _student_out(session, s)
        o["active_groups"] = groups_n.get(s.id, 0)
        items.append(o)
    return {"total": total, "items": items}


@router.get("/students/stats")
async def students_stats(session: SessionDep, _: StudentsManage):
    async def n(*where):
        return (await session.exec(select(func.count()).select_from(StudentProfile).where(*where))).one()
    active = await n(StudentProfile.status == "active")
    archived = await n(StudentProfile.status == "archived")
    with_account = await n(StudentProfile.status == "active", col(StudentProfile.user_id).is_not(None))
    enrolled = select(Enrollment.student_id).where(Enrollment.status == "active").distinct()
    no_group = await n(StudentProfile.status == "active", col(StudentProfile.id).not_in(enrolled))
    month_start = now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    new_this_month = await n(StudentProfile.status == "active", StudentProfile.created_at >= month_start)
    return {"active": active, "archived": archived, "with_account": with_account, "no_group": no_group, "new_this_month": new_this_month}


@router.post("/students", status_code=201)
async def create_student(data: StudentIn, request: Request, session: SessionDep, actor: StudentsManage):
    await _check_link(session, data.user_id)
    b = await default_branch(session)
    s = StudentProfile(branch_id=b.id, created_at=now(), **data.model_dump())
    session.add(s)
    await session.flush()
    record(session, actor.user.id, "student.create", "student", s.id, {"full_name": s.full_name, "user_id": s.user_id}, request)
    await session.commit()
    return await _student_out(session, s, True)


@router.get("/students/{student_id}")
async def student_detail(student_id: int, session: SessionDep, _: StudentsManage):
    s = await session.get(StudentProfile, student_id)
    if not s:
        raise HTTPException(status_code=404, detail="O'quvchi topilmadi")
    return await _student_out(session, s, True)


@router.patch("/students/{student_id}")
async def update_student(student_id: int, data: StudentIn, request: Request, session: SessionDep, actor: StudentsManage):
    s = await session.get(StudentProfile, student_id)
    if not s:
        raise HTTPException(status_code=404, detail="O'quvchi topilmadi")
    await _check_link(session, data.user_id, s.id)
    diff = _changes(s, data.model_dump())
    if diff:
        session.add(s)
        # jurnalda telefon raqamlarining o'zi saqlanmaydi — faqat o'zgargani
        safe = {k: (["…", "…"] if k in ("phone", "parent_phone") else v) for k, v in diff.items()}
        record(session, actor.user.id, "student.update", "student", s.id, safe, request)
        await session.commit()
    return await _student_out(session, s, True)


@router.get("/site-users")
async def site_users(session: SessionDep, _: StudentsManage, q: str = Query(min_length=2, max_length=60)):
    """Saytda ro'yxatdan o'tgan, hali profilga bog'lanmagan akkauntlar (o'quvchini bog'lash uchun)."""
    like = f"%{q.lower()}%"
    linked = select(StudentProfile.user_id).where(col(StudentProfile.user_id).is_not(None))
    rows = (await session.exec(select(User).where(func.lower(User.username).like(like) | func.lower(User.email).like(like))
                               .where(col(User.id).not_in(linked)).order_by(User.username).limit(10))).all()
    return [{"id": u.id, "username": u.username, "email": u.email} for u in rows]


# ---------------------------------------------------------------- guruhga yozish
class EnrollIn(BaseModel):
    student_id: int
    start_date: date
    discount_percent: int = Field(default=0, ge=0, le=100)
    discount_amount: int = Field(default=0, ge=0, le=100_000_000)  # so'm/oy


class LeaveIn(BaseModel):
    end_date: date
    reason: str | None = Field(default=None, max_length=200)


@router.post("/groups/{group_id}/members", status_code=201)
async def enroll(group_id: int, data: EnrollIn, request: Request, session: SessionDep, actor: StudentsManage):
    g = await session.get(Group, group_id)
    if not g:
        raise HTTPException(status_code=404, detail="Guruh topilmadi")
    if g.status not in ("planned", "active"):
        raise HTTPException(status_code=422, detail="Tugagan yoki bekor qilingan guruhga yozib bo'lmaydi")
    s = await session.get(StudentProfile, data.student_id)
    if not s or s.status != "active":
        raise HTTPException(status_code=422, detail="O'quvchi topilmadi yoki arxivda")
    already = (await session.exec(select(Enrollment).where(Enrollment.group_id == g.id, Enrollment.student_id == s.id, Enrollment.status == "active"))).first()
    if already:
        raise HTTPException(status_code=409, detail="O'quvchi bu guruhda allaqachon bor")
    active = (await session.exec(select(func.count()).select_from(Enrollment).where(Enrollment.group_id == g.id, Enrollment.status == "active"))).one()
    if active >= g.capacity:
        raise HTTPException(status_code=409, detail=f"Guruh to'la: {g.capacity} o'rin")
    course = await session.get(Course, g.course_id)
    if data.discount_amount > course.monthly_price:
        raise HTTPException(status_code=422, detail="Chegirma kurs narxidan katta bo'lmasin")
    e = Enrollment(student_id=s.id, group_id=g.id, start_date=data.start_date, discount_percent=data.discount_percent,
                   discount_amount=data.discount_amount, monthly_price=course.monthly_price, created_at=now())
    session.add(e)
    await session.flush()
    record(session, actor.user.id, "enrollment.create", "group", g.id,
           {"student": s.full_name, "student_id": s.id, "start_date": str(data.start_date), "discount_amount": data.discount_amount}, request)
    await session.commit()
    return {"id": e.id, "status": e.status}


@router.post("/enrollments/{enrollment_id}/leave")
async def leave(enrollment_id: int, data: LeaveIn, request: Request, session: SessionDep, actor: StudentsManage):
    e = await session.get(Enrollment, enrollment_id)
    if not e or e.status != "active":
        raise HTTPException(status_code=404, detail="Faol a'zolik topilmadi")
    if data.end_date < e.start_date:
        raise HTTPException(status_code=422, detail="Chiqish sanasi boshlanishdan oldin bo'lmasin")
    e.status, e.end_date, e.left_reason = "left", data.end_date, data.reason
    session.add(e)
    s = await session.get(StudentProfile, e.student_id)
    record(session, actor.user.id, "enrollment.leave", "group", e.group_id,
           {"student": s.full_name, "student_id": s.id, "end_date": str(data.end_date), "reason": data.reason}, request)
    await session.commit()
    return {"id": e.id, "status": e.status}


# ---------------------------------------------------------------- o'quvchining o'zi
async def student_groups(session, student_id: int) -> list[dict]:
    """O'quvchining faol guruhlari (kabinet/ota-ona uchun)."""
    rows = (await session.exec(select(Group).join(Enrollment, col(Enrollment.group_id) == Group.id)
                               .where(Enrollment.student_id == student_id, Enrollment.status == "active"))).all()
    out = []
    for g in rows:
        o = await _group_out(session, g)
        out.append({k: o[k] for k in ("id", "name", "course", "teacher", "room", "days", "start_time", "duration_min", "start_date", "status")})
    return out


@router.get("/my-groups")
async def my_groups(user: CurrentUser, session: SessionDep):
    """Saytdagi o'quvchi o'z guruhlarini kabinetida ko'radi (profil akkauntga bog'langan bo'lsa)."""
    s = (await session.exec(select(StudentProfile).where(StudentProfile.user_id == user.id))).first()
    if not s:
        return []
    return await student_groups(session, s.id)
