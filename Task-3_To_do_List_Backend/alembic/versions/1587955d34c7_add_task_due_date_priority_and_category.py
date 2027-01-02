
"""add task due date priority and category

Revision ID: 1587955d34c7
Revises:
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "1587955d34c7"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    with op.batch_alter_table("tasks") as batch_op:

        # Rename existing column instead of deleting its data.
        batch_op.alter_column(
            "user_id",
            new_column_name="owner_id",
            existing_type=sa.Integer()
        )

        batch_op.add_column(
            sa.Column("due_date", sa.Date(), nullable=True)
        )

        batch_op.add_column(
            sa.Column(
                "priority",
                sa.String(),
                nullable=False,
                server_default="medium"
            )
        )

        batch_op.add_column(
            sa.Column("category", sa.String(), nullable=True)
        )

        batch_op.alter_column(
            "is_completed",
            existing_type=sa.Boolean(),
            nullable=False
        )


def downgrade() -> None:

    with op.batch_alter_table("tasks") as batch_op:

        batch_op.drop_column("category")
        batch_op.drop_column("priority")
        batch_op.drop_column("due_date")

        batch_op.alter_column(
            "is_completed",
            existing_type=sa.Boolean(),
            nullable=True
        )

        batch_op.alter_column(
            "owner_id",
            new_column_name="user_id",
            existing_type=sa.Integer()
        )
