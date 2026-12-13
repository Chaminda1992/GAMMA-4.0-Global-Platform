# Phase 1 Security & Release Checklist

- [ ] Set strong random `JWT_SECRET` in secret manager
- [ ] Use managed PostgreSQL and TLS
- [ ] Add Alembic migrations; remove automatic `create_all` from production startup
- [ ] Add rate limits to register, login, verify and reset endpoints
- [ ] Add email provider; never print tokens outside development
- [ ] Store verification/reset token hashes or use single-use token records
- [ ] Revoke existing sessions after password reset
- [ ] Add login abuse detection and audit events
- [ ] Add Stripe `billing_events` table with unique Stripe event ID
- [ ] Handle subscription created/updated/deleted, payment failure and refunds
- [ ] Verify Stripe webhook signature and test replay/idempotency
- [ ] Premium authorization should check current subscription status, not a permanent boolean
- [ ] Add tests for auth, token expiry, billing and webhook events
- [ ] Configure CORS for known frontend origins only
- [ ] Add logging, monitoring, database backups and restore drill
- [ ] Run dependency and security scans
- [ ] Perform external security review before public launch
