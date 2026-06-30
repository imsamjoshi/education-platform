"""Enrollment routes: students enroll in courses and track progress."""

from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity

from app.services.enrollment_service import EnrollmentService
from app.utils.decorators import roles_required
from app.utils.validators import require_fields

enrollment_bp = Blueprint("enrollments", __name__)


@enrollment_bp.route("", methods=["POST"])
@roles_required("student", "admin")
def enroll():
    """Enrolls the current student in a course. Body: { "course_id": int }"""
    data = request.get_json(silent=True) or {}
    require_fields(data, ["course_id"])

    student_id = int(get_jwt_identity())
    enrollment = EnrollmentService.enroll_student(student_id, int(data["course_id"]))
    return jsonify({
        "message": "Enrolled successfully.",
        "enrollment": enrollment.to_dict(),
    }), 201


@enrollment_bp.route("/me", methods=["GET"])
@roles_required("student", "admin")
def my_enrollments():
    """Lists all enrollments for the currently authenticated student."""
    student_id = int(get_jwt_identity())
    enrollments = EnrollmentService.list_for_student(student_id)
    return jsonify({"enrollments": [e.to_dict() for e in enrollments]}), 200


@enrollment_bp.route("/<int:enrollment_id>/progress", methods=["PATCH"])
@roles_required("student", "admin")
def update_progress(enrollment_id):
    """Updates progress percentage for an enrollment. Body: { "progress_percent": float }"""
    data = request.get_json(silent=True) or {}
    require_fields(data, ["progress_percent"])

    student_id = int(get_jwt_identity())
    enrollment = EnrollmentService.update_progress(
        enrollment_id, student_id, data["progress_percent"]
    )
    return jsonify({
        "message": "Progress updated successfully.",
        "enrollment": enrollment.to_dict(),
    }), 200
