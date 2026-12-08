"""CRM 7-bosqich: direktor hisobotlari.

Bitta endpoint (/reports) to'rt blokni yig'adi: tushum (so'nggi 6 oy + bugun/oy),
qarz, davomat (shu oy) va arizalar konversiyasi. Mavjud funksiyalar qayta ishlatiladi.
Faqat direktor (reports.view).
"""
from datetime import date
from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlmodel import col, select

from app.crm.attendance import STATUSES, today
from app.crm.finance import finance_summary
from app.crm.leads import summary as leads_summary
from app.crm.models import Attendance, LessonSession, Payment
from app.crm.perms import Actor, require
from app.db import SessionDep

router = APIRouter(prefix="/api/crm", tags=["CRM: hisobotlar"])
Reports = Annotated[Actor, Depends(require("reports.view"))]


def _last_months(t: date, n: int) -> list[tuple[int, int]]:
    """So'nggi n oy (shu oy bilan birga), eskisidan yangisiga: [(yil, oy), ...]."""
    seq = []
    for i in range(n - 1, -1, -1):
        mm, yy = t.month - i, t.year
        while mm <= 0:
            mm += 12
            yy -= 1
        seq.append((yy, mm))
    return seq


@router.get("/reports")
async def reports(session: SessionDep, actor: Reports):
    t = today()
    fin = await finance_summary(session, actor)  # today, month, debt_total, debtors

    # Tushum: so'nggi 6 oy (bekor qilinganlar kirmaydi)
    seq = _last_months(t, 6)
    rev = {f"{yy:04d}-{mm:02d}": 0 for yy, mm in seq}
    start = date(seq[0][0], seq[0][1], 1)
    pays = (await session.exec(select(Payment).where(
        Payment.paid_at >= start, col(Payment.voided_at).is_(None)))).all()
    for p in pays:
        k = p.paid_at.strftime("%Y-%m")
        if k in rev:
            rev[k] += p.amount
    revenue_by_month = [{"month": k, "amount": v} for k, v in rev.items()]

    # Davomat: shu oy (o'tgan darslar)
    mstart = t.replace(day=1)
    rows = (await session.exec(
        select(Attendance.status, func.count())
        .join(LessonSession, col(LessonSession.id) == Attendance.session_id)
        .where(LessonSession.date >= mstart, LessonSession.date <= t, LessonSession.status == "held")
        .group_by(Attendance.status))).all()
    att = dict.fromkeys(STATUSES, 0)
    for st, c in rows:
        att[st] = c
    total_att = sum(att.values())
    attendance = {"counts": att, "total": total_att,
                  "percent": round(100 * (att["present"] + att["late"]) / total_att) if total_att else None}

    # Arizalar konversiyasi
    lead_counts = await leads_summary(session, actor)
    total_leads = sum(lead_counts.values())
    attention = total_leads - lead_counts.get("new", 0)  # bog'lanilgan (yangidan tashqari)
    leads = {"counts": lead_counts, "total": total_leads,
             "conversion": round(100 * lead_counts.get("student", 0) / attention) if attention else None}

    return {"month": t.strftime("%Y-%m"), "finance": fin,
            "revenue_by_month": revenue_by_month, "attendance": attendance, "leads": leads}
