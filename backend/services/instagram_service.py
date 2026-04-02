from __future__ import annotations

import logging
import random
import tempfile
import time
from pathlib import Path

import requests
from instagrapi import Client
from instagrapi.exceptions import ChallengeRequired, LoginRequired, PleaseWaitFewMinutes

from backend.config import Settings
from backend.models import AffiliateProduct


logger = logging.getLogger(__name__)


class InstagramService:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def post_product(self, product: AffiliateProduct, caption: str) -> tuple[bool, str]:
        if not self.settings.instagram_enabled:
            return False, "Instagram credentials not configured"

        temp_file: Path | None = None
        try:
            client = self._login()
            time.sleep(random.uniform(3.0, 6.5))
            temp_file = self._download_image(product.image)
            time.sleep(random.uniform(2.0, 4.5))
            media = client.photo_upload(path=str(temp_file), caption=caption[:2200])
            return True, f"Instagram media uploaded: {media.pk}"
        except (ChallengeRequired, PleaseWaitFewMinutes, LoginRequired) as exc:
            logger.exception("Instagram safety gate triggered")
            return False, f"Instagram safety challenge: {exc}"
        except Exception as exc:  # noqa: BLE001
            logger.exception("Instagram posting failed")
            return False, str(exc)
        finally:
            if temp_file and temp_file.exists():
                temp_file.unlink(missing_ok=True)

    def _login(self) -> Client:
        client = Client()
        if self.settings.instagram_session_file.exists():
            client.load_settings(str(self.settings.instagram_session_file))
        client.login(self.settings.instagram_username, self.settings.instagram_password)
        client.dump_settings(str(self.settings.instagram_session_file))
        return client

    def _download_image(self, image_url: str) -> Path:
        response = requests.get(image_url, timeout=30)
        response.raise_for_status()
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as handle:
            handle.write(response.content)
            return Path(handle.name)
