from flask import Flask, jsonify
from sqlalchemy import text

from config import Config
from models import db, Community, Membership
from routes import community_bp

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

app.register_blueprint(community_bp)

with app.app_context():
    db.create_all()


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
