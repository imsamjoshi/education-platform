# Deployment Guide

## 1. GitHub
```bash
git init
git add .
git commit -m "chore: initial commit - Education Platform API"
git branch -M main
git remote add origin https://github.com/<your-username>/education-platform.git
git push -u origin main
```

## 2. Render (recommended for Flask APIs)
1. Push the repo to GitHub.
2. On Render, create a new **Web Service** and connect the repo.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn "run:app"`
5. Add environment variables from `.env.example` under the Render dashboard's
   "Environment" tab (use real, random `SECRET_KEY` / `JWT_SECRET_KEY`).
6. Attach a managed PostgreSQL instance and set `DATABASE_URL` to its
   connection string (Render provides this automatically if you add a
   Render PostgreSQL database and link it).
7. Deploy. Render will build and run `gunicorn "run:app"` automatically on
   every push to `main`.

## 3. Railway
1. Create a new project, choose "Deploy from GitHub repo".
2. Railway auto-detects Python; ensure the start command is set to
   `gunicorn run:app`.
3. Add a PostgreSQL plugin and copy its `DATABASE_URL` into your service's
   environment variables, along with `SECRET_KEY` and `JWT_SECRET_KEY`.
4. Deploy — Railway redeploys automatically on every push.

## 4. Vercel / Netlify
These platforms are optimized for static sites and serverless functions
rather than long-running WSGI servers. If you need a serverless deployment,
wrap the Flask app with a serverless adapter (e.g., `vercel-python` runtime)
or, more simply, deploy this API on Render/Railway and deploy a separate
frontend (if built in Version 2) to Vercel/Netlify, pointing it at the API
URL.

## 5. Database Migrations in Production
After the first deploy, run (via the platform's shell/console):
```bash
flask db init      # once, if migrations/versions doesn't exist
flask db migrate -m "Initial migration"
flask db upgrade
```
Alternatively, for a quick first deploy, you can call `db.create_all()`
once via the seeding script — but Flask-Migrate is recommended for any
schema change beyond the first deploy.

## 6. Environment Variables Checklist
| Variable | Required | Notes |
|---|---|---|
| `SECRET_KEY` | Yes | Long random string |
| `JWT_SECRET_KEY` | Yes | Long random string, different from SECRET_KEY |
| `DATABASE_URL` | Yes (prod) | PostgreSQL connection string |
| `CORS_ORIGINS` | Recommended | Restrict to your frontend's domain in production |
| `PORT` | Platform-provided | Most PaaS platforms set this automatically |
