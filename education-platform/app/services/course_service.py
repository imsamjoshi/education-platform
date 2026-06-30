"""Course service: encapsulates all course-related business logic."""

from app import db
from app.models.course import Course
from app.utils.exceptions import NotFoundError, AuthorizationError, ValidationError
from app.utils.validators import validate_positive_number


class CourseService:
    """Business logic for creating, reading, updating and deleting courses."""

    @staticmethod
    def create_course(instructor_id: int, title: str, description: str,
                       category: str, price) -> Course:
        """Creates a new course owned by the given instructor."""
        if not title or not title.strip():
            raise ValidationError("Course title is required.")
        validated_price = validate_positive_number(price, "price")

        course = Course(
            title=title.strip(),
            description=(description or "").strip(),
            category=(category or "General").strip(),
            price=validated_price,
            instructor_id=instructor_id,
        )
        db.session.add(course)
        db.session.commit()
        return course

    @staticmethod
    def get_course_or_404(course_id: int) -> Course:
        """Fetches a course by id or raises NotFoundError."""
        course = Course.query.get(course_id)
        if not course:
            raise NotFoundError(f"Course with id {course_id} was not found.")
        return course

    @staticmethod
    def list_courses(page: int, page_size: int, category: str = None,
                      published_only: bool = True):
        """Returns a paginated, optionally filtered list of courses."""
        query = Course.query
        if published_only:
            query = query.filter_by(is_published=True)
        if category:
            query = query.filter(Course.category.ilike(f"%{category}%"))

        pagination = query.order_by(Course.created_at.desc()).paginate(
            page=page, per_page=page_size, error_out=False
        )
        return pagination

    @staticmethod
    def update_course(course_id: int, requester_id: int, updates: dict) -> Course:
        """Updates a course's mutable fields. Only the owning instructor may update."""
        course = CourseService.get_course_or_404(course_id)
        if course.instructor_id != requester_id:
            raise AuthorizationError("Only the owning instructor can modify this course.")

        if "title" in updates and updates["title"]:
            course.title = updates["title"].strip()
        if "description" in updates:
            course.description = (updates["description"] or "").strip()
        if "category" in updates and updates["category"]:
            course.category = updates["category"].strip()
        if "price" in updates:
            course.price = validate_positive_number(updates["price"], "price")
        if "is_published" in updates:
            course.is_published = bool(updates["is_published"])

        db.session.commit()
        return course

    @staticmethod
    def delete_course(course_id: int, requester_id: int) -> None:
        """Deletes a course. Only the owning instructor may delete."""
        course = CourseService.get_course_or_404(course_id)
        if course.instructor_id != requester_id:
            raise AuthorizationError("Only the owning instructor can delete this course.")
        db.session.delete(course)
        db.session.commit()
