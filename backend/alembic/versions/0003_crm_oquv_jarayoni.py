"""CRM 1-bosqich: filial, kurs, xona, guruh, o'quvchi profili, guruhga yozilish

Revision ID: 0003
Revises: 0002
Create Date: 2026-11-28

Bitta «Asosiy filial» yaratiladi — hamma yozuvlar boshidan filialga bog'lanadi.
"""
from typing import Sequence, Union

import sqlalchemy as sa
import sqlmodel
from alembic import op

revision: str = "0003"
down_revision: Union[str, Sequence[str], None] = "0002"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

S = sqlmodel.sql.sqltypes.AutoString
DT = sqlmodel.sql.sqltypes.UTCDateTime


def upgrade() -> None:
    op.create_table(
        "branch",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", S(length=80), nullable=False, unique=True),
        sa.Column("address", S(length=200), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False),
    )
    op.create_table(
        "course",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", S(length=80), nullable=False, unique=True),
        sa.Column("monthly_price", sa.BigInteger(), nullable=False),
        sa.Column("duration_months", sa.Integer(), nullable=False),
        sa.Column("description", S(length=500), nullable=True),
        sa.Column("online_slugs", sa.JSON(), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False),
        sa.Column("created_at", DT(), nullable=False),
    )
    op.create_table(
        "room",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("branch_id", sa.Integer(), sa.ForeignKey("branch.id"), nullable=False),
        sa.Column("name", S(length=40), nullable=False),
        sa.Column("capacity", sa.Integer(), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False),
        sa.UniqueConstraint("branch_id", "name", name="uq_room_branch_name"),
    )
    op.create_index("ix_room_branch_id", "room", ["branch_id"])
    op.create_table(
        "study_group",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("branch_id", sa.Integer(), sa.ForeignKey("branch.id"), nullable=False),
        sa.Column("course_id", sa.Integer(), sa.ForeignKey("course.id"), nullable=False),
        sa.Column("teacher_id", sa.Integer(), sa.ForeignKey("user.id"), nullable=False),
        sa.Column("room_id", sa.Integer(), sa.ForeignKey("room.id"), nullable=True),
        sa.Column("name", S(length=80), nullable=False),
        sa.Column("days", sa.JSON(), nullable=False),
        sa.Column("start_time", S(length=5), nullable=False),
        sa.Column("duration_min", sa.Integer(), nullable=False),
        sa.Column("start_date", sa.Date(), nullable=False),
        sa.Column("end_date", sa.Date(), nullable=True),
        sa.Column("capacity", sa.Integer(), nullable=False),
        sa.Column("status", S(length=12), nullable=False),
        sa.Column("created_at", DT(), nullable=False),
    )
    for c in ("branch_id", "course_id", "teacher_id"):
        op.create_index(f"ix_study_group_{c}", "study_group", [c])
    op.create_table(
        "student_profile",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("user.id"), nullable=True, unique=True),
        sa.Column("branch_id", sa.Integer(), sa.ForeignKey("branch.id"), nullable=False),
        sa.Column("full_name", S(length=120), nullable=False),
        sa.Column("phone", S(length=20), nullable=True),
        sa.Column("birth_date", sa.Date(), nullable=True),
        sa.Column("parent_name", S(length=120), nullable=True),
        sa.Column("parent_phone", S(length=20), nullable=True),
        sa.Column("note", S(length=500), nullable=True),
        sa.Column("status", S(length=12), nullable=False),
        sa.Column("created_at", DT(), nullable=False),
    )
    op.create_index("ix_student_profile_branch_id", "student_profile", ["branch_id"])
    op.create_index("ix_student_profile_full_name", "student_profile", ["full_name"])
    op.create_table(
        "enrollment",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("student_id", sa.Integer(), sa.ForeignKey("student_profile.id"), nullable=False),
        sa.Column("group_id", sa.Integer(), sa.ForeignKey("study_group.id"), nullable=False),
        sa.Column("start_date", sa.Date(), nullable=False),
        sa.Column("end_date", sa.Date(), nullable=True),
        sa.Column("discount_percent", sa.Integer(), nullable=False),
        sa.Column("status", S(length=10), nullable=False),
        sa.Column("left_reason", S(length=200), nullable=True),
        sa.Column("created_at", DT(), nullable=False),
    )
    op.create_index("ix_enrollment_student_id", "enrollment", ["student_id"])
    op.create_index("ix_enrollment_group_id", "enrollment", ["group_id"])
    op.execute("INSERT INTO branch (name, is_active) VALUES ('Asosiy filial', true)")


def downgrade() -> None:
    for t in ("enrollment", "student_profile", "study_group", "room", "course", "branch"):
        op.drop_table(t)
