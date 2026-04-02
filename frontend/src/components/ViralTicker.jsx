import { Flame, Instagram, Send, Sparkles } from "lucide-react";

import { brandLinks, externalLinkProps } from "../lib/brand";

const tickerItems = [
  "Glass-skin serums people save fast",
  "Budget makeup under Rs 499",
  "Hair repair picks with soft-luxe vibes",
  "Fresh affiliate drops every 1 to 2 hours",
  "Shareable beauty finds for reels and chats",
];

export function ViralTicker() {
  return (
    <section className="px-4 pt-4 md:px-8">
      <div className="glass-panel mx-auto flex max-w-7xl flex-col gap-3 overflow-hidden rounded-[28px] border border-white/80 px-4 py-3 shadow-glass md:flex-row md:items-center md:justify-between">
        <div className="flex items-center gap-2 text-sm font-semibold uppercase tracking-[0.26em] text-roseGold">
          <Flame className="h-4 w-4" />
          Viral beauty drop
        </div>
        <div className="ticker-mask flex-1 overflow-hidden">
          <div className="ticker-track flex min-w-max items-center gap-8 text-sm font-medium text-mauveInk/80">
            {[...tickerItems, ...tickerItems].map((item, index) => (
              <span key={`${item}-${index}`} className="inline-flex items-center gap-3">
                <Sparkles className="h-4 w-4 text-roseGold" />
                {item}
              </span>
            ))}
          </div>
        </div>
        <div className="flex flex-wrap items-center gap-2">
          <a
            {...externalLinkProps(brandLinks.telegram)}
            className="inline-flex items-center gap-2 rounded-full bg-white/80 px-4 py-2 text-xs font-semibold uppercase tracking-[0.2em] text-mauveInk transition hover:-translate-y-0.5 hover:text-roseGold"
          >
            <Send className="h-3.5 w-3.5 text-roseGold" />
            Join alerts
          </a>
          <a
            {...externalLinkProps(brandLinks.instagram)}
            className="inline-flex items-center gap-2 rounded-full bg-mauveInk px-4 py-2 text-xs font-semibold uppercase tracking-[0.2em] text-white transition hover:-translate-y-0.5 hover:bg-roseGold"
          >
            <Instagram className="h-3.5 w-3.5" />
            Follow drops
          </a>
        </div>
      </div>
    </section>
  );
}
