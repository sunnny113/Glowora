from __future__ import annotations

from backend.models import AffiliateProduct
from backend.sources.base import AffiliateSource
from backend.sources.mock_catalog import AMAZON_PRODUCTS


class AmazonSource(AffiliateSource):
    source_name = "amazon"

    def fetch_products(self) -> list[AffiliateProduct]:
        return [AffiliateProduct(source=self.source_name, **entry) for entry in AMAZON_PRODUCTS]
