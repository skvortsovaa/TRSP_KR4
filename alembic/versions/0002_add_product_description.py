"""add product description

Revision ID: 0002_add_product_description
Revises: 0001_create_products_table
Create Date: 2026-05-07 00:01:00

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "0002_add_product_description"
down_revision: Union[str, None] = "0001_create_products_table"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # server_default is needed because two rows already exist after the first migration.
    op.add_column(
        "products",
        sa.Column(
            "description",
            sa.String(length=500),
            nullable=False,
            server_default="Description added by second migration",
        ),
    )


def downgrade() -> None:
    op.drop_column("products", "description")
