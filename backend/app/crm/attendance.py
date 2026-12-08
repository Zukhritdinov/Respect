"""CRM 2-bosqich: darslar, davomat va baholar, bugungi darslar, o'quvchilarning onlayn natijasi.

Qoidalar:
- darslar guruh jadvalidan kelib chiqadi (hafta kunlari × guruh sana oralig'i); dars belgilanganda bazaga yoziladi;
- kelajakdagi kunga belgi qo'yilmaydi; o'qituvchi EDIT_DAYS kundan eski darsni o'zgartira olmaydi (faqat direktor);
- o'qituvchi faqat o'z guruhini ko'radi va belgilaydi; menejer faqat ko'radi;
- sana va "bugun" — Toshkent vaqti (UTC+5, yozgi vaqt yo'q).
"""
from calendar import monthrange
from datetime import date, datetime, timedelta, timezone
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from pydantic import BaseModel, Field
from sqlmodel import col, select

from app.crm.audit import record
from app.crm.edu import _get_group
from app.crm.models import Attendance, Course, Enrollment, Group, LessonSession, Room, StudentProfile
from app.crm.perms import Actor, require
from app.db import SessionDep
from app.deps import CurrentUser
from app.mastery import user_progress
from app.models import LessonProgress, QuizAttempt, User
from app.security import now

router = APIRouter(prefix="/api/crm", tags=["CRM: davomat"])
TASHKENT = timezone(timedelta(hours=5))
EDIT_DAYS = 14
STATUSES = ("present", "late", "absent", "excused")
AttView = Annotated[Actor, Depends(require("attendance.view"))]
AttMark = Annotated[Actor, Depends(require("attendance.mark"))]


def today() -> date:
    return datetime.now(TASHKENT).date()


def scheduled_dates(g: Group, start: date, end: date) -> list[date]:
    """Guruh jadvali bo'yicha [start, end] oralig'idagi dars kunlari."""
    lo = max(start, g.start_date)
    hi = min(end, g.end_date) if g.end_date else end
    out, d = [], lo
    while d <= hi:
        if d.isoweekday() in g.days:
            out.append(d)
        d += timedelta(days=1)
    return out


def _month(month: str | None) -> tuple[date, date]:
    if not month:
        t = today()
        return t.replace(day=1), t.replace(day=monthrange(t.year, t.month)[1])
    try:
        y, m = (int(x) for x in month.split("-"))
        return date(y, m, 1), date(y, m, monthrange(y, m)[1])
    except ValueError:
        raise HTTPException(status_code=422, detail="Oy YYYY-MM shaklida bo'lsin")


async def _roster(session, group_id: int, start: date, end: date):
    """Shu davrda guruhda bo'lgan o'quvchilar (a'zolik oralig'i bilan)."""
    rows = (await session.exec(
        select(Enrollment, StudentProfile).join(StudentProfile, col(StudentProfile.id) == Enrollment.student_id)
        .where(Enrollment.group_id == group_id, Enrollment.start_date <= end)
        .where((col(Enrollment.end_date).is_(None)) | (Enrollment.end_date >= start))
        .order_by(StudentProfile.full_name))).all()
    return rows


def _in(e: Enrollment, d: date) -> bool:
    return e.start_date <= d and (e.end_date is None or d <= e.end_date)


