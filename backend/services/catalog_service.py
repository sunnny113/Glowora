from __future__ import annotations

import random
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta

from backend.config import Settings
from backend.models import AffiliateProduct, beauty_match, utc_now
from backend.sources.amazon import AmazonSource
from backend.sources.clickbank import ClickBankSource
from backend.sources.flipkart import FlipkartSource
from backend.services.storage import StorageService


class CatalogService:
    def __init__(self, settings: Settings, storage: StorageService) -> None:
        self.settings = settings
        self.storage = storage
        self.sources = [AmazonSource(), FlipkartSource(), ClickBankSource()]

    def refresh_catalog(self) -> dict:
        with ThreadPoolExecutor(max_workers=len(self.sources)) as executor:
            source_batches = list(executor.map(lambda source: source.fetch_products(), self.sources))

        products: list[AffiliateProduct] = []
        source_totals: dict[str, int] = {}
        for batch in source_batches:
            for product in batch:
                if not beauty_match(f"{product.title} {product.description}", self.settings.beauty_keywords):
                    continue
                self._enrich_product(product)
                products.append(product)
                source_totals[product.source] = source_totals.get(product.source, 0) + 1

        random.shuffle(products)
        self.storage.replace_catalog(products)
        return {"stored": len(products), "sources": source_totals, "updated_at": self.storage.last_updated_at()}

    def build_feed(self, category: str | None = None, limit: int = 24) -> dict:
        products = [product.to_public_dict() for product in self.storage.list_products(category=category, limit=limit)]
        featured = [product.to_public_dict() for product in self.storage.list_featured_products(limit=6)]
        categories = self.storage.list_category_summary()
        updated_at = self.storage.last_updated_at()
        return {
            "brand": {
                "name": "Glowora Luxe",
                "tagline": "Glow Better, Spend Smarter \u2728",
            },
            "categories": categories,
            "featured": featured,
            "products": products,
            "stats": {
                "total_products": self.storage.total_products(),
                "budget_finds": self.storage.count_under_budget(),
                "last_updated_at": updated_at,
            },
        }

    def get_publish_candidate(self, enabled_channels: list[str]) -> AffiliateProduct | None:
        queue = self.storage.get_publish_queue(enabled_channels=enabled_channels, limit=24)
        return queue[0] if queue else None

    def _enrich_product(self, product: AffiliateProduct) -> None:
        price_noise = random.randint(-40, 80)
        product.inventory_left = max(3, min(18, 7 + int(product.score) + (price_noise // 25)))
        if product.source.title() not in product.tags:
            product.tags.append(product.source.title())
        for benefit in product.benefits:
            tag = benefit.title()
            if tag not in product.tags:
                product.tags.append(tag)
        if product.price <= 399 and "Budget Favorite" not in product.tags:
            product.tags.append("Budget Favorite")
        product.updated_at = utc_now()
        product.created_at = product.updated_at - timedelta(minutes=random.randint(15, 240))
