from flask import Blueprint, request, jsonify
from sqlalchemy.exc import IntegrityError
from uuid import UUID

from models import db, Post

content_bp = Blueprint("content", __name__)


@content_bp.route("/posts", methods=["POST"])
def create_post():
    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON body"}), 400

    community_id = data.get("community_id")
    author_id = data.get("author_id")
    title = data.get("title")
    content = data.get("content")

    if not all([community_id, author_id, title, content]):
        return jsonify({"error": "Missing required fields"}), 400

    try:
        community_id = UUID(community_id)
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid community ID"}), 400

    post = Post(
        community_id=community_id,
        author_id=author_id,
        title=title,
        content=content,
    )

    db.session.add(post)
    db.session.commit()

    return jsonify({
        "id": str(post.id),
        "community_id": str(post.community_id),
        "author_id": post.author_id,
        "title": post.title,
        "content": post.content,
    }), 201


@content_bp.route("/posts", methods=["GET"])
def get_posts():
    posts = Post.query.order_by(Post.created_at.desc()).all()

    return jsonify([
        {
            "id": str(post.id),
            "community_id": str(post.community_id),
            "author_id": post.author_id,
            "title": post.title,
            "content": post.content,
            "created_at": post.created_at.isoformat(),
        }
        for post in posts
    ]), 200


@content_bp.route("/posts/<uuid:post_id>", methods=["GET"])
def get_post(post_id):
    post = db.session.get(Post, post_id)

    if post is None:
        return jsonify({"error": "Post not found"}), 404

    return jsonify({
        "id": str(post.id),
        "community_id": str(post.community_id),
        "author_id": post.author_id,
        "title": post.title,
        "content": post.content,
        "created_at": post.created_at.isoformat(),
    }), 200
