"""Lesson model representing a unit of content within a course."""

from datetime import datetime, timezone

from app import db


class Lesson(db.Model):
    """ORM model for lessons that belong to a course."""

    __tablename__ = "lessons"

    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(
        db.Integer, db.ForeignKey("courses.id"), nullable=False, index=True
    )
    title = db.Column(db.String(150), nullable=False)
    content = db.Column(db.Text, nullable=False, default="")
    video_url = db.Column(db.String(255), nullable=True)
    duration_minutes = db.Column(db.Integer, nullable=False, default=0)
    order_index = db.Column(db.Integer, nullable=False, default=0)
    created_at = db.Column(
        db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False
    )

    def to_dict(self) -> dict:
        """Serializes the lesson for JSON API responses."""
        return {
            "id": self.id,
            "course_id": self.course_id,
            "title": self.title,
            "content": self.content,
            "video_url": self.video_url,
            "duration_minutes": self.duration_minutes,
            "order_index": self.order_index,
            "created_at": self.created_at.isoformat(),
        }

    def __repr__(self) -> str:
        return f"<Lesson id={self.id} title={self.title!r} course_id={self.course_id}>"
