import uuid

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Post(db.Model):
    __tablename__ = "posts"

    id = db.Column(db.Uuid, primary_key=True, default=uuid.uuid4)

    community_id = db.Column(
        db.Uuid,
        nullable=False,
    )

    author_id = db.Column(
        db.String(255),
        nullable=False,
    )

    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)

    created_at = db.Column(
        db.DateTime(timezone=True),
        server_default=db.func.now(),
        nullable=False,
    )

    updated_at = db.Column(
        db.DateTime(timezone=True),
        server_default=db.func.now(),
        onupdate=db.func.now(),
        nullable=False,
    )

    def __init__(self, community_id, author_id, title, content):
        self.community_id = community_id
        self.author_id = author_id
        self.title = title
        self.content = content
