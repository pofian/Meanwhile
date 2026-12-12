import enum
import uuid

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import UniqueConstraint, CheckConstraint

db = SQLAlchemy()


class CommunityRole(enum.Enum):
    OWNER = "OWNER"
    MODERATOR = "MODERATOR"
    MEMBER = "MEMBER"
    READER = "READER"


class Community(db.Model):
    __tablename__ = "communities"

    id = db.Column(db.Uuid, primary_key=True, default=uuid.uuid4)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.Text, nullable=True)
    created_at = db.Column(
        db.DateTime(timezone=True),
        server_default=db.func.now(),
        nullable=False,
    )


class Membership(db.Model):
    __tablename__ = "memberships"

    id = db.Column(db.Uuid, primary_key=True, default=uuid.uuid4)

    community_id = db.Column(
        db.Uuid,
        db.ForeignKey("communities.id", ondelete="CASCADE"),
        nullable=False,
    )

    user_id = db.Column(db.String(255), nullable=False)

    role = db.Column(
        db.Enum(
            CommunityRole,
            native_enum=False,
            create_constraint=False,
            length=20,
        ),
        nullable=False,
        default=CommunityRole.MEMBER,
    )

    joined_at = db.Column(
        db.DateTime(timezone=True),
        server_default=db.func.now(),
        nullable=False,
    )

    __table_args__ = (
        UniqueConstraint(
            "community_id",
            "user_id",
            name="uq_community_user",
        ),
        CheckConstraint(
            "role IN ('OWNER', 'MODERATOR', 'MEMBER', 'READER')",
            name="chk_membership_role",
        ),
    )