@router.get("/groups/{group_id}/journal")
async def journal(group_id: int, session: SessionDep, actor: AttView, month: str | None = Query(None, max_length=7)):
    """Oylik davomat jurnali: ustunlar — dars kunlari, qatorlar — o'quvchilar."""
    g = await _get_group(session, group_id, actor)
    start, end = _month(month)
    sessions = {s.date: s for s in (await session.exec(
        select(LessonSession).where(LessonSession.group_id == g.id, LessonSession.date >= start, LessonSession.date <= end))).all()}
    days = sorted(set(scheduled_dates(g, start, end)) | set(sessions))
    marks: dict[tuple[int, date], Attendance] = {}
    if sessions:
        by_id = {s.id: s.date for s in sessions.values()}
        for a in (await session.exec(select(Attendance).where(col(Attendance.session_id).in_(list(by_id))))).all():
            marks[(a.student_id, by_id[a.session_id])] = a
    students = []
    roster = await _roster(session, g.id, start, end)
    for e, s in roster:
        cells, cnt = {}, dict.fromkeys(STATUSES, 0)
        for d in days:
            a = marks.get((s.id, d))
            if a:
                cells[d.isoformat()] = {"status": a.status, "grade": a.grade, "comment": a.comment}
                cnt[a.status] += 1
            elif not _in(e, d):
                cells[d.isoformat()] = {"status": "out"}
        held = sum(cnt.values())
        students.append({"student_id": s.id, "full_name": s.full_name, "enrollment_status": e.status,
                         "counts": cnt, "percent": round(100 * (cnt["present"] + cnt["late"]) / held) if held else None,
                         "cells": cells})
    t = today()

    def day_status(d: date) -> str:
        if d in sessions:
            return sessions[d].status
        if d > t:
            return "future"
        # o'sha kuni guruhda hech kim bo'lmagan — belgilanmagan deb ko'rsatilmaydi
        return "unmarked" if any(_in(e, d) for e, _ in roster) else "empty"

    return {"group": {"id": g.id, "name": g.name}, "month": start.strftime("%Y-%m"), "today": t.isoformat(),
            "days": [{"date": d.isoformat(), "scheduled": d.isoweekday() in g.days,
                      "status": day_status(d),
                      "topic": sessions[d].topic if d in sessions else None} for d in days],
            "students": students}


async def _lesson(session, g: Group, d: date) -> dict:
    s = (await session.exec(select(LessonSession).where(LessonSession.group_id == g.id, LessonSession.date == d))).first()
    marks = {a.student_id: a for a in (await session.exec(select(Attendance).where(Attendance.session_id == s.id))).all()} if s else {}
    roster = [(e, st) for e, st in await _roster(session, g.id, d, d) if _in(e, d)]
    return {"group": {"id": g.id, "name": g.name, "start_time": g.start_time, "duration_min": g.duration_min},
            "date": d.isoformat(), "scheduled": d.isoweekday() in g.days and d >= g.start_date,
            "session": {"id": s.id, "status": s.status, "topic": s.topic, "note": s.note} if s else None,
            "students": [{"student_id": st.id, "full_name": st.full_name,
                          "status": marks[st.id].status if st.id in marks else None,
                          "grade": marks[st.id].grade if st.id in marks else None,
                          "comment": marks[st.id].comment if st.id in marks else None} for _, st in roster]}


@router.get("/groups/{group_id}/lesson/{day}")
async def lesson(group_id: int, day: date, session: SessionDep, actor: AttView):
    g = await _get_group(session, group_id, actor)
    return await _lesson(session, g, day)


class Mark(BaseModel):
    student_id: int
    status: str = Field(pattern="^(present|late|absent|excused)$")
    grade: int | None = Field(default=None, ge=2, le=5)
    comment: str | None = Field(default=None, max_length=200)


class LessonIn(BaseModel):
    status: str = Field(default="held", pattern="^(held|cancelled)$")
    topic: str | None = Field(default=None, max_length=200)
    note: str | None = Field(default=None, max_length=300)
    extra: bool = False  # jadvalda yo'q kun — qo'shimcha dars
    marks: list[Mark] = Field(default_factory=list, max_length=500)


