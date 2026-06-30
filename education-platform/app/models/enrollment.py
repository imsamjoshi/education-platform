"""Enrollment model linking students to the courses they have joined."""

from datetime import datetime, timezone

from app import db


class Enrollment(db.Model):
    """ORM model representing a student's enrollment in a course."""

    __tablename__ = "enrollments"
    __table_args__ = (
        db.UniqueConstraint("student_id", "course_id", name="uq_student_course"),
    )

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(
        db.Integer, db.ForeignKey("users.id"), nullable=False, index=True
    )
    course_id = db.Column(
        db.Integer, db.ForeignKey("courses.id"), nullable=False, index=True
    )
    progress_percent = db.Column(db.Float, nullable=False, default=0.0)
    enrolled_at = db.Column(
        db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False
    )

    def to_dict(self) -> dict:
        """Serializes the enrollment record for JSON API responses."""
        return {
            "id": self.id,
            "student_id": self.student_id,
            "course_id": self.course_id,
            "progress_percent": self.progress_percent,
            "enrolled_at": self.enrolled_at.isoformat(),
        }

    def __repr__(self) -> str:
        return (
            f"<Enrollment student_id={self.student_id} "
            f"course_id={self.course_id} progress={self.progress_percent}>"
        )
