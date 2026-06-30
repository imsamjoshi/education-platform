"""Shared pytest fixtures: app instance, test client, db session, auth helpers."""

import pytest

from app import create_app, db as _db


@pytest.fixture
def app():
    """Creates a fresh Flask app with an in-memory SQLite database per test."""
    application = create_app("testing")
    with application.app_context():
        _db.create_all()
        yield application
        _db.session.remove()
        _db.drop_all()


@pytest.fixture
def client(app):
    """Flask test client bound to the test app."""
    return app.test_client()


@pytest.fixture
def db(app):
    """Direct access to the db session for assertions/setup within tests."""
    return _db


def register_and_login(client, email="user@example.com", password="Password123",
                        role="student", full_name="Test User"):
    """
    Helper: registers a user and logs them in, returning (user_dict, access_token).
    Used across multiple test modules to avoid duplicating auth boilerplate.
    """
    client.post("/api/auth/register", json={
        "full_name": full_name, "email": email, "password": password, "role": role,
    })
    response = client.post("/api/auth/login", json={"email": email, "password": password})
    body = response.get_json()
    return body["user"], body["access_token"]
