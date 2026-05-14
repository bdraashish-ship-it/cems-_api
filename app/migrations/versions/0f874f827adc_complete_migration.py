"""Complete migration

Revision ID: 0f874f827adc
Revises: 7a9c3e4bea1a
Create Date: 2026-05-10 17:01:09.873953

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0f874f827adc'
down_revision: Union[str, Sequence[str], None] = '7a9c3e4bea1a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
