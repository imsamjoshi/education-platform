"""Authentication routes: register, login, refresh, and current-user info."""

from flask import Blueprint, jsonify, request
from flask_jwt_extended import (
    create_access_token,
    create_refresh_token,
    get_jwt_identity,
    jwt_required,
)

from app.services.auth_service import AuthService
from app.utils.validators import require_fields

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["POST"])
def register():
    """
    Registers a new user.

    Body: { "full_name": str, "email": str, "password": str, "role": "student"|"instructor" }
    """
    data = request.get_json(silent=True) or {}
    require_fields(data, ["full_name", "email", "password", "role"])

    user = AuthService.register_user(
        full_name=data["full_name"],
        email=data["email"],
        password=data["password"],
        role=data["role"],
    )
    return jsonify({"message": "User registered successfully.", "user": user.to_dict()}), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    """
    Authenticates a user and issues JWT access/refresh tokens.

    Body: { "email": str, "password": str }
    """
    data = request.get_json(silent=True) or {}
    require_fields(data, ["email", "password"])

    user = AuthService.authenticate(data["email"], data["password"])

    additional_claims = {"role": user.role.value}
    access_token = create_access_token(identity=str(user.id), additional_claims=additional_claims)
    refresh_token = create_refresh_token(identity=str(user.id), additional_claims=additional_claims)

    return jsonify({
        "message": "Login successful.",
        "access_token": access_token,
        "refresh_token": refresh_token,
        "user": user.to_dict(),
    }), 200


@auth_bp.route("/refresh", methods=["POST"])
@jwt_required(refresh=True)
def refresh():
    """Issues a new access token from a valid refresh token."""
    identity = get_jwt_identity()
    new_access_token = create_access_token(identity=identity)
    return jsonify({"access_token": new_access_token}), 200


@auth_bp.route("/me", methods=["GET"])
@jwt_required()
def me():
    """Returns the currently authenticated user's profile."""
    from app.models.user import User

    user_id = int(get_jwt_identity())
    user = User.query.get_or_404(user_id)
    return jsonify({"user": user.to_dict()}), 200
