from __future__ import annotations

from backend.models import AffiliateProduct
from backend.sources.base import AffiliateSource
from backend.sources.mock_catalog import FLIPKART_PRODUCTS


class FlipkartSource(AffiliateSource):
    source_name = "flipkart"

    def fetch_products(self) -> list[AffiliateProduct]:
        return [AffiliateProduct(source=self.source_name, **entry) for entry in FLIPKART_PRODUCTS]
