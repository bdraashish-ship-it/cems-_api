"""Remove multiple modules and update Project status

Revision ID: 6d5d6076ac46
Revises: b19b64156bb7
Create Date: 2026-05-12 19:57:08.872735

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6d5d6076ac46'
down_revision: Union[str, Sequence[str], None] = 'b19b64156bb7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    conn = op.get_bind()
    inspector = sa.inspect(conn)
    tables = inspector.get_table_names()

    # Disable FK checks to drop tables easily
    op.execute("SET FOREIGN_KEY_CHECKS = 0;")

    to_drop = [
        'transaction_tb',
        'daily_progress_tb',
        'site_issue_tb',
        'project_member_tb',
        'project_status_tb'
    ]

    for table in to_drop:
        if table in tables:
            op.drop_table(table)

    # Update project_tb status_id FK
    if 'project_tb' in tables:
        # Check if project_tb_ibfk_3 exists
        fks = inspector.get_foreign_keys('project_tb')
        fk_names = [fk['name'] for fk in fks if fk['name']]
        
        if 'project_tb_ibfk_3' in fk_names:
             op.drop_constraint('project_tb_ibfk_3', 'project_tb', type_='foreignkey')
        
        op.create_foreign_key(None, 'project_tb', 'status_tb', ['status_id'], ['id'])

    op.execute("SET FOREIGN_KEY_CHECKS = 1;")


def downgrade() -> None:
    pass
