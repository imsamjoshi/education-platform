# 🎓 Education Platform API

A production-style **Education Platform** backend built with Python and
Flask — supporting course/content management, role-based access control,
JWT authentication, and student progress tracking. Built with clean,
layered architecture and a full automated test suite.

> Originally inspired by an academic "Education Platform (Python)"
> coursework project; rebuilt here as a complete, professional, portfolio-
> ready REST API.

---

## ✨ Features

- **JWT authentication** with access + refresh tokens
- **Role-based access control** — `student`, `instructor`, `admin`
- **Course management** — create, publish, update, delete courses
- **Lesson management** — ordered lessons nested under courses
- **Enrollments** — students enroll in published courses and track progress
- **Pagination & filtering** on list endpoints
- **Centralized validation & error handling** with consistent JSON errors
- **Structured logging** (rotating file handler + console)
- **25+ automated tests** with pytest covering auth, permissions, and edge cases
- **Database seeding script** for instant demo data
- **Full API documentation** (`docs/API_DOCUMENTATION.md`)

## 🖼️ Screenshots

> Run the project locally and capture these for your own README (see
> `docs/PORTFOLIO_NOTES.md` for the exact list):
> 1. `python run.py` starting successfully
> 2. `POST /api/auth/register` in Postman
> 3. `POST /api/auth/login` showing issued tokens
> 4. `POST /api/courses` with an instructor token
> 5. `pytest -v` showing all tests passing

## 🛠️ Technologies Used

- **Python 3.11+**
- **Flask** — web framework
- **Flask-SQLAlchemy** — ORM
- **Flask-Migrate** — database migrations (Alembic)
- **Flask-JWT-Extended** — authentication
- **Flask-CORS** — cross-origin support
- **SQLite** (dev) / **PostgreSQL** (production-ready via `DATABASE_URL`)
- **pytest** — testing
- **Gunicorn** — production WSGI server

## 📁 Folder Structure

```
education-platform/
├── app/
│   ├── __init__.py              # Application factory, error handlers, logging
│   ├── models/                  # SQLAlchemy ORM models (User, Course, Lesson, Enrollment)
│   ├── routes/                  # Flask blueprints (HTTP layer only)
│   ├── services/                # Business logic, independent of Flask request context
│   └── utils/                   # Validators, custom exceptions, RBAC decorators
├── tests/                       # pytest suite + shared fixtures
├── migrations/                  # Flask-Migrate directory + reference SQL schema
├── scripts/
│   └── seed_data.py             # Populates the DB with demo users/courses/lessons
├── docs/
│   ├── API_DOCUMENTATION.md     # Full endpoint reference
│   ├── DEPLOYMENT.md            # GitHub/Render/Railway deployment guide
│   ├── PORTFOLIO_NOTES.md       # Resume/LinkedIn copy, interview Q&A, commit log
│   └── iot-project/             # Summary of the companion IoT hardware project
├── config.py                    # Environment-based configuration classes
├── run.py                       # Application entry point
├── requirements.txt
├── .env.example
├── .gitignore
└── LICENSE
```

### Folder-by-folder explanation
- **`app/models/`** — One file per database table. Each model defines columns,
  relationships, and a `to_dict()` serializer so routes never hand-roll JSON.
- **`app/services/`** — All business rules live here (ownership checks,
  duplicate prevention, validation orchestration). Services raise typed
  exceptions from `app/utils/exceptions.py` instead of returning HTTP codes
  directly, keeping them Flask-agnostic and unit-testable.
- **`app/routes/`** — Thin HTTP layer: parses the request, calls a service,
  serializes the result. No business logic lives here.
- **`app/utils/`** — Cross-cutting concerns: input validators, the
  `roles_required` RBAC decorator, and the custom exception hierarchy.
- **`tests/`** — Mirrors the route structure; `conftest.py` provides a fresh
  in-memory SQLite database per test and a `register_and_login` helper.

## ⚙️ Installation

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/education-platform.git
cd education-platform

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
# edit .env and set real SECRET_KEY / JWT_SECRET_KEY values

# 5. Seed the database with demo data (creates dev.db)
python scripts/seed_data.py

# 6. Run the development server
python run.py
```

The API will be available at `http://localhost:5000/api`.

## 🚀 Usage

Demo accounts created by the seed script:

| Role | Email | Password |
|---|---|---|
| Instructor | asha.mehta@example.com | Teach1234 |
| Student | rohan.k@example.com | Learn1234 |
| Admin | admin@example.com | Admin1234 |

Example: log in and list courses with `curl`:
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "rohan.k@example.com", "password": "Learn1234"}'

curl http://localhost:5000/api/courses
```

Full endpoint reference: [`docs/API_DOCUMENTATION.md`](docs/API_DOCUMENTATION.md).

## ✅ Running Tests

```bash
pytest -v
pytest --cov=app --cov-report=term-missing   # with coverage
```

## 🔮 Future Improvements

See [`docs/PORTFOLIO_NOTES.md`](docs/PORTFOLIO_NOTES.md) for the full
Version 2 roadmap, including: course reviews/ratings, payment integration,
email verification, a frontend client, Docker support, and OpenAPI docs.

## 📦 Deployment

See [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md) for step-by-step guides for
GitHub, Render, and Railway.

## 📄 License

This project is licensed under the [MIT License](LICENSE).

## 👤 Author

**Your Name**
- GitHub: [@your-username](https://github.com/your-username)
- LinkedIn: [your-profile](https://linkedin.com/in/your-profile)

---

### Companion project: IoT-Based Automatic Solar Panel Cleaning System
A separate group hardware/embedded-systems project (microcontroller
firmware + circuit design for automated solar panel dust cleaning) is
summarized in [`docs/iot-project/IOT_PROJECT_SUMMARY.md`](docs/iot-project/IOT_PROJECT_SUMMARY.md)
for portfolio purposes.
