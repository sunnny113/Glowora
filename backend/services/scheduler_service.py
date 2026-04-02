from __future__ import annotations

import logging

from apscheduler.schedulers.background import BackgroundScheduler

from backend.config import Settings
from backend.services.automation_service import AutomationService


logger = logging.getLogger(__name__)


class SchedulerService:
    def __init__(self, settings: Settings, automation: AutomationService) -> None:
        self.settings = settings
        self.automation = automation
        self.scheduler = BackgroundScheduler(timezone=settings.scheduler_timezone)

    def start(self) -> None:
        if self.scheduler.running:
            return

        self.scheduler.add_job(
            self.automation.refresh_catalog,
            "interval",
            hours=self.settings.product_refresh_hours,
            id="refresh_catalog",
            max_instances=1,
            replace_existing=True,
        )
        self.scheduler.add_job(
            self.automation.publish_next_product,
            "interval",
            minutes=self.settings.post_interval_minutes,
            jitter=self.settings.post_jitter_seconds,
            id="publish_next_product",
            max_instances=1,
            replace_existing=True,
            coalesce=True,
        )
        self.scheduler.start()
        logger.info("Scheduler started with %s jobs", len(self.scheduler.get_jobs()))

    def shutdown(self) -> None:
        if self.scheduler.running:
            self.scheduler.shutdown(wait=False)
