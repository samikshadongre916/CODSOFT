"""remove unique constraint from task title

Revision ID: 145f48eca040
Revises: e94d2057cb19
Create Date: 2027-01-02 20:20:42.147661

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '145f48eca040'
down_revision: Union[str, Sequence[str], None] = 'e94d2057cb19'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
