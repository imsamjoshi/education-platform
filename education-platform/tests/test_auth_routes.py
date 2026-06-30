"""Tests for registration, login, and token-protected /me endpoint."""

from tests.conftest import register_and_login


def test_register_success(client):
    response = client.post("/api/auth/register", json={
        "full_name": "Jane Doe",
        "email": "jane@example.com",
        "password": "SecurePass1",
        "role": "student",
    })
    assert response.status_code == 201
    body = response.get_json()
    assert body["user"]["email"] == "jane@example.com"
    assert "password" not in body["user"]


def test_register_duplicate_email_fails(client):
    payload = {
        "full_name": "Jane Doe", "email": "jane@example.com",
        "password": "SecurePass1", "role": "student",
    }
    client.post("/api/auth/register", json=payload)
    response = client.post("/api/auth/register", json=payload)
    assert response.status_code == 409


def test_register_weak_password_fails(client):
    response = client.post("/api/auth/register", json={
        "full_name": "Jane Doe", "email": "jane@example.com",
        "password": "weak", "role": "student",
    })
    assert response.status_code == 422


def test_register_invalid_email_fails(client):
    response = client.post("/api/auth/register", json={
        "full_name": "Jane Doe", "email": "not-an-email",
        "password": "SecurePass1", "role": "student",
    })
    assert response.status_code == 422


def test_login_success(client):
    client.post("/api/auth/register", json={
        "full_name": "Jane Doe", "email": "jane@example.com",
        "password": "SecurePass1", "role": "student",
    })
    response = client.post("/api/auth/login", json={
        "email": "jane@example.com", "password": "SecurePass1",
    })
    assert response.status_code == 200
    body = response.get_json()
    assert "access_token" in body
    assert "refresh_token" in body


def test_login_wrong_password_fails(client):
    client.post("/api/auth/register", json={
        "full_name": "Jane Doe", "email": "jane@example.com",
        "password": "SecurePass1", "role": "student",
    })
    response = client.post("/api/auth/login", json={
        "email": "jane@example.com", "password": "WrongPassword1",
    })
    assert response.status_code == 401


def test_me_requires_auth(client):
    response = client.get("/api/auth/me")
    assert response.status_code == 401


def test_me_returns_profile(client):
    _, token = register_and_login(client)
    response = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.get_json()["user"]["email"] == "user@example.com"
