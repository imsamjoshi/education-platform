"""Authentication service: registration and login business logic."""

from app import db
from app.models.user import User, UserRole
from app.utils.exceptions import ConflictError, AuthenticationError, ValidationError
from app.utils.validators import validate_email, validate_password_strength


class AuthService:
    """Encapsulates user registration and credential verification logic."""

    @staticmethod
    def register_user(full_name: str, email: str, password: str, role: str) -> User:
        """
        Creates a new user account.

        Raises:
            ValidationError: if the role is not recognized.
            ConflictError: if the email is already registered.
        """
        normalized_email = validate_email(email)
        validate_password_strength(password)

        if role not in (r.value for r in UserRole):
            raise ValidationError(
                f"Role must be one of: {', '.join(r.value for r in UserRole)}"
            )

        existing = User.query.filter_by(email=normalized_email).first()
        if existing:
            raise ConflictError("An account with this email already exists.")

        user = User(full_name=full_name.strip(), email=normalized_email, role=UserRole(role))
        user.set_password(password)

        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def authenticate(email: str, password: str) -> User:
        """
        Validates credentials and returns the matching user.

        Raises:
            AuthenticationError: if the email/password combination is invalid.
        """
        normalized_email = validate_email(email)
        user = User.query.filter_by(email=normalized_email).first()

        if not user or not user.check_password(password):
            raise AuthenticationError("Invalid email or password.")

        return user
