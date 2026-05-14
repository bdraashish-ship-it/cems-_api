"""Remove Equipment and Manpower tables

Revision ID: b19b64156bb7
Revises: a66b7c4cc93c
Create Date: 2026-05-12 19:47:14.508516

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b19b64156bb7'
down_revision: Union[str, Sequence[str], None] = 'a66b7c4cc93c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Drop tables that might still exist
    # Manpower documents might already be dropped
    conn = op.get_bind()
    inspector = sa.inspect(conn)
    tables = inspector.get_table_names()
    
    if 'manpower_documents_tb' in tables:
        op.drop_table('manpower_documents_tb')
        
    if 'manpower_tb' in tables:
        op.drop_table('manpower_tb')
        
    if 'equipment_tb' in tables:
        op.drop_table('equipment_tb')


def downgrade() -> None:
    pass
