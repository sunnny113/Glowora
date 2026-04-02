from __future__ import annotations

import asyncio
import logging

from telegram import Bot
from telegram.error import TelegramError

from backend.config import Settings
from backend.models import AffiliateProduct


logger = logging.getLogger(__name__)


class TelegramService:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def post_product(self, product: AffiliateProduct, caption: str) -> tuple[bool, str]:
        if not self.settings.telegram_enabled:
            return False, "Telegram credentials not configured"

        async def _send() -> str:
            bot = Bot(token=self.settings.telegram_bot_token)
            if product.image:
                await bot.send_photo(
                    chat_id=self.settings.telegram_channel_id,
                    photo=product.image,
                    caption=caption,
                )
            else:
                await bot.send_message(chat_id=self.settings.telegram_channel_id, text=caption)
            return "Telegram post sent"

        try:
            message = asyncio.run(_send())
            return True, message
        except TelegramError as exc:
            logger.exception("Telegram posting failed")
            return False, str(exc)
