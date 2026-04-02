from __future__ import annotations

import logging

from backend.services.caption_service import CaptionService
from backend.services.catalog_service import CatalogService
from backend.services.instagram_service import InstagramService
from backend.services.storage import StorageService
from backend.services.telegram_service import TelegramService


logger = logging.getLogger(__name__)


class AutomationService:
    def __init__(
        self,
        storage: StorageService,
        catalog: CatalogService,
        captions: CaptionService,
        telegram: TelegramService,
        instagram: InstagramService,
    ) -> None:
        self.storage = storage
        self.catalog = catalog
        self.captions = captions
        self.telegram = telegram
        self.instagram = instagram

    def enabled_channels(self) -> list[str]:
        channels: list[str] = []
        if self.telegram.settings.telegram_enabled:
            channels.append("telegram")
        if self.instagram.settings.instagram_enabled:
            channels.append("instagram")
        return channels

    def refresh_catalog(self) -> dict:
        result = self.catalog.refresh_catalog()
        logger.info("Catalog refreshed: %s", result)
        return result

    def publish_next_product(self) -> dict:
        channels = self.enabled_channels()
        if not channels:
            logger.info("Skipping publish job because no channels are configured")
            return {"status": "skipped", "reason": "No Telegram or Instagram credentials configured"}

        candidate = self.catalog.get_publish_candidate(channels)
        if not candidate:
            self.catalog.refresh_catalog()
            candidate = self.catalog.get_publish_candidate(channels)
        if not candidate:
            return {"status": "empty", "reason": "No products available for publishing"}

        state = self.storage.delivery_state(candidate.id)
        results: dict[str, dict[str, str | bool]] = {}
        for channel in channels:
            if state.get(channel) == "success":
                continue

            caption = self.captions.generate(candidate, channel=channel)
            if channel == "telegram":
                success, message = self.telegram.post_product(candidate, caption)
            else:
                success, message = self.instagram.post_product(candidate, caption)

            self.storage.mark_delivery(
                product_id=candidate.id,
                channel=channel,
                status="success" if success else "failed",
                response_message=message,
            )
            results[channel] = {"success": success, "message": message}

        return {
            "status": "posted",
            "product": candidate.to_public_dict(),
            "results": results,
        }
