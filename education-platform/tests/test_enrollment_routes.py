"""Tests for student enrollment and progress tracking."""

from tests.conftest import register_and_login


def _auth_header(token):
    return {"Authorization": f"Bearer {token}"}


def _create_published_course(client, instructor_token):
    create_resp = client.post("/api/courses", json={"title": "Web Dev Basics"},
                               headers=_auth_header(instructor_token))
    course_id = create_resp.get_json()["course"]["id"]
    client.put(f"/api/courses/{course_id}", json={"is_published": True},
               headers=_auth_header(instructor_token))
    return course_id


def test_student_can_enroll_in_published_course(client):
    _, instr_token = register_and_login(client, email="instr@example.com", role="instructor")
    course_id = _create_published_course(client, instr_token)

    _, student_token = register_and_login(client, email="student@example.com", role="student")
    response = client.post("/api/enrollments", json={"course_id": course_id},
                            headers=_auth_header(student_token))
    assert response.status_code == 201
    assert response.get_json()["enrollment"]["course_id"] == course_id


def test_cannot_enroll_twice(client):
    _, instr_token = register_and_login(client, email="instr@example.com", role="instructor")
    course_id = _create_published_course(client, instr_token)

    _, student_token = register_and_login(client, email="student@example.com", role="student")
    client.post("/api/enrollments", json={"course_id": course_id},
                headers=_auth_header(student_token))
    response = client.post("/api/enrollments", json={"course_id": course_id},
                            headers=_auth_header(student_token))
    assert response.status_code == 409


def test_cannot_enroll_in_unpublished_course(client):
    _, instr_token = register_and_login(client, email="instr@example.com", role="instructor")
    create_resp = client.post("/api/courses", json={"title": "Draft"},
                               headers=_auth_header(instr_token))
    course_id = create_resp.get_json()["course"]["id"]

    _, student_token = register_and_login(client, email="student@example.com", role="student")
    response = client.post("/api/enrollments", json={"course_id": course_id},
                            headers=_auth_header(student_token))
    assert response.status_code == 422


def test_update_progress(client):
    _, instr_token = register_and_login(client, email="instr@example.com", role="instructor")
    course_id = _create_published_course(client, instr_token)

    _, student_token = register_and_login(client, email="student@example.com", role="student")
    enroll_resp = client.post("/api/enrollments", json={"course_id": course_id},
                               headers=_auth_header(student_token))
    enrollment_id = enroll_resp.get_json()["enrollment"]["id"]

    response = client.patch(f"/api/enrollments/{enrollment_id}/progress",
                             json={"progress_percent": 75},
                             headers=_auth_header(student_token))
    assert response.status_code == 200
    assert response.get_json()["enrollment"]["progress_percent"] == 75


def test_update_progress_out_of_range_fails(client):
    _, instr_token = register_and_login(client, email="instr@example.com", role="instructor")
    course_id = _create_published_course(client, instr_token)

    _, student_token = register_and_login(client, email="student@example.com", role="student")
    enroll_resp = client.post("/api/enrollments", json={"course_id": course_id},
                               headers=_auth_header(student_token))
    enrollment_id = enroll_resp.get_json()["enrollment"]["id"]

    response = client.patch(f"/api/enrollments/{enrollment_id}/progress",
                             json={"progress_percent": 150},
                             headers=_auth_header(student_token))
    assert response.status_code == 422
