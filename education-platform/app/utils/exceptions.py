"""
Custom exception hierarchy.

Using typed exceptions instead of generic ones lets route handlers map
errors to precise HTTP status codes and lets services raise meaningful,
catchable errors instead of bare strings.
"""


class AppError(Exception):
    """Base class for all application-level errors."""

    status_code = 400

    def __init__(self, message: str, status_code: int = None):
        super().__init__(message)
        self.message = message
        if status_code is not None:
            self.status_code = status_code

    def to_dict(self) -> dict:
        return {"error": self.__class__.__name__, "message": self.message}


class ValidationError(AppError):
    """Raised when input data fails validation rules."""

    status_code = 422


class NotFoundError(AppError):
    """Raised when a requested resource does not exist."""

    status_code = 404


class ConflictError(AppError):
    """Raised when an action conflicts with existing state (e.g. duplicate email)."""

    status_code = 409


class AuthenticationError(AppError):
    """Raised when credentials are invalid or missing."""

    status_code = 401


class AuthorizationError(AppError):
    """Raised when an authenticated user lacks permission for an action."""

    status_code = 403
