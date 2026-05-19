from flask import Flask, jsonify
from flask_pymongo import PyMongo
import os

mongo = PyMongo()

def create_app():
    app = Flask(__name__)
    app.config.from_object('app.config.Config')

    from datetime import timedelta
    # Initialize PyMongo
    mongo.init_app(app)

    # Session & Cookie Configuration
    app.config.update(
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=False  # Set to True in production with HTTPS
    )

    # Ensure upload folder exists
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    # Register Blueprints
    from app.routes.auth_routes import auth_bp
    from app.routes.main_routes import main_bp
    from app.routes.prediction_routes import prediction_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(prediction_bp)

    # Database Test Route
    @app.route("/test-db")
    def test_db():
        try:
            mongo.db.test.insert_one({"status": "working"})
            return "MongoDB Connected Successfully"
        except Exception as e:
            return f"Database Connection Error: {str(e)}", 500

    return app
