"""Enrollment service: business logic for students joining/progressing courses."""

from app import db
from app.models.enrollment import Enrollment
from app.services.course_service import CourseService
from app.utils.exceptions import ConflictError, NotFoundError, ValidationError


class EnrollmentService:
    """Encapsulates enrollment creation and progress tracking."""

    @staticmethod
    def enroll_student(student_id: int, course_id: int) -> Enrollment:
        """Enrolls a student in a course, preventing duplicate enrollments."""
        course = CourseService.get_course_or_404(course_id)
        if not course.is_published:
            raise ValidationError("Cannot enroll in an unpublished course.")

        existing = Enrollment.query.filter_by(
            student_id=student_id, course_id=course_id
        ).first()
        if existing:
            raise ConflictError("Student is already enrolled in this course.")

        enrollment = Enrollment(student_id=student_id, course_id=course_id)
        db.session.add(enrollment)
        db.session.commit()
        return enrollment

    @staticmethod
    def list_for_student(student_id: int):
        """Returns all enrollments belonging to a student."""
        return Enrollment.query.filter_by(student_id=student_id).all()

    @staticmethod
    def update_progress(enrollment_id: int, student_id: int, progress_percent: float) -> Enrollment:
        """Updates a student's progress percentage for a course they're enrolled in."""
        enrollment = Enrollment.query.get(enrollment_id)
        if not enrollment:
            raise NotFoundError(f"Enrollment with id {enrollment_id} was not found.")
        if enrollment.student_id != student_id:
            raise NotFoundError("Enrollment not found for this student.")

        try:
            value = float(progress_percent)
        except (TypeError, ValueError):
            raise ValidationError("progress_percent must be a number.")
        if not (0 <= value <= 100):
            raise ValidationError("progress_percent must be between 0 and 100.")

        enrollment.progress_percent = value
        db.session.commit()
        return enrollment
