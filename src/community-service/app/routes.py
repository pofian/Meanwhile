from flask import Blueprint, request, jsonify
from sqlalchemy.exc import IntegrityError

from models import db, Community, Membership, CommunityRole

community_bp = Blueprint("communities", __name__)

@community_bp.route("/communities", methods=["GET"])
def get_communities():
    communities = Community.query.order_by(Community.created_at.desc()).all()

    return jsonify([
        {
            "id": str(community.id),
            "name": community.name,
            "description": community.description,
            "created_at": community.created_at.isoformat(),
        }
        for community in communities
    ]), 200

@community_bp.route("/communities", methods=["POST"])
def create_community():
    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON body"}), 400

    name = data.get("name")
    owner_id = data.get("owner_id")

    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "Community name is required"}), 400

    if not isinstance(owner_id, str) or not owner_id.strip():
        return jsonify({"error": "Owner ID is required"}), 400

    name = name.strip()
    owner_id = owner_id.strip()

    community = Community(
        name=name,
        description=data.get("description"),
    )

    db.session.add(community)

    try:
        db.session.flush()

        membership = Membership(
            community_id=community.id,
            user_id=owner_id,
            role=CommunityRole.OWNER,
        )

        db.session.add(membership)
        db.session.commit()

    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "Community name already exists"}), 409

    return jsonify({
        "id": str(community.id),
        "name": community.name,
        "description": community.description,
    }), 201

@community_bp.route("/communities/<uuid:community_id>", methods=["GET"])
def get_community(community_id):
    community = db.session.get(Community, community_id)

    if community is None:
        return jsonify({"error": "Community not found"}), 404

    return jsonify({
        "id": str(community.id),
        "name": community.name,
        "description": community.description,
        "created_at": community.created_at.isoformat(),
    }), 200
