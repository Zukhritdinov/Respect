"""CRM 3-bosqich: to'lovlar; a'zolikka narx va belgilangan chegirma

Revision ID: 0005
Revises: 0004
Create Date: 2026-11-28

Mavjud a'zoliklarga yozilgan paytdagi narx sifatida kursning hozirgi narxi qo'yiladi.
"""
from typing import Sequence, Union

import sqlalchemy as sa
import sqlmodel
from alembic import op

revision: str = "0005"
down_revision: Union[str, Sequence[str], None] = "0004"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

S = sqlmodel.sql.sqltypes.AutoString
DT = sqlmodel.sql.sqltypes.UTCDateTime


def upgrade() -> None:
    with op.batch_alter_table("enrollment") as b:
        b.add_column(sa.Column("monthly_price", sa.BigInteger(), nullable=True))
        b.add_column(sa.Column("discount_amount", sa.BigInteger(), nullable=False, server_default="0"))
    op.execute("UPDATE enrollment SET monthly_price = (SELECT c.monthly_price FROM study_group g JOIN course c ON c.id = g.course_id "
               "WHERE g.id = enrollment.group_id)")
    op.create_table(
        "payment",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("student_id", sa.Integer(), sa.ForeignKey("student_profile.id"), nullable=False),
        sa.Column("amount", sa.BigInteger(), nullable=False),
        sa.Column("method", S(length=10), nullable=False),
        sa.Column("paid_at", sa.Date(), nullable=False),
        sa.Column("note", S(length=200), nullable=True),
        sa.Column("received_by", sa.Integer(), sa.ForeignKey("user.id"), nullable=False),
        sa.Column("created_at", DT(), nullable=False),
        sa.Column("voided_at", DT(), nullable=True),
        sa.Column("voided_by", sa.Integer(), sa.ForeignKey("user.id"), nullable=True),
        sa.Column("void_reason", S(length=200), nullable=True),
    )
    op.create_index("ix_payment_student_id", "payment", ["student_id"])
    op.create_index("ix_payment_paid_at", "payment", ["paid_at"])


def downgrade() -> None:
    op.drop_table("payment")
    with op.batch_alter_table("enrollment") as b:
        b.drop_column("discount_amount")
        b.drop_column("monthly_price")
