# GAMMA 4.0 — Global Platform Foundation (Phase 1)

Starter backend foundation for a public platform with Free + Premium plans and international payments.

## Stack
- FastAPI
- SQLAlchemy 2.x
- PostgreSQL (SQLite for local smoke testing)
- JWT access tokens
- Password hashing with Argon2
- Stripe Checkout + signed webhook endpoint

## CI and tests
- GitHub Actions: `.github/workflows/phase1-ci.yml`
- Smoke tests: `tests/test_phase1_smoke.py`
- CI installs requirements and pytest/httpx, then runs `pytest -q`.

## Hosting
- Docker image definition: `Dockerfile`
- Render Blueprint: `render.yaml`
- Hosting walkthrough and launch limitations: `docs/DEPLOYMENT_GUIDE.md`

## Production readiness
This is a starter implementation, not a fully audited production deployment. Read `docs/PHASE1_SECURITY_READINESS.md` for required launch gates. Key remaining items include real transactional email, rate limiting, Alembic migrations, Stripe event idempotency and subscription lifecycle handling, production secrets, HTTPS, monitoring, backups, and security review.

## Admin control panel
- Admin UI: `/admin.html` (served by FastAPI static frontend).
- Protected API: `GET /admin/overview`, `GET /admin/users`, `PATCH /admin/users/{id}/premium?enabled=true|false`.
- Set `ADMIN_EMAIL` in the backend environment to the verified email of the single administrator. Admin access is checked server-side against the signed-in user; a browser-only flag cannot grant privileges. Do not set this to a public or untrusted email. The admin email must already have a registered and verified account.
- Admin APIs are inaccessible when `ADMIN_EMAIL` is unset. Never put the setting in frontend JavaScript.

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```
Open the platform home page at `/`, admin panel at `/admin.html`, and `/docs` for interactive API docs. The web UI supports account registration, sign-in, email verification-token submission, viewing account/plan status, and starting configured Premium checkout.

## Web frontend
- Responsive landing page and account UI: `app/static/index.html`
- Admin panel: `app/static/admin.html`
- Served by FastAPI at `/`; API endpoints and `/docs` remain available.
- The frontend calls the same-origin API and stores the JWT in browser local storage. For production, consider secure HttpOnly cookie/session architecture and a frontend security review.

## Routes
- `POST /auth/register`
- `POST /auth/login`
- `GET /auth/me`
- `POST /auth/verify-email` (email delivery adapter still required)
- `POST /auth/password-reset/request`
- `POST /auth/password-reset/confirm`
- `GET /plans`
- `POST /billing/checkout`
- `POST /billing/webhook` (Stripe signature validation)

Do not commit `.env` or production secrets.
