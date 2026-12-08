"""CRM 5-bosqich: o'qituvchi maoshi (foiz va to'lov)

Revision ID: 0007
Revises: 0006
Create Date: 2026-12-08
"""
from typing import Sequence, Union

import sqlalchemy as sa
import sqlmodel
from alembic import op

revision: str = "0007"
down_revision: Union[str, Sequence[str], None] = "0006"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

S = sqlmodel.sql.sqltypes.AutoString
DT = sqlmodel.sql.sqltypes.UTCDateTime


def upgrade() -> None:
    op.create_table(
        "salary_rate",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("teacher_id", sa.Integer(), sa.ForeignKey("user.id"), nullable=False),
        sa.Column("percent", sa.Integer(), nullable=False),
        sa.Column("effective_from", sa.Date(), nullable=False),
        sa.Column("created_by", sa.Integer(), sa.ForeignKey("user.id"), nullable=True),
        sa.Column("created_at", DT(), nullable=False),
    )
    op.create_index("ix_salary_rate_teacher_id", "salary_rate", ["teacher_id"])
    op.create_table(
        "salary_payout",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("teacher_id", sa.Integer(), sa.ForeignKey("user.id"), nullable=False),
        sa.Column("month", S(length=7), nullable=False),
        sa.Column("amount", sa.BigInteger(), nullable=False),
        sa.Column("paid_at", sa.Date(), nullable=False),
        sa.Column("note", S(length=200), nullable=True),
        sa.Column("paid_by", sa.Integer(), sa.ForeignKey("user.id"), nullable=False),
        sa.Column("created_at", DT(), nullable=False),
        sa.UniqueConstraint("teacher_id", "month", name="uq_salary_payout_month"),
    )
    op.create_index("ix_salary_payout_teacher_id", "salary_payout", ["teacher_id"])


def downgrade() -> None:
    op.drop_table("salary_payout")
    op.drop_table("salary_rate")
