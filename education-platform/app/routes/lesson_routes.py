"""Lesson routes: nested under courses, plus direct lesson access by id."""

from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity

from app.services.lesson_service import LessonService
from app.utils.decorators import roles_required
from app.utils.validators import require_fields

lesson_bp = Blueprint("lessons", __name__)


@lesson_bp.route("/course/<int:course_id>", methods=["POST"])
@roles_required("instructor", "admin")
def add_lesson(course_id):
    """Adds a new lesson to a course. Only the owning instructor may add lessons."""
    data = request.get_json(silent=True) or {}
    require_fields(data, ["title"])

    requester_id = int(get_jwt_identity())
    lesson = LessonService.add_lesson(
        course_id=course_id,
        requester_id=requester_id,
        title=data["title"],
        content=data.get("content", ""),
        video_url=data.get("video_url"),
        duration_minutes=data.get("duration_minutes", 0),
    )
    return jsonify({"message": "Lesson added successfully.", "lesson": lesson.to_dict()}), 201


@lesson_bp.route("/<int:lesson_id>", methods=["GET"])
def get_lesson(lesson_id):
    """Retrieves a single lesson by id."""
    lesson = LessonService.get_lesson_or_404(lesson_id)
    return jsonify({"lesson": lesson.to_dict()}), 200


@lesson_bp.route("/<int:lesson_id>", methods=["PUT"])
@roles_required("instructor", "admin")
def update_lesson(lesson_id):
    """Updates a lesson. Only the owning instructor may update it."""
    data = request.get_json(silent=True) or {}
    requester_id = int(get_jwt_identity())

    lesson = LessonService.update_lesson(lesson_id, requester_id, data)
    return jsonify({"message": "Lesson updated successfully.", "lesson": lesson.to_dict()}), 200


@lesson_bp.route("/<int:lesson_id>", methods=["DELETE"])
@roles_required("instructor", "admin")
def delete_lesson(lesson_id):
    """Deletes a lesson. Only the owning instructor may delete it."""
    requester_id = int(get_jwt_identity())
    LessonService.delete_lesson(lesson_id, requester_id)
    return jsonify({"message": "Lesson deleted successfully."}), 200
