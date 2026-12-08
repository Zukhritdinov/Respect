from datetime import date, datetime
from typing import Any

from sqlalchemy import JSON, BigInteger, Column, UniqueConstraint
from sqlmodel import Field, SQLModel


class UserRole(SQLModel, table=True):
    """Foydalanuvchining roli. Bir odamda bir nechta rol bo'lishi mumkin (direktor ham dars beradi)."""

    __tablename__ = "user_role"
    __table_args__ = (UniqueConstraint("user_id", "role", name="uq_user_role"),)

    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    role: str = Field(max_length=20)
    granted_by: int | None = Field(default=None, foreign_key="user.id")
    created_at: datetime


class AuditLog(SQLModel, table=True):
    """O'zgarishlar jurnali: kim, qachon, qaysi yozuvni, qanday o'zgartirdi. Yozuvlar o'chirilmaydi."""

    __tablename__ = "audit_log"

    id: int | None = Field(default=None, primary_key=True)
    at: datetime = Field(index=True)
    actor_id: int | None = Field(default=None, foreign_key="user.id", index=True)
    action: str = Field(max_length=40)          # masalan: roles.update, payment.create, payment.storno
    entity: str = Field(max_length=40, index=True)  # masalan: user, group, payment
    entity_id: str | None = Field(default=None, max_length=40)
    data: dict[str, Any] = Field(default_factory=dict, sa_column=Column(JSON, nullable=False))
    ip: str | None = Field(default=None, max_length=64)


# ---------------------------------------------------------------- 1-bosqich: o'quv jarayoni
class Branch(SQLModel, table=True):
    """Filial. Hozircha bitta («Asosiy filial»); keyin ko'paysa, hamma narsa allaqachon filialga bog'langan."""

    __tablename__ = "branch"

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(max_length=80, unique=True)
    address: str | None = Field(default=None, max_length=200)
    is_active: bool = True


class Course(SQLModel, table=True):
    """O'quv markazidagi kurs (oflayn/onlayn guruhlar uchun). online_slugs — bog'liq onlayn kurslar (python, javascript…)."""

    __tablename__ = "course"

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(max_length=80, unique=True)
    monthly_price: int = Field(sa_column=Column(BigInteger, nullable=False))  # so'mda, butun son
    duration_months: int = Field(default=6, ge=1, le=60)
    description: str | None = Field(default=None, max_length=500)
    online_slugs: list[str] = Field(default_factory=list, sa_column=Column(JSON, nullable=False))
    is_active: bool = True
    created_at: datetime


class Room(SQLModel, table=True):
    __tablename__ = "room"
    __table_args__ = (UniqueConstraint("branch_id", "name", name="uq_room_branch_name"),)

    id: int | None = Field(default=None, primary_key=True)
    branch_id: int = Field(foreign_key="branch.id", index=True)
    name: str = Field(max_length=40)
    capacity: int = Field(default=12, ge=1, le=500)
    is_active: bool = True


class Group(SQLModel, table=True):
    """Guruh: kurs + o'qituvchi + xona + haftalik jadval. days — hafta kunlari (1 = dushanba … 7 = yakshanba)."""

    __tablename__ = "study_group"  # "group" — SQL kalit so'zi

    id: int | None = Field(default=None, primary_key=True)
    branch_id: int = Field(foreign_key="branch.id", index=True)
    course_id: int = Field(foreign_key="course.id", index=True)
    teacher_id: int = Field(foreign_key="user.id", index=True)
    room_id: int | None = Field(default=None, foreign_key="room.id")
    name: str = Field(max_length=80)
    days: list[int] = Field(default_factory=list, sa_column=Column(JSON, nullable=False))
    start_time: str = Field(max_length=5)          # "18:00"
    duration_min: int = Field(default=90, ge=30, le=360)
    start_date: date
    end_date: date | None = None
    capacity: int = Field(default=12, ge=1, le=500)
    status: str = Field(default="planned", max_length=12)  # planned | active | finished | cancelled
    created_at: datetime


