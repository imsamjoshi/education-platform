"""
Application factory for the Education Platform.

This module wires together Flask extensions (SQLAlchemy, JWT, CORS,
logging) and registers blueprints. Using the factory pattern keeps the
app testable (different config per test run) and avoids circular imports.
"""

import logging
import os
from logging.handlers import RotatingFileHandler

from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from werkzeug.exceptions import HTTPException

from config import get_config

# Extensions are instantiated here (not bound to an app yet) so they can
# be imported by models/routes without triggering circular imports.
db = SQLAlchemy()
jwt = JWTManager()
migrate = Migrate()


def create_app(config_name: str = None) -> Flask:
    """
    Application factory.

    Args:
        config_name: One of 'development', 'testing', 'production'.
                     Defaults to the FLASK_ENV environment variable.

    Returns:
        A fully configured Flask application instance.
    """
    app = Flask(__name__)
    app.config.from_object(get_config(config_name))

    _configure_logging(app)

    # Initialize extensions with the app instance.
    db.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)
    CORS(app, resources={r"/api/*": {"origins": app.config.get("CORS_ORIGINS", "*")}})

    _register_blueprints(app)
    _register_error_handlers(app)

    @app.route("/api/health", methods=["GET"])
    def health_check():
        """Simple liveness probe used by deployment platforms."""
        return jsonify({"status": "ok", "service": "education-platform-api"}), 200

    return app


def _register_blueprints(app: Flask) -> None:
    """Registers all route blueprints under the /api prefix."""
    from app.routes.auth_routes import auth_bp
    from app.routes.course_routes import course_bp
    from app.routes.lesson_routes import lesson_bp
    from app.routes.enrollment_routes import enrollment_bp
    from app.routes.user_routes import user_bp

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(course_bp, url_prefix="/api/courses")
    app.register_blueprint(lesson_bp, url_prefix="/api/lessons")
    app.register_blueprint(enrollment_bp, url_prefix="/api/enrollments")
    app.register_blueprint(user_bp, url_prefix="/api/users")


def _register_error_handlers(app: Flask) -> None:
    """Centralized JSON error handling so clients always get consistent errors."""

    from app.utils.exceptions import AppError

    @app.errorhandler(AppError)
    def handle_app_error(error: AppError):
        app.logger.warning("%s: %s", error.__class__.__name__, error.message)
        return jsonify(error.to_dict()), error.status_code

    @app.errorhandler(HTTPException)
    def handle_http_exception(error: HTTPException):
        response = {
            "error": error.name,
            "message": error.description,
            "status_code": error.code,
        }
        return jsonify(response), error.code

    @app.errorhandler(Exception)
    def handle_unexpected_exception(error: Exception):
        app.logger.exception("Unhandled exception: %s", error)
        response = {
            "error": "Internal Server Error",
            "message": "An unexpected error occurred. Please try again later.",
            "status_code": 500,
        }
        return jsonify(response), 500


def _configure_logging(app: Flask) -> None:
    """
    Configures rotating file + console logging.

    Logs are written to logs/app.log (rotated at 1MB, 5 backups) and also
    streamed to the console for local development visibility.
    """
    log_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
    os.makedirs(log_dir, exist_ok=True)

    log_level = logging.DEBUG if app.config.get("DEBUG") else logging.INFO

    file_handler = RotatingFileHandler(
        os.path.join(log_dir, "app.log"), maxBytes=1_000_000, backupCount=5
    )
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )
    file_handler.setFormatter(formatter)
    file_handler.setLevel(log_level)

    app.logger.addHandler(file_handler)
    app.logger.setLevel(log_level)
