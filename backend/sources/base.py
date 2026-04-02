from __future__ import annotations

from abc import ABC, abstractmethod

from backend.models import AffiliateProduct


class AffiliateSource(ABC):
    source_name: str = "generic"

    @abstractmethod
    def fetch_products(self) -> list[AffiliateProduct]:
        raise NotImplementedError
