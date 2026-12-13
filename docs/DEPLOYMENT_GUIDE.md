# GAMMA 4.0 — Deployment Guide (Render starter)

This repository includes a Dockerfile and Render Blueprint (render.yaml) to simplify a first hosted deployment. A successful deployment still requires creating the Render service from this repository and configuring environment variables.

## Deploy
1. Sign in to Render and choose New → Blueprint.
2. Connect GitHub repository Chaminda1992/GAMMA-4.0-Global-Platform.
3. Render reads render.yaml; review service and database resources before applying.
4. Set Stripe values in service environment only if using live checkout: STRIPE_SECRET_KEY, STRIPE_WEBHOOK_SECRET, STRIPE_PRICE_PREMIUM_MONTHLY.
5. Confirm the generated public service URL and test /health, / (landing/account UI), and /docs (API docs).

## Important launch limitations
- This is a starter application, not a production-audited SaaS.
- Email verification and password reset delivery currently use a development adapter; configure transactional email before public registration.
- Configure PostgreSQL migrations (Alembic) before schema evolution. The app currently calls SQLAlchemy create_all at startup for starter convenience.
- Review JWT secret handling, rate limits, account abuse protection, CORS, cookie/token storage, monitoring, backup/restore and privacy policy.
- Configure Stripe products/prices and webhook endpoint at the deployed URL; test subscription lifecycle, cancellations, refunds and event idempotency.
- Render free services/databases may sleep, have resource limits or be unsuitable for production reliability. Select a paid plan and backup strategy for a serious global launch.
- Verify provider's current pricing and plan availability before deploying; this blueprint is a template and may require adjustment.

No live URL is claimed until a deployment is created and its health endpoint is verified.
