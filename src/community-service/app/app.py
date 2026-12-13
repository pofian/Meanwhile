import sys
from pathlib import Path

from flask import Flask, jsonify
from sqlalchemy import text

from config import Config
from models import db, Community, Membership
from routes import community_bp

SRC_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(SRC_ROOT))

from shared.auth import require_auth
from flask import g

from database.schema_validator import validate_schema


app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

app.register_blueprint(community_bp)

with app.app_context():
    validate_schema(
        db.engine,
        db.metadata,
        {"communities", "memberships"},
    )


@app.route("/auth/me", methods=["GET"])
@require_auth
def current_user():
    return jsonify(g.current_user), 200


@app.route("/health", methods=["GET"])
def health():
    try:
        db.session.execute(text("SELECT 1"))

        return jsonify({
            "status": "ok",
            "database": "connected"
        }), 200

    except Exception:
        db.session.rollback()

        return jsonify({
            "status": "error",
            "database": "disconnected"
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
