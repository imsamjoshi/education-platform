"""Aggregates model imports so `flask db migrate` can discover all tables."""

from app.models.user import User, UserRole  # noqa: F401
from app.models.course import Course  # noqa: F401
from app.models.lesson import Lesson  # noqa: F401
from app.models.enrollment import Enrollment  # noqa: F401
