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

## Hosting\n- Docker image definition: `Dockerfile`\n- Render Blueprint: `render.yaml`\n- Hosting walkthrough and launch limitations: `docs/DEPLOYMENT_GUIDE.md`\n\n## Production readiness
This is a starter implementation, not a fully audited production deployment. Read `docs/PHASE1_SECURITY_READINESS.md` for required launch gates. Key remaining items include real transactional email, rate limiting, Alembic migrations, Stripe event idempotency and subscription lifecycle handling, production secrets, HTTPS, monitoring, backups, and security review.

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```
Open the platform home page at `/` and `/docs` for interactive API docs. The web UI supports account registration, sign-in, email verification-token submission, viewing account/plan status, and starting configured Premium checkout.

## Web frontend\n- Responsive landing page and account UI: `app/static/index.html`\n- Served by FastAPI at `/`; API endpoints and `/docs` remain available.\n- The frontend calls the same-origin API and stores the JWT in browser local storage. For production, consider secure HttpOnly cookie/session architecture and a frontend security review.\n\n## Routes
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
