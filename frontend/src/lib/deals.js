export function buildDealMetrics(product) {
  const compareAt = Math.ceil(product.price * (product.is_trending ? 1.38 : 1.24) / 10) * 10;
  const savings = Math.max(compareAt - product.price, 40);
  const savingsPercent = Math.max(Math.round((savings / compareAt) * 100), 10);
  const viewingNow = Math.max(11, Math.round(product.score * 2.4 + (product.is_trending ? 14 : 7)));
  const claimedToday = Math.max(18, Math.round(product.score * 4.8 + product.inventory_left));

  return {
    compareAt,
    savings,
    savingsPercent,
    viewingNow,
    claimedToday,
  };
}

export function buildShareMessage(product) {
  return [
    `Glowora Luxe find: ${product.title}`,
    `Price: ${product.price_label}`,
    `Category: ${product.category}`,
    `Shop: ${product.affiliate_link}`,
  ].join("\n");
}

export async function shareDeal(product) {
  const message = buildShareMessage(product);

  if (navigator.share) {
    await navigator.share({
      title: `Glowora Luxe | ${product.title}`,
      text: message,
      url: product.affiliate_link,
    });
    return "shared";
  }

  if (navigator.clipboard?.writeText) {
    await navigator.clipboard.writeText(message);
    return "copied";
  }

  return "idle";
}

export function whatsappShareUrl(product) {
  return `https://wa.me/?text=${encodeURIComponent(buildShareMessage(product))}`;
}
