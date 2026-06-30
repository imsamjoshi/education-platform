# Portfolio Supporting Materials

## GitHub Repository Description (short)
A modular Flask REST API for course/content management with JWT auth, role-based access control (student/instructor/admin), SQLAlchemy ORM, automated tests, and full API documentation.

## GitHub Topics/Tags
`python` `flask` `rest-api` `sqlalchemy` `jwt-authentication` `rbac` `education-platform` `pytest` `clean-architecture` `backend`

## Resume Project Description (bullet points)
- Designed and built a RESTful Education Platform API in Python/Flask using clean, layered architecture (routes → services → models) to enforce separation of concerns and testability.
- Implemented JWT-based authentication and role-based access control (student/instructor/admin), protecting 15+ endpoints across courses, lessons, and enrollments.
- Modeled a relational schema (users, courses, lessons, enrollments) with SQLAlchemy ORM, including cascading deletes, unique constraints, and indexed foreign keys.
- Wrote 25+ automated unit/integration tests with pytest covering auth flows, permission boundaries, and validation edge cases.
- Centralized error handling and input validation with a custom exception hierarchy, returning consistent JSON error responses across the API.

## LinkedIn Project Description
🚀 Built a production-style Education Platform REST API with Python & Flask.

This project lets instructors create courses and lessons while students browse, enroll, and track progress — all behind a secure JWT-authenticated API with role-based permissions.

Highlights:
🔹 Clean layered architecture (routes/services/models) for maintainability
🔹 JWT auth with access + refresh tokens and RBAC (student/instructor/admin)
🔹 SQLAlchemy ORM with a normalized relational schema
🔹 25+ automated tests with pytest
🔹 Centralized validation & error handling with consistent JSON responses
🔹 Full API documentation and a one-command database seeding script

Tech: Python, Flask, SQLAlchemy, Flask-JWT-Extended, SQLite/PostgreSQL, pytest

#Python #Flask #BackendDevelopment #API #SoftwareEngineering

## Interview Questions & Answers

**Q: Why did you choose a layered (routes/services/models) architecture instead of putting logic directly in routes?**
A: It separates HTTP concerns (request parsing, status codes) from business rules. Services like `CourseService` are pure Python and can be unit-tested without spinning up Flask, and the same service logic can be reused by future entry points (e.g., a CLI or a background job) without duplication.

**Q: How is authentication and authorization implemented?**
A: Authentication uses Flask-JWT-Extended: on login, the server issues a short-lived access token and a longer-lived refresh token, with the user's role embedded as a JWT claim. Authorization is handled by a `roles_required` decorator that checks the role claim before executing a route handler, raising a 403 `AuthorizationError` otherwise. Resource-level ownership (e.g., only the course's instructor can edit it) is checked inside the service layer.

**Q: How do you handle errors consistently across the API?**
A: A custom exception hierarchy (`AppError` and subclasses like `ValidationError`, `NotFoundError`, `ConflictError`) carries a `status_code` and message. A single Flask error handler catches these and any unhandled exceptions, returning a consistent JSON shape (`error`, `message`, `status_code`) instead of leaking stack traces or inconsistent formats.

**Q: How would you scale this to handle more traffic?**
A: Move from SQLite to PostgreSQL (already supported via `DATABASE_URL`), add Redis caching for read-heavy endpoints like course listing, run multiple Gunicorn workers behind a load balancer, add database connection pooling, and introduce pagination limits (already implemented) to bound response sizes.

**Q: How did you prevent duplicate enrollments at the database level, not just in application code?**
A: A `UniqueConstraint` on `(student_id, course_id)` in the `enrollments` table guarantees uniqueness even under concurrent requests, while the service layer also performs an application-level check to return a friendly 409 error before hitting the database constraint.

**Q: What would you change for a production deployment?**
A: Use environment-specific secrets (never the example values), switch to PostgreSQL, add rate limiting, enable HTTPS-only cookies if moving off bearer tokens, add structured logging/monitoring (e.g., Sentry), and run schema changes through Flask-Migrate instead of `db.create_all()`.

## Suggested Git Commit Messages (chronological)
```
chore: scaffold Flask application factory and configuration
feat: add User, Course, Lesson, Enrollment SQLAlchemy models
feat: implement custom exception hierarchy and input validators
feat: add AuthService with registration and login logic
feat: add auth routes with JWT access/refresh token issuance
feat: add CourseService and course CRUD routes with RBAC
feat: add LessonService and nested lesson routes
feat: add EnrollmentService and progress tracking routes
feat: add admin-only user listing routes
test: add pytest suite for auth, courses, enrollments, validators
docs: add API documentation and README
chore: add .env.example, .gitignore, requirements.txt, LICENSE
feat: add database seeding script with sample data
```

## Possible Improvements for Version 2
- Add file/video upload support for lesson content (e.g., S3-compatible storage).
- Add a course rating/review system.
- Add email verification and password-reset flows.
- Add a React/Vue frontend consuming this API.
- Add Stripe integration for paid course checkout.
- Add Redis caching and rate limiting.
- Replace `db.create_all()` with Flask-Migrate-managed migrations in CI/CD.
- Add OpenAPI/Swagger auto-generated docs (e.g., via flask-smorest or apispec).
- Add Dockerfile and docker-compose for one-command local setup.

## Screenshots To Capture After Running
Since this is an API-only backend, capture these for the README:
1. Terminal screenshot of `python run.py` starting successfully.
2. Postman/Insomnia screenshot of a successful `POST /api/auth/register`.
3. Postman screenshot of `POST /api/auth/login` showing the returned tokens.
4. Postman screenshot of `POST /api/courses` with an instructor token.
5. Terminal screenshot of `pytest -v` showing all tests passing.
6. (Optional) A simple Postman collection run summary screenshot.