@router.put("/groups/{group_id}/lesson/{day}")
async def save_lesson(group_id: int, day: date, data: LessonIn, request: Request, session: SessionDep, actor: AttMark):
    g = await _get_group(session, group_id, actor)
    t = today()
    if day > t:
        raise HTTPException(status_code=422, detail="Kelajakdagi darsga belgi qo'yib bo'lmaydi")
    if (t - day).days > EDIT_DAYS and "admin" not in actor.roles:
        raise HTTPException(status_code=403, detail=f"{EDIT_DAYS} kundan eski darsni faqat direktor o'zgartira oladi")
    if day < g.start_date or (g.end_date and day > g.end_date):
        raise HTTPException(status_code=422, detail="Bu sana guruh davriga kirmaydi")
    if day.isoweekday() not in g.days and not data.extra:
        raise HTTPException(status_code=422, detail="Bu kun jadvalda yo'q — qo'shimcha dars bo'lsa, «qo'shimcha dars» belgisini qo'ying")
    roster = {st.id for e, st in await _roster(session, g.id, day, day) if _in(e, day)}
    ids = [m.student_id for m in data.marks]
    if len(ids) != len(set(ids)):
        raise HTTPException(status_code=422, detail="Bir o'quvchi ikki marta belgilangan")
    stray = set(ids) - roster
    if stray:
        raise HTTPException(status_code=422, detail="Belgilanganlar orasida shu kuni guruhda bo'lmagan o'quvchi bor")
    if data.status == "cancelled" and data.marks:
        raise HTTPException(status_code=422, detail="Bekor qilingan darsga davomat qo'yilmaydi")
    for m in data.marks:
        if m.grade is not None and m.status in ("absent", "excused"):
            raise HTTPException(status_code=422, detail="Kelmagan o'quvchiga baho qo'yib bo'lmaydi")

    s = (await session.exec(select(LessonSession).where(LessonSession.group_id == g.id, LessonSession.date == day))).first()
    if s is None:
        s = LessonSession(group_id=g.id, date=day, updated_at=now())
    s.status, s.topic, s.note, s.updated_by, s.updated_at = data.status, data.topic, data.note, actor.user.id, now()
    session.add(s)
    await session.flush()
    existing = {a.student_id: a for a in (await session.exec(select(Attendance).where(Attendance.session_id == s.id))).all()}
    if data.status == "cancelled":
        for a in existing.values():
            await session.delete(a)
    changed = 0
    for m in data.marks:
        a = existing.get(m.student_id) or Attendance(session_id=s.id, student_id=m.student_id, status=m.status, marked_at=now())
        if (a.status, a.grade, a.comment) != (m.status, m.grade, m.comment) or a.id is None:
            changed += 1
        a.status, a.grade, a.comment, a.marked_by, a.marked_at = m.status, m.grade, m.comment, actor.user.id, now()
        session.add(a)
    counts = {k: sum(1 for m in data.marks if m.status == k) for k in STATUSES}
    record(session, actor.user.id, "lesson.cancel" if data.status == "cancelled" else "attendance.save", "group", g.id,
           {"sana": day.isoformat(), "mavzu": data.topic, **({} if data.status == "cancelled" else counts), "ozgargan": changed}, request)
    await session.commit()
    return await _lesson(session, g, day)


@router.get("/today")
async def today_lessons(session: SessionDep, actor: Annotated[Actor, Depends(require("crm.view"))]):
    """Bugungi darslar: o'qituvchiga — o'z guruhlari, direktor/menejerga — hammasi."""
    t = today()
    stmt = select(Group).where(col(Group.status).in_(("planned", "active"))).order_by(Group.start_time)
    if not actor.can("groups.manage"):
        stmt = stmt.where(Group.teacher_id == actor.user.id)
    out = []
    for g in (await session.exec(stmt)).all():
        if t.isoweekday() not in g.days or t < g.start_date or (g.end_date and t > g.end_date):
            continue
        s = (await session.exec(select(LessonSession).where(LessonSession.group_id == g.id, LessonSession.date == t))).first()
        course = await session.get(Course, g.course_id)
        room = await session.get(Room, g.room_id) if g.room_id else None
        teacher = await session.get(User, g.teacher_id)
        out.append({"group": {"id": g.id, "name": g.name}, "course": course.name, "start_time": g.start_time,
                    "duration_min": g.duration_min, "room": room.name if room else None, "teacher": teacher.username,
                    "marked": s is not None, "status": s.status if s else None})
    return {"date": t.isoformat(), "lessons": out}


