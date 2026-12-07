"""CRM 4-bosqich: arizalar (lidlar) va aloqa tarixi

Revision ID: 0006
Revises: 0005
Create Date: 2026-12-07
"""
from typing import Sequence, Union

import sqlalchemy as sa
import sqlmodel
from alembic import op

revision: str = "0006"
down_revision: Union[str, Sequence[str], None] = "0005"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

S = sqlmodel.sql.sqltypes.AutoString
DT = sqlmodel.sql.sqltypes.UTCDateTime


def upgrade() -> None:
    op.create_table(
        "lead",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("branch_id", sa.Integer(), sa.ForeignKey("branch.id"), nullable=False),
        sa.Column("full_name", S(length=120), nullable=False),
        sa.Column("phone", S(length=20), nullable=False),
        sa.Column("course", S(length=80), nullable=True),
        sa.Column("source", S(length=10), nullable=False),
        sa.Column("status", S(length=10), nullable=False),
        sa.Column("reject_reason", S(length=200), nullable=True),
        sa.Column("student_id", sa.Integer(), sa.ForeignKey("student_profile.id"), nullable=True),
        sa.Column("created_at", DT(), nullable=False),
        sa.Column("updated_at", DT(), nullable=False),
    )
    op.create_index("ix_lead_branch_id", "lead", ["branch_id"])
    op.create_index("ix_lead_phone", "lead", ["phone"])
    op.create_index("ix_lead_status", "lead", ["status"])
    op.create_index("ix_lead_created_at", "lead", ["created_at"])
    op.create_table(
        "lead_note",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("lead_id", sa.Integer(), sa.ForeignKey("lead.id"), nullable=False),
        sa.Column("author_id", sa.Integer(), sa.ForeignKey("user.id"), nullable=True),
        sa.Column("text", S(length=500), nullable=False),
        sa.Column("created_at", DT(), nullable=False),
    )
    op.create_index("ix_lead_note_lead_id", "lead_note", ["lead_id"])


def downgrade() -> None:
    op.drop_table("lead_note")
    op.drop_table("lead")
