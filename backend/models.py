from __future__ import annotations

import hashlib
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone


CATEGORY_RULES = {
    "skincare": [
        "skincare",
        "serum",
        "cleanser",
        "face wash",
        "cream",
        "moisturizer",
        "sunscreen",
        "mask",
        "toner",
    ],
    "makeup": [
        "makeup",
        "lipstick",
        "foundation",
        "eyeliner",
        "blush",
        "concealer",
        "mascara",
        "compact",
        "kajal",
    ],
    "haircare": [
        "haircare",
        "hair oil",
        "hair serum",
        "shampoo",
        "conditioner",
        "scalp",
        "hair mask",
        "hair fall",
    ],
}

BENEFIT_RULES = {
    "glow": ["glow", "radiance", "brightening", "vitamin c", "dewy"],
    "acne care": ["acne", "clarifying", "blemish", "oil control", "salicylic"],
    "hydration": ["hydration", "hydrating", "hyaluronic", "moisture", "barrier"],
    "sun protection": ["spf", "sunscreen", "sun", "uv"],
    "repair": ["repair", "strength", "frizz", "damage", "keratin"],
    "everyday glam": ["matte", "long wear", "pigment", "glam", "party"],
}


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def infer_category(text: str) -> str:
    lowered = text.lower()
    for category, keywords in CATEGORY_RULES.items():
        if any(keyword in lowered for keyword in keywords):
            return category
    return "budget"


def infer_benefits(text: str) -> list[str]:
    lowered = text.lower()
    found = [name for name, keywords in BENEFIT_RULES.items() if any(word in lowered for word in keywords)]
    return found or ["daily use"]


def beauty_match(text: str, keywords: list[str]) -> bool:
    lowered = text.lower()
    return any(keyword.lower() in lowered for keyword in keywords)


def badge_tags(price: float, category: str, trending_score: float) -> list[str]:
    tags: list[str] = []
    if trending_score >= 8.5:
        tags.append("Trending 🔥")
    if price <= 499:
        tags.append("Under ₹499")
    if category == "skincare":
        tags.append("Glow Essential")
    if category == "makeup":
        tags.append("Viral Pick")
    if category == "haircare":
        tags.append("Salon Style")
    return tags


@dataclass(slots=True)
class AffiliateProduct:
    title: str
    price: float
    affiliate_link: str
    image: str
    source: str
    description: str = ""
    category: str = ""
    product_type: str = "beauty"
    tags: list[str] = field(default_factory=list)
    benefits: list[str] = field(default_factory=list)
    currency: str = "INR"
    inventory_left: int = 9
    is_trending: bool = False
    score: float = 0.0
    created_at: datetime = field(default_factory=utc_now)
    updated_at: datetime = field(default_factory=utc_now)
    id: str = ""

    def __post_init__(self) -> None:
        normalized_text = f"{self.title} {self.description}".strip()
        if not self.category:
            self.category = infer_category(normalized_text)
        if not self.benefits:
            self.benefits = infer_benefits(normalized_text)
        if not self.score:
            self.score = self._calculate_score()
        self.is_trending = self.score >= 8.5
        extra_tags = badge_tags(self.price, self.category, self.score)
        for tag in extra_tags:
            if tag not in self.tags:
                self.tags.append(tag)
        if not self.id:
            raw_key = f"{self.source}|{self.title}|{self.affiliate_link}".encode("utf-8")
            self.id = hashlib.sha1(raw_key).hexdigest()[:16]

    def _calculate_score(self) -> float:
        benefit_bonus = min(len(self.benefits) * 1.2, 3.6)
        budget_bonus = 2.2 if self.price <= 699 else 0.6
        category_bonus = {"skincare": 2.8, "makeup": 2.4, "haircare": 2.2}.get(self.category, 1.8)
        title_bonus = 0.8 if any(word in self.title.lower() for word in ["vitamin", "matte", "spf", "repair"]) else 0.0
        return round(2.0 + benefit_bonus + budget_bonus + category_bonus + title_bonus, 2)

    @property
    def price_label(self) -> str:
        return f"₹{self.price:,.0f}"

    def to_public_dict(self) -> dict:
        payload = asdict(self)
        payload["created_at"] = self.created_at.isoformat()
        payload["updated_at"] = self.updated_at.isoformat()
        payload["price_label"] = self.price_label
        return payload
