"""Decorators implementing role-based access control (RBAC) for routes."""

from functools import wraps

from flask import jsonify
from flask_jwt_extended import get_jwt, verify_jwt_in_request

from app.utils.exceptions import AuthorizationError


def roles_required(*allowed_roles: str):
    """
    Route decorator that restricts access to users whose JWT claims
    contain one of the allowed roles.

    Usage:
        @roles_required("instructor", "admin")
        def create_course(): ...
    """

    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request()
            claims = get_jwt()
            user_role = claims.get("role")
            if user_role not in allowed_roles:
                raise AuthorizationError(
                    f"This action requires one of the following roles: {', '.join(allowed_roles)}."
                )
            return fn(*args, **kwargs)

        return wrapper

    return decorator
