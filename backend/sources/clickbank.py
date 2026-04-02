from __future__ import annotations

from backend.models import AffiliateProduct
from backend.sources.base import AffiliateSource
from backend.sources.mock_catalog import CLICKBANK_PRODUCTS


class ClickBankSource(AffiliateSource):
    source_name = "clickbank"

    def fetch_products(self) -> list[AffiliateProduct]:
        return [AffiliateProduct(source=self.source_name, **entry) for entry in CLICKBANK_PRODUCTS]
