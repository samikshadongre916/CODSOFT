"""remove unique constraint from task title

Revision ID: e94d2057cb19
Revises: adc93984888c
Create Date: 2027-01-02 20:18:20.718006

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e94d2057cb19'
down_revision: Union[str, Sequence[str], None] = 'adc93984888c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None



def upgrade() -> None:
    with op.batch_alter_table(
        "tasks",
        naming_convention={
            "uq": "uq_%(table_name)s_%(column_0_name)s"
        }
    ) as batch_op:
        batch_op.drop_constraint("uq_tasks_title", type_="unique")


def downgrade() -> None:
    with op.batch_alter_table(
        "tasks",
        naming_convention={
            "uq": "uq_%(table_name)s_%(column_0_name)s"
        }
    ) as batch_op:
        batch_op.create_unique_constraint("uq_tasks_title", ["title"])