"""rename user name to username

Revision ID: adc93984888c
Revises: 80f60e21bf9f
Create Date: 2027-01-02 19:30:38.923939

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'adc93984888c'
down_revision: Union[str, Sequence[str], None] = '80f60e21bf9f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table("users") as batch_op:
        batch_op.alter_column(
            "name",
            new_column_name="username",
            existing_type=sa.String(),
            existing_nullable=False
        )


def downgrade() -> None:
    with op.batch_alter_table("users") as batch_op:
        batch_op.alter_column(
            "username",
            new_column_name="name",
            existing_type=sa.String(),
            existing_nullable=False
        )
