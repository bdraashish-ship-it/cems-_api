"""update_models

Revision ID: ea5fa018dc90
Revises: adedf33f6eef
Create Date: 2026-05-10 11:56:24.717948

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ea5fa018dc90'
down_revision: Union[str, Sequence[str], None] = 'adedf33f6eef'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
