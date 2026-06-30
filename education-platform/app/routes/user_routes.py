"""User routes: admin-only user listing and lookups."""

from flask import Blueprint, jsonify, request

from app.models.user import User
from app.utils.decorators import roles_required
from app.utils.exceptions import NotFoundError
from app.utils.validators import validate_pagination

user_bp = Blueprint("users", __name__)


@user_bp.route("", methods=["GET"])
@roles_required("admin")
def list_users():
    """Lists all users. Restricted to admins."""
    page, page_size = validate_pagination(request.args)
    pagination = User.query.order_by(User.created_at.desc()).paginate(
        page=page, per_page=page_size, error_out=False
    )
    return jsonify({
        "users": [u.to_dict() for u in pagination.items],
        "page": page,
        "page_size": page_size,
        "total_items": pagination.total,
        "total_pages": pagination.pages,
    }), 200


@user_bp.route("/<int:user_id>", methods=["GET"])
@roles_required("admin")
def get_user(user_id):
    """Retrieves a single user by id. Restricted to admins."""
    user = User.query.get(user_id)
    if not user:
        raise NotFoundError(f"User with id {user_id} was not found.")
    return jsonify({"user": user.to_dict()}), 200
