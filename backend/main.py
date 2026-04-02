from __future__ import annotations

import logging
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI, Header, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

from backend.config import get_settings
from backend.services.automation_service import AutomationService
from backend.services.caption_service import CaptionService
from backend.services.catalog_service import CatalogService
from backend.services.instagram_service import InstagramService
from backend.services.scheduler_service import SchedulerService
from backend.services.storage import StorageService
from backend.services.telegram_service import TelegramService


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

settings = get_settings()
storage = StorageService(settings.database_path, database_url=settings.database_url)
catalog = CatalogService(settings, storage)
captions = CaptionService()
telegram = TelegramService(settings)
instagram = InstagramService(settings)
automation = AutomationService(storage, catalog, captions, telegram, instagram)
scheduler = SchedulerService(settings, automation)


def _require_admin(x_admin_key: str | None) -> None:
    if x_admin_key != settings.admin_api_key:
        raise HTTPException(status_code=401, detail="Invalid admin API key")


@asynccontextmanager
async def lifespan(_: FastAPI):
    storage.initialize()
    if storage.total_products() == 0:
        catalog.refresh_catalog()
    if settings.run_scheduler:
        scheduler.start()
    yield
    scheduler.shutdown()


app = FastAPI(
    title="Glowora Affiliate API",
    description="Beauty affiliate automation engine for Glowora.",
    version="1.0.0",
    lifespan=lifespan,
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root() -> dict:
    return {
        "name": "Glowora Affiliate API",
        "tagline": "Glow Better, Spend Smarter ✨",
        "docs": "/docs",
    }


@app.get("/health")
def health() -> dict:
    return {
        "status": "ok",
        "scheduler_enabled": settings.run_scheduler,
        "telegram_enabled": settings.telegram_enabled,
        "instagram_enabled": settings.instagram_enabled,
        "products": storage.total_products(),
    }


@app.get("/products")
def products(
    category: str | None = Query(default=None, description="Filter by category"),
    limit: int = Query(default=24, ge=1, le=60),
) -> dict:
    if storage.total_products() == 0:
        catalog.refresh_catalog()
    return catalog.build_feed(category=category, limit=limit)


@app.post("/admin/refresh")
def admin_refresh(x_admin_key: str | None = Header(default=None)) -> dict:
    _require_admin(x_admin_key)
    return automation.refresh_catalog()


@app.post("/admin/post-next")
def admin_post_next(x_admin_key: str | None = Header(default=None)) -> dict:
    _require_admin(x_admin_key)
    return automation.publish_next_product()


def run() -> None:
    uvicorn.run(
        "backend.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.app_env == "development",
    )


if __name__ == "__main__":
    run()
