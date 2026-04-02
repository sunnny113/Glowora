import { useState } from "react";
import {
  ArrowRight,
  BadgeIndianRupee,
  Copy,
  Flame,
  Heart,
  MessageCircleMore,
  Sparkles,
} from "lucide-react";

import { buildDealMetrics, shareDeal, whatsappShareUrl } from "../lib/deals";

export function ProductCard({ product }) {
  const isBudget = product.price <= 499;
  const metrics = buildDealMetrics(product);
  const [shareState, setShareState] = useState("idle");

  async function handleShare() {
    try {
      const nextState = await shareDeal(product);
      setShareState(nextState);
      window.setTimeout(() => setShareState("idle"), 1600);
    } catch {
      setShareState("idle");
    }
  }

  return (
    <article className="group relative overflow-hidden rounded-[34px] border border-white/80 bg-white/70 p-4 shadow-glass transition duration-300 hover:-translate-y-1.5 hover:shadow-luxe">
      <div className="absolute inset-x-0 top-0 h-36 bg-gradient-to-b from-white/35 to-transparent" />
      <div className="relative overflow-hidden rounded-[28px] bg-sand">
        <img
          src={product.image}
          alt={product.title}
          className="h-72 w-full object-cover transition duration-500 group-hover:scale-105"
        />
        <div className="absolute inset-x-3 top-3 flex items-center justify-between gap-2">
          <span className="rounded-full bg-white/90 px-3 py-1 text-xs font-bold uppercase tracking-[0.22em] text-roseGold">
            {product.category}
          </span>
          <span className="rounded-full bg-mauveInk px-3 py-1 text-xs font-semibold text-white">
            Only {product.inventory_left} left
          </span>
        </div>
        <div className="absolute bottom-3 left-3 rounded-full bg-white/90 px-3 py-1 text-xs font-semibold text-mauveInk shadow-glass">
          {metrics.viewingNow} browsing now
        </div>
      </div>

      <div className="relative px-2 pb-2 pt-5">
        <div className="mb-3 flex flex-wrap gap-2">
          {product.tags.slice(0, 3).map((tag) => (
            <span
              key={tag}
              className="rounded-full bg-blush/35 px-3 py-1 text-xs font-semibold text-mauveInk"
            >
              {tag}
            </span>
          ))}
          {product.is_trending && (
            <span className="rounded-full bg-[#ffe7ef] px-3 py-1 text-xs font-bold text-roseGold">
              <Flame className="mr-1 inline h-3.5 w-3.5" />
              Hot pick
            </span>
          )}
        </div>

        <h3 className="text-xl font-semibold text-mauveInk">{product.title}</h3>
        <p className="mt-2 text-sm leading-6 text-mauveInk/70">{product.description}</p>

        <div className="mt-4 rounded-[24px] bg-white/75 p-4 shadow-[inset_0_1px_0_rgba(255,255,255,0.8)]">
          <div className="flex items-center justify-between gap-3">
            <div>
              <p className="text-xs font-semibold uppercase tracking-[0.2em] text-roseGold">Conversion angle</p>
              <p className="mt-1 text-sm font-semibold text-mauveInk">
                Save about Rs {metrics.savings} off an estimated Rs {metrics.compareAt}
              </p>
            </div>
            <span className="rounded-full bg-[#fff0f4] px-3 py-1 text-sm font-bold text-roseGold">
              -{metrics.savingsPercent}%
            </span>
          </div>
          <div className="mt-3 flex flex-wrap gap-2">
            <span className="rounded-full bg-blush/30 px-3 py-1 text-xs font-semibold text-mauveInk">
              {metrics.claimedToday}+ taps today
            </span>
            <span className="rounded-full bg-blush/30 px-3 py-1 text-xs font-semibold text-mauveInk">
              Best for {product.benefits[0]}
            </span>
          </div>
        </div>

        <div className="mt-4 flex items-center justify-between gap-3">
          <div>
            <p className="inline-flex items-center gap-2 text-3xl font-bold text-roseGold">
              <BadgeIndianRupee className="h-6 w-6" />
              {product.price_label.replace(/[^0-9,.-]/g, "")}
            </p>
            <p className="mt-1 inline-flex items-center gap-2 text-xs uppercase tracking-[0.22em] text-mauveInk/55">
              {isBudget ? (
                <Heart className="h-3.5 w-3.5 text-roseGold" />
              ) : (
                <Sparkles className="h-3.5 w-3.5 text-roseGold" />
              )}
              {isBudget ? "Affordable luxe" : "Premium beauty find"}
            </p>
          </div>
          <a
            href={product.affiliate_link}
            target="_blank"
            rel="noreferrer"
            className="inline-flex items-center gap-2 rounded-full bg-mauveInk px-4 py-3 text-sm font-semibold text-white transition hover:-translate-y-0.5 hover:bg-roseGold"
          >
            Steal This Deal
            <ArrowRight className="h-4 w-4" />
          </a>
        </div>

        <div className="mt-4 grid gap-2 sm:grid-cols-2">
          <a
            href={whatsappShareUrl(product)}
            target="_blank"
            rel="noreferrer"
            className="inline-flex items-center justify-center gap-2 rounded-full bg-white/80 px-4 py-3 text-sm font-semibold text-mauveInk transition hover:-translate-y-0.5 hover:text-roseGold"
          >
            <MessageCircleMore className="h-4 w-4 text-roseGold" />
            Share on WhatsApp
          </a>
          <button
            type="button"
            onClick={handleShare}
            className="inline-flex items-center justify-center gap-2 rounded-full bg-white/80 px-4 py-3 text-sm font-semibold text-mauveInk transition hover:-translate-y-0.5 hover:text-roseGold"
          >
            <Copy className="h-4 w-4 text-roseGold" />
            {shareState === "copied" ? "Copied" : shareState === "shared" ? "Shared" : "Copy Deal"}
          </button>
        </div>
      </div>
    </article>
  );
}
