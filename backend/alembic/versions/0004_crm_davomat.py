"""CRM 2-bosqich: darslar va davomat

Revision ID: 0004
Revises: 0003
Create Date: 2026-11-28
"""
from typing import Sequence, Union

import sqlalchemy as sa
import sqlmodel
from alembic import op

revision: str = "0004"
down_revision: Union[str, Sequence[str], None] = "0003"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

S = sqlmodel.sql.sqltypes.AutoString
DT = sqlmodel.sql.sqltypes.UTCDateTime


def upgrade() -> None:
    op.create_table(
        "group_session",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("group_id", sa.Integer(), sa.ForeignKey("study_group.id"), nullable=False),
        sa.Column("date", sa.Date(), nullable=False),
        sa.Column("status", S(length=10), nullable=False),
        sa.Column("topic", S(length=200), nullable=True),
        sa.Column("note", S(length=300), nullable=True),
        sa.Column("updated_by", sa.Integer(), sa.ForeignKey("user.id"), nullable=True),
        sa.Column("updated_at", DT(), nullable=False),
        sa.UniqueConstraint("group_id", "date", name="uq_group_session_day"),
    )
    op.create_index("ix_group_session_group_id", "group_session", ["group_id"])
    op.create_table(
        "attendance",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("session_id", sa.Integer(), sa.ForeignKey("group_session.id"), nullable=False),
        sa.Column("student_id", sa.Integer(), sa.ForeignKey("student_profile.id"), nullable=False),
        sa.Column("status", S(length=8), nullable=False),
        sa.Column("grade", sa.Integer(), nullable=True),
        sa.Column("comment", S(length=200), nullable=True),
        sa.Column("marked_by", sa.Integer(), sa.ForeignKey("user.id"), nullable=True),
        sa.Column("marked_at", DT(), nullable=False),
        sa.UniqueConstraint("session_id", "student_id", name="uq_attendance_student"),
    )
    op.create_index("ix_attendance_session_id", "attendance", ["session_id"])
    op.create_index("ix_attendance_student_id", "attendance", ["student_id"])


def downgrade() -> None:
    op.drop_table("attendance")
    op.drop_table("group_session")
