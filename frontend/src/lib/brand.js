export const BRAND_NAME = "Glowora Luxe";
export const BRAND_TAGLINE = "Glow Better, Spend Smarter \u2728";
export const BRAND_DESCRIPTION =
  "Glowora Luxe helps India discover premium beauty deals in skincare, cosmetics, and haircare.";

export const brandLinks = {
  telegram: import.meta.env.VITE_TELEGRAM_URL || "#trending",
  instagram: import.meta.env.VITE_INSTAGRAM_URL || "#trending",
};

export function externalLinkProps(url) {
  if (url.startsWith("http://") || url.startsWith("https://")) {
    return {
      href: url,
      target: "_blank",
      rel: "noreferrer",
    };
  }

  return { href: url };
}
