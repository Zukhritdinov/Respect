"""CRM 6-bosqich (6A): ota-ona ↔ farzand bog'lanishi

Revision ID: 0008
Revises: 0007
Create Date: 2026-12-09
"""
from typing import Sequence, Union

import sqlalchemy as sa
import sqlmodel
from alembic import op

revision: str = "0008"
down_revision: Union[str, Sequence[str], None] = "0007"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

DT = sqlmodel.sql.sqltypes.UTCDateTime


def upgrade() -> None:
    op.create_table(
        "parent_link",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("parent_id", sa.Integer(), sa.ForeignKey("user.id"), nullable=False),
        sa.Column("student_id", sa.Integer(), sa.ForeignKey("student_profile.id"), nullable=False),
        sa.Column("created_by", sa.Integer(), sa.ForeignKey("user.id"), nullable=True),
        sa.Column("created_at", DT(), nullable=False),
        sa.UniqueConstraint("parent_id", "student_id", name="uq_parent_link"),
    )
    op.create_index("ix_parent_link_parent_id", "parent_link", ["parent_id"])
    op.create_index("ix_parent_link_student_id", "parent_link", ["student_id"])


def downgrade() -> None:
    op.drop_table("parent_link")
