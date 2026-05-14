"""Add CEMS core tables

Revision ID: adedf33f6eef
Revises: 4af1def92869
Create Date: 2026-05-09 19:13:37.037937

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'adedf33f6eef'
down_revision: Union[str, Sequence[str], None] = '4af1def92869'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
