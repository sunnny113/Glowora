import { ArrowRight, Instagram, Send } from "lucide-react";

import { brandLinks, externalLinkProps } from "../lib/brand";

export function StickyCTA() {
  return (
    <div className="pointer-events-none fixed inset-x-0 bottom-4 z-40 px-4 md:px-8">
      <div className="pointer-events-auto mx-auto flex max-w-4xl flex-col gap-3 rounded-[28px] border border-white/80 bg-[linear-gradient(135deg,rgba(90,65,85,0.95),rgba(198,139,123,0.92))] px-4 py-4 text-white shadow-[0_25px_60px_rgba(90,65,85,0.28)] backdrop-blur xl:flex-row xl:items-center xl:justify-between">
        <div>
          <p className="text-xs font-semibold uppercase tracking-[0.28em] text-white/75">Glowora Luxe conversion layer</p>
          <p className="mt-2 text-sm font-medium text-white/90 md:text-base">
            Catch fast-moving beauty drops before they disappear and keep the brand in your daily scroll.
          </p>
        </div>
        <div className="flex flex-wrap gap-2">
          <a
            {...externalLinkProps(brandLinks.telegram)}
            className="inline-flex items-center justify-center gap-2 rounded-full bg-white px-4 py-3 text-sm font-semibold text-mauveInk transition hover:-translate-y-0.5 hover:text-roseGold"
          >
            <Send className="h-4 w-4 text-roseGold" />
            Join Telegram
          </a>
          <a
            {...externalLinkProps(brandLinks.instagram)}
            className="inline-flex items-center justify-center gap-2 rounded-full border border-white/30 px-4 py-3 text-sm font-semibold text-white transition hover:-translate-y-0.5 hover:bg-white/10"
          >
            <Instagram className="h-4 w-4" />
            Follow Instagram
          </a>
          <a
            href="#trending"
            className="inline-flex items-center justify-center gap-2 rounded-full bg-roseGold px-4 py-3 text-sm font-semibold text-white transition hover:-translate-y-0.5"
          >
            Shop Viral Picks
            <ArrowRight className="h-4 w-4" />
          </a>
        </div>
      </div>
    </div>
  );
}
