from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parent.parent
BACKEND_DIR = PROJECT_ROOT / "backend"
DATA_DIR = BACKEND_DIR / "data"

load_dotenv(PROJECT_ROOT / ".env")
load_dotenv(PROJECT_ROOT / ".env.local", override=True)


def _csv_list(value: str, default: list[str]) -> list[str]:
    if not value:
        return default
    return [item.strip() for item in value.split(",") if item.strip()]


@dataclass(slots=True)
class Settings:
    app_name: str = os.getenv("APP_NAME", "Glowora Luxe Affiliate Engine")
    app_env: str = os.getenv("APP_ENV", "development")
    api_host: str = os.getenv("BACKEND_HOST", "0.0.0.0")
    api_port: int = int(os.getenv("BACKEND_PORT", "8000"))
    database_url: str = os.getenv("DATABASE_URL", "").strip()
    database_path: Path = Path(os.getenv("DATABASE_PATH", DATA_DIR / "glowora-luxe.db"))
    allowed_origins: list[str] = None  # type: ignore[assignment]
    run_scheduler: bool = os.getenv("RUN_SCHEDULER", "true").lower() == "true"
    scheduler_timezone: str = os.getenv("SCHEDULER_TIMEZONE", "Asia/Kolkata")
    product_refresh_hours: int = int(os.getenv("PRODUCT_REFRESH_HOURS", "6"))
    post_interval_minutes: int = int(os.getenv("POST_INTERVAL_MINUTES", "60"))
    post_jitter_seconds: int = int(os.getenv("POST_JITTER_SECONDS", "3600"))
    admin_api_key: str = os.getenv("ADMIN_API_KEY", "glowora-luxe-local-admin")
    beauty_keywords: list[str] = None  # type: ignore[assignment]
    telegram_bot_token: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
    telegram_channel_id: str = os.getenv("TELEGRAM_CHANNEL_ID", "")
    instagram_username: str = os.getenv("INSTAGRAM_USERNAME", "")
    instagram_password: str = os.getenv("INSTAGRAM_PASSWORD", "")
    instagram_session_file: Path = Path(
        os.getenv("INSTAGRAM_SESSION_FILE", DATA_DIR / "instagram-session.json")
    )
    unsplash_access_key: str = os.getenv("UNSPLASH_ACCESS_KEY", "")
    frontend_url: str = os.getenv("FRONTEND_URL", "http://localhost:5173")

    def __post_init__(self) -> None:
        self.allowed_origins = _csv_list(
            os.getenv("ALLOWED_ORIGINS", f"{self.frontend_url},http://localhost:3000"),
            [self.frontend_url, "http://localhost:3000"],
        )
        self.beauty_keywords = _csv_list(
            os.getenv(
                "BEAUTY_KEYWORDS",
                "skincare,serum,face wash,cream,sunscreen,lipstick,makeup,hair oil,"
                "haircare,cleanser,moisturizer,foundation,blush,conditioner,shampoo",
            ),
            [
                "skincare",
                "serum",
                "face wash",
                "cream",
                "sunscreen",
                "lipstick",
                "makeup",
                "hair oil",
            ],
        )
        self.database_path = Path(self.database_path)
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        self.instagram_session_file = Path(self.instagram_session_file)
        self.instagram_session_file.parent.mkdir(parents=True, exist_ok=True)

    @property
    def telegram_enabled(self) -> bool:
        return bool(self.telegram_bot_token and self.telegram_channel_id)

    @property
    def instagram_enabled(self) -> bool:
        return bool(self.instagram_username and self.instagram_password)

    @property
    def uses_postgres(self) -> bool:
        return self.database_url.startswith("postgres")


@lru_cache
def get_settings() -> Settings:
    return Settings()
