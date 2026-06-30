"""Tests for course creation, listing, updating, and permission enforcement."""

from tests.conftest import register_and_login


def _auth_header(token):
    return {"Authorization": f"Bearer {token}"}


def test_student_cannot_create_course(client):
    _, token = register_and_login(client, email="student@example.com", role="student")
    response = client.post("/api/courses", json={"title": "My Course"},
                            headers=_auth_header(token))
    assert response.status_code == 403


def test_instructor_can_create_course(client):
    _, token = register_and_login(client, email="instr@example.com", role="instructor")
    response = client.post("/api/courses", json={
        "title": "Data Structures 101", "description": "Learn DS fundamentals.",
        "category": "CS", "price": 49.99,
    }, headers=_auth_header(token))
    assert response.status_code == 201
    body = response.get_json()
    assert body["course"]["title"] == "Data Structures 101"
    assert body["course"]["is_published"] is False


def test_create_course_requires_title(client):
    _, token = register_and_login(client, email="instr2@example.com", role="instructor")
    response = client.post("/api/courses", json={}, headers=_auth_header(token))
    assert response.status_code == 422


def test_list_courses_excludes_unpublished_by_default(client):
    _, token = register_and_login(client, email="instr3@example.com", role="instructor")
    client.post("/api/courses", json={"title": "Draft Course"}, headers=_auth_header(token))

    response = client.get("/api/courses")
    assert response.status_code == 200
    titles = [c["title"] for c in response.get_json()["courses"]]
    assert "Draft Course" not in titles


def test_owner_can_publish_and_update_course(client):
    _, token = register_and_login(client, email="instr4@example.com", role="instructor")
    create_resp = client.post("/api/courses", json={"title": "Algorithms"},
                               headers=_auth_header(token))
    course_id = create_resp.get_json()["course"]["id"]

    update_resp = client.put(f"/api/courses/{course_id}", json={"is_published": True},
                              headers=_auth_header(token))
    assert update_resp.status_code == 200
    assert update_resp.get_json()["course"]["is_published"] is True


def test_non_owner_cannot_update_course(client):
    _, token_a = register_and_login(client, email="owner@example.com", role="instructor")
    create_resp = client.post("/api/courses", json={"title": "Owned Course"},
                               headers=_auth_header(token_a))
    course_id = create_resp.get_json()["course"]["id"]

    _, token_b = register_and_login(client, email="other@example.com", role="instructor")
    update_resp = client.put(f"/api/courses/{course_id}", json={"title": "Hijacked"},
                              headers=_auth_header(token_b))
    assert update_resp.status_code == 403


def test_get_nonexistent_course_returns_404(client):
    response = client.get("/api/courses/9999")
    assert response.status_code == 404
