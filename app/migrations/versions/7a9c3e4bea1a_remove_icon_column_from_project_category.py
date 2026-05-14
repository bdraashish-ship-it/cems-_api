"""remove_icon_column_from_project_category

Revision ID: 7a9c3e4bea1a
Revises: ea5fa018dc90
Create Date: 2026-05-10 13:08:45.134689

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7a9c3e4bea1a'
down_revision: Union[str, Sequence[str], None] = 'ea5fa018dc90'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.drop_column('project_category_tb', 'icon')


def downgrade() -> None:
    """Downgrade schema."""
    op.add_column('project_category_tb', sa.Column('icon', sa.String(length=50), nullable=True))
