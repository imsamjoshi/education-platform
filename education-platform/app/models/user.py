"""
User model.

Represents both students and instructors. Role-based access control is
implemented via the `role` column ('student', 'instructor', 'admin').
"""

import enum
from datetime import datetime, timezone

from werkzeug.security import generate_password_hash, check_password_hash

from app import db


class UserRole(str, enum.Enum):
    STUDENT = "student"
    INSTRUCTOR = "instructor"
    ADMIN = "admin"


class User(db.Model):
    """ORM model for application users."""

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(
        db.Enum(UserRole), nullable=False, default=UserRole.STUDENT
    )
    created_at = db.Column(
        db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False
    )

    # Courses authored by this user (if instructor).
    courses = db.relationship(
        "Course", backref="instructor", lazy="dynamic", cascade="all, delete-orphan"
    )
    enrollments = db.relationship(
        "Enrollment", backref="student", lazy="dynamic", cascade="all, delete-orphan"
    )

    def set_password(self, raw_password: str) -> None:
        """Hashes and stores the user's password. Never store plaintext."""
        self.password_hash = generate_password_hash(raw_password)

    def check_password(self, raw_password: str) -> bool:
        """Verifies a plaintext password against the stored hash."""
        return check_password_hash(self.password_hash, raw_password)

    def to_dict(self) -> dict:
        """Serializes the user for JSON API responses (no password hash)."""
        return {
            "id": self.id,
            "full_name": self.full_name,
            "email": self.email,
            "role": self.role.value,
            "created_at": self.created_at.isoformat(),
        }

    def __repr__(self) -> str:
        return f"<User id={self.id} email={self.email} role={self.role.value}>"
