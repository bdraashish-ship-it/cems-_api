"""Add description column to role

Revision ID: a350bf675440
Revises: 
Create Date: 2026-02-08 20:55:13.331274

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a350bf675440'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column("role_tb", sa.Column("description", sa.String(length=200), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    pass