@router.get("/groups/{group_id}/online")
async def online(group_id: int, session: SessionDep, actor: Annotated[Actor, Depends(require("groups.view"))]):
    """Guruh o'quvchilarining bog'liq onlayn kurslardagi natijasi (sayt akkaunti bog'langanlar uchun)."""
    g = await _get_group(session, group_id, actor)
    course = await session.get(Course, g.course_id)
    slugs = course.online_slugs
    rows = (await session.exec(
        select(StudentProfile).join(Enrollment, col(Enrollment.student_id) == StudentProfile.id)
        .where(Enrollment.group_id == g.id, Enrollment.status == "active").order_by(StudentProfile.full_name))).all()
    out = []
    for s in rows:
        item = {"student_id": s.id, "full_name": s.full_name, "has_account": s.user_id is not None, "courses": [], "last_activity": None}
        if s.user_id:
            p = await user_progress(session, s.user_id)
            for c in p["courses"]:
                if c["slug"] not in slugs:
                    continue
                item["courses"].append({
                    "slug": c["slug"], "title": c["title"], "completed": c["completed_lessons"], "total": c["total_lessons"],
                    "percent": c["percent"],
                    "mastered": sum(1 for t in c["topics"] if t["status"] == "mastered"),
                    "review": [t["title"] for t in c["topics"] if t["status"] == "review"][:5],
                    "topics": len(c["topics"]),
                })
            last_l = (await session.exec(select(LessonProgress.completed_at).where(LessonProgress.user_id == s.user_id)
                                         .order_by(col(LessonProgress.completed_at).desc()).limit(1))).first()
            last_q = (await session.exec(select(QuizAttempt.created_at).where(QuizAttempt.user_id == s.user_id)
                                         .order_by(col(QuizAttempt.created_at).desc()).limit(1))).first()
            last = max([x for x in (last_l, last_q) if x], default=None)
            item["last_activity"] = last.isoformat() if last else None
        out.append(item)
    return {"slugs": slugs, "students": out}


async def attendance_summary(session, student_id: int) -> list[dict]:
    """O'quvchining guruhlar kesimida davomati va baholari (kabinet/ota-ona uchun)."""
    out = []
    enrollments = (await session.exec(select(Enrollment, Group).join(Group, col(Group.id) == Enrollment.group_id)
                                      .where(Enrollment.student_id == student_id, Enrollment.status == "active"))).all()
    for e, g in enrollments:
        rows = (await session.exec(select(Attendance, LessonSession).join(LessonSession, col(LessonSession.id) == Attendance.session_id)
                                   .where(Attendance.student_id == student_id, LessonSession.group_id == g.id)
                                   .order_by(col(LessonSession.date).desc()))).all()
        cnt = dict.fromkeys(STATUSES, 0)
        grades = []
        for a, ls in rows:
            cnt[a.status] += 1
            if a.grade:
                grades.append(a.grade)
        held = sum(cnt.values())
        out.append({"group": {"id": g.id, "name": g.name}, "counts": cnt,
                    "percent": round(100 * (cnt["present"] + cnt["late"]) / held) if held else None,
                    "avg_grade": round(sum(grades) / len(grades), 1) if grades else None,
                    "recent": [{"date": ls.date.isoformat(), "status": a.status, "grade": a.grade, "topic": ls.topic} for a, ls in rows[:8]]})
    return out


@router.get("/my-attendance")
async def my_attendance(user: CurrentUser, session: SessionDep):
    """O'quvchining o'z davomati va baholari (kabinet uchun)."""
    s = (await session.exec(select(StudentProfile).where(StudentProfile.user_id == user.id))).first()
    if not s:
        return []
    return await attendance_summary(session, s.id)
