"""Lesson service: business logic for managing lessons within a course."""

from app import db
from app.models.lesson import Lesson
from app.services.course_service import CourseService
from app.utils.exceptions import NotFoundError, AuthorizationError, ValidationError


class LessonService:
    """Encapsulates CRUD logic for lessons, enforcing course ownership."""

    @staticmethod
    def add_lesson(course_id: int, requester_id: int, title: str, content: str,
                    video_url: str, duration_minutes: int) -> Lesson:
        """Adds a new lesson to a course. Only the course owner may add lessons."""
        course = CourseService.get_course_or_404(course_id)
        if course.instructor_id != requester_id:
            raise AuthorizationError("Only the owning instructor can add lessons.")
        if not title or not title.strip():
            raise ValidationError("Lesson title is required.")

        next_order = course.lessons.count()
        lesson = Lesson(
            course_id=course_id,
            title=title.strip(),
            content=content or "",
            video_url=video_url,
            duration_minutes=max(0, int(duration_minutes or 0)),
            order_index=next_order,
        )
        db.session.add(lesson)
        db.session.commit()
        return lesson

    @staticmethod
    def get_lesson_or_404(lesson_id: int) -> Lesson:
        """Fetches a lesson by id or raises NotFoundError."""
        lesson = Lesson.query.get(lesson_id)
        if not lesson:
            raise NotFoundError(f"Lesson with id {lesson_id} was not found.")
        return lesson

    @staticmethod
    def update_lesson(lesson_id: int, requester_id: int, updates: dict) -> Lesson:
        """Updates a lesson. Only the owning instructor of the parent course may edit."""
        lesson = LessonService.get_lesson_or_404(lesson_id)
        if lesson.course.instructor_id != requester_id:
            raise AuthorizationError("Only the owning instructor can modify this lesson.")

        if "title" in updates and updates["title"]:
            lesson.title = updates["title"].strip()
        if "content" in updates:
            lesson.content = updates["content"] or ""
        if "video_url" in updates:
            lesson.video_url = updates["video_url"]
        if "duration_minutes" in updates:
            lesson.duration_minutes = max(0, int(updates["duration_minutes"] or 0))

        db.session.commit()
        return lesson

    @staticmethod
    def delete_lesson(lesson_id: int, requester_id: int) -> None:
        """Deletes a lesson. Only the owning instructor may delete."""
        lesson = LessonService.get_lesson_or_404(lesson_id)
        if lesson.course.instructor_id != requester_id:
            raise AuthorizationError("Only the owning instructor can delete this lesson.")
        db.session.delete(lesson)
        db.session.commit()
