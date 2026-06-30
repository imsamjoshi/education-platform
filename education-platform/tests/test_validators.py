"""Unit tests for standalone validator utility functions."""

import pytest

from app.utils.exceptions import ValidationError
from app.utils.validators import (
    require_fields,
    validate_email,
    validate_password_strength,
    validate_positive_number,
)


def test_validate_email_accepts_valid_address():
    assert validate_email("User@Example.com") == "user@example.com"


def test_validate_email_rejects_invalid_address():
    with pytest.raises(ValidationError):
        validate_email("not-an-email")


def test_validate_password_strength_rejects_short_password():
    with pytest.raises(ValidationError):
        validate_password_strength("abc123")


def test_validate_password_strength_rejects_no_digits():
    with pytest.raises(ValidationError):
        validate_password_strength("onlyletters")


def test_validate_password_strength_accepts_valid_password():
    validate_password_strength("ValidPass1")  # should not raise


def test_require_fields_raises_on_missing():
    with pytest.raises(ValidationError):
        require_fields({"a": 1}, ["a", "b"])


def test_require_fields_passes_when_present():
    require_fields({"a": 1, "b": 2}, ["a", "b"])  # should not raise


def test_validate_positive_number_rejects_negative():
    with pytest.raises(ValidationError):
        validate_positive_number(-5, "price")


def test_validate_positive_number_accepts_zero_and_positive():
    assert validate_positive_number(0, "price") == 0.0
    assert validate_positive_number("19.99", "price") == 19.99
