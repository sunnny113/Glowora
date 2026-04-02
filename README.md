# Glowora Luxe

Glowora Luxe is a beauty-focused affiliate marketing system for India that combines:

- a FastAPI backend for multi-source product ingestion and `/products` delivery
- a scheduler-driven automation worker for Telegram and Instagram posting
- a premium React + Tailwind storefront with Glowora Luxe branding
- a reusable Luxe brand pack with SVG, PNG, and favicon logo assets

## Stack

- Backend: Python, FastAPI, APScheduler, `python-telegram-bot`, `instagrapi`
- Data: SQLite for local development, Postgres-ready via `DATABASE_URL` for production
- Frontend: React, Vite, Tailwind CSS
- Deployment: Render Blueprint in [`render.yaml`](/Users/sumit/Documents/Glowora/render.yaml)

## Project Layout

```text
backend/
  main.py
  worker.py
  config.py
  sources/
  services/
  utils/
frontend/
  package.json
  public/brand/
  src/
brand/
scripts/
```

## Local Run

1. Create a Python 3.11 virtual environment.
2. Install backend dependencies with `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env` and fill the channels you want to enable.
4. Start the API with `python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000`.
5. In another terminal, start the frontend with `npm --prefix frontend install` and then `npm --prefix frontend run dev`.
6. Optionally start the automation worker with `python -m backend.worker`.

## Key Environment Variables

- `DATABASE_PATH`: local SQLite path, defaulting to `backend/data/glowora-luxe.db`
- `DATABASE_URL`: Postgres connection string for production deployments
- `RUN_SCHEDULER`: keep `false` for the API service and use the dedicated worker in production
- `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHANNEL_ID`: enable Telegram posting
- `INSTAGRAM_USERNAME` and `INSTAGRAM_PASSWORD`: enable Instagram posting
- `UNSPLASH_ACCESS_KEY`: optional hero image search key
- `VITE_TELEGRAM_URL` and `VITE_INSTAGRAM_URL`: optional social CTA links shown on the frontend

## Render Deployment

1. Push this repository to GitHub.
2. In Render, create a new Blueprint and point it at the repository root so it uses [`render.yaml`](/Users/sumit/Documents/Glowora/render.yaml).
3. During Blueprint creation, provide the prompted social/API secrets.
4. Let Render create `glowora-luxe-api`, `glowora-luxe-worker`, and `glowora-luxe-web`, plus the shared Postgres database.
5. After the first deploy, confirm the API health endpoint at `/health` and the storefront root path.
6. In the Render dashboard, verify Telegram and Instagram secrets are present on the API service; the worker reads them from that service.

## Brand Assets

- Primary SVG: [`brand/logo.svg`](/Users/sumit/Documents/Glowora/brand/logo.svg)
- Transparent PNG: [`brand/logo.png`](/Users/sumit/Documents/Glowora/brand/logo.png)
- SVG favicon: [`brand/favicon.svg`](/Users/sumit/Documents/Glowora/brand/favicon.svg)
- ICO favicon: [`brand/favicon.ico`](/Users/sumit/Documents/Glowora/brand/favicon.ico)
- Export script: `python scripts/generate_brand_assets.py`
