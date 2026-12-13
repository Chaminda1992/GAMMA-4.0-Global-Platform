# GAMMA 4.0 — Cloudflare Pages frontend

This directory contains the static frontend intended for Cloudflare Pages.

## Build settings
- Framework preset: None
- Build command: `mkdir -p dist && cp -r web/. dist/ && printf 'window.GAMMA_CONFIG={url:"%s",key:"%s"};' "$SUPABASE_URL" "$SUPABASE_PUBLISHABLE_KEY" > dist/config.js`
- Build output directory: `dist`
- Root directory: `/`

## Environment variables
Set these in Cloudflare Pages → Settings → Environment variables:
- `SUPABASE_URL`: the project's public API URL
- `SUPABASE_PUBLISHABLE_KEY`: the Supabase publishable key (safe for browser use when RLS is correctly configured)

Never place a Supabase service-role/secret key, database password, Stripe secret key, or webhook secret in frontend code or Pages variables exposed to browser builds.

## Authentication
The frontend uses Supabase Auth. The profiles table is protected by Row Level Security. Enable email confirmations and configure a trusted SMTP provider before a public launch. The Free tier's built-in email delivery has limits.

Premium checkout is intentionally not enabled yet. Stripe secrets must only be stored server-side, e.g. in a Supabase Edge Function.
