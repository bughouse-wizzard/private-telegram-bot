"""add_is_default_field_to_server_squads

Revision ID: add_is_default_field_to_server_squads
Revises: e3c1e0b5b4a7
Create Date: 2024-12-20 16:50:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'add_is_default_field_to_server_squads'
down_revision = 'e3c1e0b5b4a7'
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Добавляем поле is_default в таблицу server_squads
    op.add_column('server_squads', sa.Column('is_default', sa.Boolean(), nullable=False, server_default='false'))


def downgrade() -> None:
    # Удаляем поле is_default из таблицы server_squads
    op.drop_column('server_squads', 'is_default')