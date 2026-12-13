# GAMMA 4.0 — Global Platform Foundation (Phase 1)

Starter backend foundation for a public platform with Free + Premium plans and international payments.

## Stack
- FastAPI
- SQLAlchemy 2.x
- PostgreSQL (SQLite for local smoke testing)
- JWT access tokens
- Password hashing with Argon2
- Stripe Checkout + signed webhook endpoint

## Important
This is a starter implementation, not a fully audited production deployment. Before public launch:
- configure HTTPS, secrets, email provider and Stripe live keys
- add rate limiting, monitoring, backups and security review
- run Alembic migrations and automated tests
- implement a real email delivery adapter and password-reset email flow
- test Stripe webhook replay/idempotency and subscription lifecycle

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```
Open `/docs` for API docs.

## Routes
- `POST /auth/register`
- `POST /auth/login`
- `GET /auth/me`
- `POST /auth/verify-email` (token placeholder; email delivery adapter still required)
- `POST /auth/password-reset/request`
- `POST /auth/password-reset/confirm`
- `GET /plans`
- `POST /billing/checkout`
- `POST /billing/webhook` (Stripe signature validation)

Do not commit `.env` or production secrets.
