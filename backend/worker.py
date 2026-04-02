from __future__ import annotations

import logging
import threading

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


def main() -> None:
    settings = get_settings()
    storage = StorageService(settings.database_path, database_url=settings.database_url)
    storage.initialize()

    catalog = CatalogService(settings, storage)
    captions = CaptionService()
    telegram = TelegramService(settings)
    instagram = InstagramService(settings)
    automation = AutomationService(storage, catalog, captions, telegram, instagram)
    scheduler = SchedulerService(settings, automation)

    catalog.refresh_catalog()
    scheduler.start()
    logging.getLogger(__name__).info("Glowora Luxe worker started")
    threading.Event().wait()


if __name__ == "__main__":
    main()
