# API Documentation

Base URL (local): `http://localhost:5000/api`

All request/response bodies are JSON. Protected endpoints require an
`Authorization: Bearer <access_token>` header obtained from `/auth/login`.

---

## Auth

### POST /auth/register
Register a new user.

**Body**
```json
{ "full_name": "Jane Doe", "email": "jane@example.com", "password": "SecurePass1", "role": "student" }
```
`role` is one of `student`, `instructor`, `admin`.

**201 Response**
```json
{ "message": "User registered successfully.", "user": { "id": 1, "full_name": "Jane Doe", "email": "jane@example.com", "role": "student", "created_at": "..." } }
```

### POST /auth/login
**Body:** `{ "email": "...", "password": "..." }`
**200 Response:** `{ "access_token": "...", "refresh_token": "...", "user": {...} }`

### POST /auth/refresh
Requires `Authorization: Bearer <refresh_token>`. Returns a new access token.

### GET /auth/me
Requires access token. Returns the authenticated user's profile.

---

## Courses

### GET /courses
Public. Query params: `page` (default 1), `page_size` (default 10, max 100), `category` (optional filter).
Returns only published courses.

### GET /courses/{course_id}
Public. Returns a single course including its lessons.

### POST /courses
Requires `instructor` or `admin` role.
**Body:** `{ "title": "...", "description": "...", "category": "...", "price": 49.99 }`
New courses are unpublished by default.

### PUT /courses/{course_id}
Requires the owning instructor (or admin). Any subset of `title`, `description`,
`category`, `price`, `is_published` may be supplied.

### DELETE /courses/{course_id}
Requires the owning instructor (or admin).

---

## Lessons

### POST /lessons/course/{course_id}
Requires the owning instructor. **Body:** `{ "title": "...", "content": "...", "video_url": "...", "duration_minutes": 15 }`

### GET /lessons/{lesson_id}
Public.

### PUT /lessons/{lesson_id}
Requires the owning instructor.

### DELETE /lessons/{lesson_id}
Requires the owning instructor.

---

## Enrollments

### POST /enrollments
Requires `student` role. **Body:** `{ "course_id": 1 }`. Fails with 409 if already
enrolled, 422 if the course is unpublished.

### GET /enrollments/me
Requires `student` role. Lists the caller's enrollments.

### PATCH /enrollments/{enrollment_id}/progress
Requires `student` role and ownership of the enrollment. **Body:** `{ "progress_percent": 75 }`

---

## Users (admin only)

### GET /users
Paginated list of all users.

### GET /users/{user_id}
Single user lookup.

---

## Error Format

All errors return JSON in this shape:
```json
{ "error": "ValidationError", "message": "Missing required field(s): title", "status_code": 422 }
```

| Status | Meaning |
|---|---|
| 400 | Generic bad request |
| 401 | Missing/invalid authentication |
| 403 | Authenticated but not authorized for this action |
| 404 | Resource not found |
| 409 | Conflict (duplicate email, duplicate enrollment) |
| 422 | Validation failure |
| 500 | Unexpected server error |
