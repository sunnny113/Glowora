from __future__ import annotations

import random

from backend.models import AffiliateProduct


CATEGORY_COPY = {
    "skincare": {
        "hooks": [
            "Get clear glowing skin fast",
            "Glow game on with this skincare favorite",
            "Your everyday radiance ritual just got better",
        ],
        "best_for": ["glowing skin", "hydration", "daily barrier care", "acne-prone skin"],
        "hashtags": ["#skincare", "#glowingskin", "#beautydeals"],
    },
    "makeup": {
        "hooks": [
            "Soft glam without overspending",
            "Makeup lovers, this one is worth the cart space",
            "Beauty shelf energy on a budget",
        ],
        "best_for": ["daily glam", "weekend looks", "long wear days", "content-ready makeup"],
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
        "hashtags": ["#budgetbeauty", "#beautydeals", "#gloworaluxe"],
    },
}


class CaptionService:
    def generate(self, product: AffiliateProduct, channel: str = "telegram") -> str:
        profile = CATEGORY_COPY.get(product.category, CATEGORY_COPY["budget"])
        hook = random.choice(profile["hooks"])
        best_for = ", ".join(product.benefits[:2]) if product.benefits else random.choice(profile["best_for"])
        hashtags = " ".join(dict.fromkeys(["#gloworaluxe", "#indiafinds", *profile["hashtags"]]))

        base = (
            f"\u2728 {hook}!\n\n"
            f"\U0001F525 {product.title}\n"
            f"\U0001F4B0 Only {product.price_label}\n"
            f"\u2705 Best for {best_for}\n"
            f"\U0001F6CD\uFE0F Source: {product.source.title()}\n\n"
            f"\U0001F449 Buy Now: {product.affiliate_link}\n\n"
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