class StudentProfile(SQLModel, table=True):
    """O'quvchi. Saytdagi akkauntga (user_id) bog'lanishi mumkin; akkaunti hali yo'q bola uchun ham ochiladi."""

    __tablename__ = "student_profile"

    id: int | None = Field(default=None, primary_key=True)
    user_id: int | None = Field(default=None, foreign_key="user.id", unique=True)
    branch_id: int = Field(foreign_key="branch.id", index=True)
    full_name: str = Field(max_length=120, index=True)
    phone: str | None = Field(default=None, max_length=20)
    birth_date: date | None = None
    parent_name: str | None = Field(default=None, max_length=120)
    parent_phone: str | None = Field(default=None, max_length=20)
    note: str | None = Field(default=None, max_length=500)
    status: str = Field(default="active", max_length=12)  # active | archived
    created_at: datetime


class Enrollment(SQLModel, table=True):
    """O'quvchining guruhdagi a'zoligi. Chiqib ketsa o'chirilmaydi: status = left, end_date qo'yiladi (tarix va to'lovlar uchun)."""

    __tablename__ = "enrollment"

    id: int | None = Field(default=None, primary_key=True)
    student_id: int = Field(foreign_key="student_profile.id", index=True)
    group_id: int = Field(foreign_key="study_group.id", index=True)
    start_date: date
    end_date: date | None = None
    discount_percent: int = Field(default=0, ge=0, le=100)
    # yozilgan paytdagi oylik narx: kurs narxi keyin o'zgarsa ham eski oylar hisobi o'zgarmaydi (None — kurs narxi)
    monthly_price: int | None = Field(default=None, sa_column=Column(BigInteger, nullable=True))
    discount_amount: int = Field(default=0, sa_column=Column(BigInteger, nullable=False, server_default="0"))  # so'm/oy
    status: str = Field(default="active", max_length=10)  # active | left
    left_reason: str | None = Field(default=None, max_length=200)
    created_at: datetime


# ---------------------------------------------------------------- 2-bosqich: davomat
class LessonSession(SQLModel, table=True):
    """Guruhning bitta darsi (sanasi). Jadvaldan kelib chiqadi; belgilanganda yoziladi. Bir guruhda bir kunda bitta dars."""

    __tablename__ = "group_session"
    __table_args__ = (UniqueConstraint("group_id", "date", name="uq_group_session_day"),)

    id: int | None = Field(default=None, primary_key=True)
    group_id: int = Field(foreign_key="study_group.id", index=True)
    date: date
    status: str = Field(default="held", max_length=10)  # held | cancelled
    topic: str | None = Field(default=None, max_length=200)
    note: str | None = Field(default=None, max_length=300)
    updated_by: int | None = Field(default=None, foreign_key="user.id")
    updated_at: datetime


class Attendance(SQLModel, table=True):
    """O'quvchining darsdagi holati va bahosi."""

    __tablename__ = "attendance"
    __table_args__ = (UniqueConstraint("session_id", "student_id", name="uq_attendance_student"),)

    id: int | None = Field(default=None, primary_key=True)
    session_id: int = Field(foreign_key="group_session.id", index=True)
    student_id: int = Field(foreign_key="student_profile.id", index=True)
    status: str = Field(max_length=8)  # present | late | absent | excused
    grade: int | None = None           # 2–5
    comment: str | None = Field(default=None, max_length=200)
    marked_by: int | None = Field(default=None, foreign_key="user.id")
    marked_at: datetime


# ---------------------------------------------------------------- 3-bosqich: to'lovlar
class Payment(SQLModel, table=True):
    """O'quvchining to'lovi. Hech qachon o'chirilmaydi: xato bo'lsa "bekor qilinadi" (sababi va kim bilan)."""

    __tablename__ = "payment"

    id: int | None = Field(default=None, primary_key=True)
    student_id: int = Field(foreign_key="student_profile.id", index=True)
    amount: int = Field(sa_column=Column(BigInteger, nullable=False))  # so'm, > 0
    method: str = Field(max_length=10)  # cash | card | click | payme
    paid_at: date = Field(index=True)
    note: str | None = Field(default=None, max_length=200)
    received_by: int = Field(foreign_key="user.id")
    created_at: datetime
    voided_at: datetime | None = None
    voided_by: int | None = Field(default=None, foreign_key="user.id")
    void_reason: str | None = Field(default=None, max_length=200)


