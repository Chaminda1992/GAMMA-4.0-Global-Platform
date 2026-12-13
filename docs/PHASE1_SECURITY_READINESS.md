# GAMMA 4.0 — Phase 1 Security & Test Readiness

## Implemented in this repository
- FastAPI starter API, health endpoint, plans, JWT authentication, Argon2 password hashing, and Stripe Checkout/signature verification.
- Smoke-test suite and GitHub Actions CI workflow.

## CI
Workflow: `.github/workflows/phase1-ci.yml`
Runs on push to main, pull requests to main, and manual dispatch.
Installs requirements plus pytest/httpx and runs `pytest -q`.

## Before public production launch — required
1. Replace the development JWT secret with a strong random secret stored in deployment secrets.
2. Configure PostgreSQL and apply Alembic migrations; do not rely on create_all in production.
3. Integrate transactional email delivery for verification and password reset. Remove console token output.
4. Add rate limits, login/register abuse controls, and password-reset token single-use tracking.
5. Store Stripe webhook event IDs with a unique constraint; implement subscription renewal, cancellation, refund, and failed-payment handling. Validate checkout session payment/subscription status before granting Premium.
6. Configure HTTPS, CORS allowlist, security headers, monitoring, backups, alerting, and recovery tests.
7. Run dependency/security scanning and independent security review.
8. Configure real frontend success/cancel URLs and Stripe live price IDs only after end-to-end sandbox testing.

## Current status
Foundation only. CI workflow and tests have been committed; workflow execution must be checked in GitHub Actions. Not yet production-audited or ready to accept real payments.
