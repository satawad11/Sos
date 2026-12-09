"""deduplicate LINE webhook redeliveries

Revision ID: 0004
Revises: 0003
"""
from alembic import op
import sqlalchemy as sa
from app.migrations import util

revision = "0004"
down_revision = "0003"
branch_labels = None
depends_on = None

TS = sa.DateTime(timezone=True)


def upgrade() -> None:
    if not util.has_table("sos_line_webhook_events"):
        op.create_table(
            "sos_line_webhook_events",
            sa.Column("event_id", sa.String(128), primary_key=True),
            sa.Column("received_at", TS, nullable=False),
        )
    util.create_index("ix_sos_line_webhook_events_received_at", "sos_line_webhook_events", ["received_at"])


def downgrade() -> None:
    if util.has_table("sos_line_webhook_events"):
        util.drop_index("ix_sos_line_webhook_events_received_at", "sos_line_webhook_events")
        op.drop_table("sos_line_webhook_events")
