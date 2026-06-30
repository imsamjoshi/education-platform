"""Course model representing a single course owned by an instructor."""

from datetime import datetime, timezone

from app import db


class Course(db.Model):
    """ORM model for courses."""

    __tablename__ = "courses"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False, default="")
    category = db.Column(db.String(80), nullable=False, default="General")
    price = db.Column(db.Float, nullable=False, default=0.0)
    is_published = db.Column(db.Boolean, nullable=False, default=False)
    instructor_id = db.Column(
        db.Integer, db.ForeignKey("users.id"), nullable=False, index=True
    )
    created_at = db.Column(
        db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False
    )
    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    lessons = db.relationship(
        "Lesson",
        backref="course",
        lazy="dynamic",
        cascade="all, delete-orphan",
        order_by="Lesson.order_index",
    )
    enrollments = db.relationship(
        "Enrollment", backref="course", lazy="dynamic", cascade="all, delete-orphan"
    )

    def to_dict(self, include_lessons: bool = False) -> dict:
        """Serializes the course. Optionally nests lesson summaries."""
        data = {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "category": self.category,
            "price": self.price,
            "is_published": self.is_published,
            "instructor_id": self.instructor_id,
            "lesson_count": self.lessons.count(),
            "enrollment_count": self.enrollments.count(),
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }
        if include_lessons:
            data["lessons"] = [lesson.to_dict() for lesson in self.lessons]
        return data

    def __repr__(self) -> str:
        return f"<Course id={self.id} title={self.title!r}>"