# ---------------------------------------------------------------- 4-bosqich: arizalar
class Lead(SQLModel, table=True):
    """Ariza (lid): saytdagi formadan yoki menejer qo'lda kiritgan. O'chirilmaydi — "rad etildi" holatiga o'tadi.

    Holatlar: new (yangi) → contacted (bog'lanildi) → student (o'quvchi bo'ldi) | rejected (rad etdi).
    """

    __tablename__ = "lead"

    id: int | None = Field(default=None, primary_key=True)
    branch_id: int = Field(foreign_key="branch.id", index=True)
    full_name: str = Field(max_length=120)
    phone: str = Field(max_length=20, index=True)
    course: str | None = Field(default=None, max_length=80)  # qiziqqan kurs (formadagi tanlov)
    source: str = Field(default="site", max_length=10)       # site | manual
    status: str = Field(default="new", max_length=10, index=True)
    reject_reason: str | None = Field(default=None, max_length=200)
    student_id: int | None = Field(default=None, foreign_key="student_profile.id")
    created_at: datetime = Field(index=True)
    updated_at: datetime


class LeadNote(SQLModel, table=True):
    """Ariza bo'yicha aloqa tarixi: menejer izohlari va holat o'zgarishlari."""

    __tablename__ = "lead_note"

    id: int | None = Field(default=None, primary_key=True)
    lead_id: int = Field(foreign_key="lead.id", index=True)
    author_id: int | None = Field(default=None, foreign_key="user.id")  # None — tizim (masalan, qayta ariza)
    text: str = Field(max_length=500)
    created_at: datetime


# ---------------------------------------------------------------- 5-bosqich: o'qituvchi maoshi
class SalaryRate(SQLModel, table=True):
    """O'qituvchining maosh foizi (tushumdan). Tarix bilan: foiz o'zgarsa yangi qator qo'shiladi,
    eski oylar o'sha paytdagi foiz bilan hisoblanadi (o'zgarmaydi)."""

    __tablename__ = "salary_rate"

    id: int | None = Field(default=None, primary_key=True)
    teacher_id: int = Field(foreign_key="user.id", index=True)
    percent: int = Field(ge=0, le=100)          # tushumdan %
    effective_from: date                        # shu sanadan boshlab amal qiladi
    created_by: int | None = Field(default=None, foreign_key="user.id")
    created_at: datetime


class SalaryPayout(SQLModel, table=True):
    """O'qituvchiga maosh berilgani (oylik). O'chirilmaydi (audit). Bir o'qituvchiga bir oyga — bitta yozuv."""

    __tablename__ = "salary_payout"
    __table_args__ = (UniqueConstraint("teacher_id", "month", name="uq_salary_payout_month"),)

    id: int | None = Field(default=None, primary_key=True)
    teacher_id: int = Field(foreign_key="user.id", index=True)
    month: str = Field(max_length=7)            # "YYYY-MM"
    amount: int = Field(sa_column=Column(BigInteger, nullable=False))  # so'm
    paid_at: date
    note: str | None = Field(default=None, max_length=200)
    paid_by: int = Field(foreign_key="user.id")
    created_at: datetime


# ---------------------------------------------------------------- 6-bosqich: ota-ona kabineti
class ParentLink(SQLModel, table=True):
    """Ota-ona (akkaunt) ↔ farzand (o'quvchi). Bir ota-onada bir nechta farzand, bir farzandda
    bir nechta ota-ona bo'lishi mumkin. Menejer biriktiradi."""

    __tablename__ = "parent_link"
    __table_args__ = (UniqueConstraint("parent_id", "student_id", name="uq_parent_link"),)

    id: int | None = Field(default=None, primary_key=True)
    parent_id: int = Field(foreign_key="user.id", index=True)
    student_id: int = Field(foreign_key="student_profile.id", index=True)
    created_by: int | None = Field(default=None, foreign_key="user.id")
    created_at: datetime
