"""Course routes: list, create, retrieve, update, delete."""

from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity, jwt_required

from app.services.course_service import CourseService
from app.utils.decorators import roles_required
from app.utils.validators import require_fields, validate_pagination

course_bp = Blueprint("courses", __name__)


@course_bp.route("", methods=["GET"])
def list_courses():
    """
    Lists published courses with pagination and optional category filter.

    Query params: page, page_size, category
    """
    page, page_size = validate_pagination(request.args)
    category = request.args.get("category")

    pagination = CourseService.list_courses(page, page_size, category=category)
    return jsonify({
        "courses": [c.to_dict() for c in pagination.items],
        "page": page,
        "page_size": page_size,
        "total_items": pagination.total,
        "total_pages": pagination.pages,
    }), 200


@course_bp.route("/<int:course_id>", methods=["GET"])
def get_course(course_id):
    """Retrieves a single course, including its lessons."""
    course = CourseService.get_course_or_404(course_id)
    return jsonify({"course": course.to_dict(include_lessons=True)}), 200


@course_bp.route("", methods=["POST"])
@roles_required("instructor", "admin")
def create_course():
    """Creates a new course. Requires the 'instructor' or 'admin' role."""
    data = request.get_json(silent=True) or {}
    require_fields(data, ["title"])

    instructor_id = int(get_jwt_identity())
    course = CourseService.create_course(
        instructor_id=instructor_id,
        title=data["title"],
        description=data.get("description", ""),
        category=data.get("category", "General"),
        price=data.get("price", 0),
    )
    return jsonify({"message": "Course created successfully.", "course": course.to_dict()}), 201


@course_bp.route("/<int:course_id>", methods=["PUT"])
@roles_required("instructor", "admin")
def update_course(course_id):
    """Updates an existing course. Only the owning instructor may update it."""
    data = request.get_json(silent=True) or {}
    requester_id = int(get_jwt_identity())

    course = CourseService.update_course(course_id, requester_id, data)
    return jsonify({"message": "Course updated successfully.", "course": course.to_dict()}), 200


@course_bp.route("/<int:course_id>", methods=["DELETE"])
@roles_required("instructor", "admin")
def delete_course(course_id):
    """Deletes a course. Only the owning instructor may delete it."""
    requester_id = int(get_jwt_identity())
    CourseService.delete_course(course_id, requester_id)
    return jsonify({"message": "Course deleted successfully."}), 200
