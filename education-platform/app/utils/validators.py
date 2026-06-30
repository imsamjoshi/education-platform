"""
Reusable input validation helpers.

Centralizing validation logic avoids duplicating regexes/checks across
route handlers and keeps each validator unit-testable in isolation.
"""

import re

from app.utils.exceptions import ValidationError

EMAIL_REGEX = re.compile(r"^[\w\.\+\-]+@[\w\-]+\.[a-zA-Z]{2,}$")


def require_fields(data: dict, fields: list[str]) -> None:
    """Raises ValidationError if any required field is missing or empty."""
    if not isinstance(data, dict):
        raise ValidationError("Request body must be a JSON object.")
    missing = [f for f in fields if data.get(f) in (None, "")]
    if missing:
        raise ValidationError(f"Missing required field(s): {', '.join(missing)}")


def validate_email(email: str) -> str:
    """Validates email format and returns it normalized (lowercased/trimmed)."""
    if not isinstance(email, str) or not EMAIL_REGEX.match(email.strip()):
        raise ValidationError("Invalid email address format.")
    return email.strip().lower()


def validate_password_strength(password: str) -> None:
    """
    Enforces a minimum password policy:
    at least 8 characters, one letter, and one digit.
    """
    if not isinstance(password, str) or len(password) < 8:
        raise ValidationError("Password must be at least 8 characters long.")
    if not re.search(r"[A-Za-z]", password) or not re.search(r"\d", password):
        raise ValidationError("Password must contain both letters and numbers.")


def validate_positive_number(value, field_name: str) -> float:
    """Validates that a value is a non-negative number."""
    try:
        number = float(value)
    except (TypeError, ValueError):
        raise ValidationError(f"{field_name} must be a number.")
    if number < 0:
        raise ValidationError(f"{field_name} cannot be negative.")
    return number


def validate_pagination(args, default_size: int = 10, max_size: int = 100):
    """Parses and validates 'page' and 'page_size' query parameters."""
    try:
        page = int(args.get("page", 1))
        page_size = int(args.get("page_size", default_size))
    except (TypeError, ValueError):
        raise ValidationError("'page' and 'page_size' must be integers.")

    if page < 1:
        raise ValidationError("'page' must be 1 or greater.")
    if page_size < 1 or page_size > max_size:
        raise ValidationError(f"'page_size' must be between 1 and {max_size}.")
    return page, page_size
