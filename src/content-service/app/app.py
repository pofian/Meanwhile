from flask import Flask, jsonify
from sqlalchemy import text

from models import db, Post
from config import Config
from routes import content_bp

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
app.register_blueprint(content_bp)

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
    except Exception as error:
        return jsonify({
            "status": "error",
            "database": "disconnected",
            "error": str(error)
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
