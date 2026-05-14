"""Add description column to role

Revision ID: 4af1def92869
Revises: a350bf675440
Create Date: 2026-02-08 20:56:58.414885

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4af1def92869'
down_revision: Union[str, Sequence[str], None] = 'a350bf675440'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("role_tb", sa.Column("description", sa.String(length=200), nullable=True))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
