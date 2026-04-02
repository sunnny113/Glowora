from __future__ import annotations

import random

from backend.models import AffiliateProduct


CATEGORY_COPY = {
    "skincare": {
        "hooks": [
            "Clear, hydrated skin starts here",
            "Glow game on with this skincare favorite",
            "Your everyday radiance ritual just got better",
        ],
        "best_for": ["glow", "hydration", "daily barrier care", "acne-prone skin"],
        "hashtags": ["#skincare", "#glowingskin", "#beautydeals"],
    },
    "makeup": {
        "hooks": [
            "Soft glam without overspending",
            "Makeup lovers, this one is worth the cart space",
            "Beauty shelf energy on a budget",
        ],
        "best_for": ["office glam", "weekend looks", "long wear days", "content-ready makeup"],
        "hashtags": ["#makeuplove", "#beautyfinds", "#viralbeauty"],
    },
    "haircare": {
        "hooks": [
            "Smoother, shinier hair starts with the right routine",
            "Hair days feel better with this pick",
            "Salon-like shine without salon pricing",
        ],
        "best_for": ["frizz control", "shine", "repair", "wash-day care"],
        "hashtags": ["#haircare", "#hairgoals", "#beautysteals"],
    },
    "budget": {
        "hooks": [
            "Premium feel, budget-friendly spend",
            "Affordable beauty with main-character energy",
            "A smart beauty buy that still feels luxe",
        ],
        "best_for": ["daily use", "smart savings", "starter routines", "giftable picks"],
        "hashtags": ["#budgetbeauty", "#beautydeals", "#glowora"],
    },
}


class CaptionService:
    def generate(self, product: AffiliateProduct, channel: str = "telegram") -> str:
        profile = CATEGORY_COPY.get(product.category, CATEGORY_COPY["budget"])
        hook = random.choice(profile["hooks"])
        best_for = ", ".join(product.benefits[:2]) if product.benefits else random.choice(profile["best_for"])
        hashtags = " ".join(dict.fromkeys(["#glowora", "#indiafinds", *profile["hashtags"]]))

        base = (
            f"✨ {hook}!\n\n"
            f"🔥 {product.title}\n"
            f"💰 Only {product.price_label}\n"
            f"✅ Best for {best_for}\n"
            f"🛍️ Source: {product.source.title()}\n\n"
            f"👉 Buy Now: {product.affiliate_link}\n\n"
            f"{hashtags}"
        )

        if channel == "instagram":
            return (
                f"{hook}.\n\n"
                f"{product.title}\n"
                f"{product.price_label} and worth a spot in your routine.\n"
                f"Best for {best_for}.\n\n"
                f"Shop here: {product.affiliate_link}\n\n"
                f"{hashtags} #beautyindia #glowbetter"
            )
        return base
