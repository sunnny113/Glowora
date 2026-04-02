import { Instagram, Send, Sparkles } from "lucide-react";

import { brandLinks, externalLinkProps } from "../lib/brand";
import { BrandMark } from "./BrandMark";

export function Footer() {
  return (
    <footer className="px-4 pb-10 md:px-8">
      <div className="glass-panel mx-auto flex max-w-7xl flex-col gap-6 rounded-[34px] px-6 py-7 shadow-glass md:flex-row md:items-center md:justify-between">
        <div>
          <BrandMark />
          <p className="mt-4 max-w-xl text-sm leading-7 text-mauveInk/70">
            Glowora Luxe curates beauty deals that feel feminine, polished, and premium across skincare, makeup, and haircare.
          </p>
        </div>
        <div className="flex flex-wrap gap-3">
          <a
            {...externalLinkProps(brandLinks.instagram)}
            className="rounded-full bg-white/80 px-4 py-3 text-sm font-semibold text-mauveInk transition hover:-translate-y-0.5 hover:text-roseGold"
          >
            <Instagram className="mr-2 inline h-4 w-4 text-roseGold" />
            Follow the brand
          </a>
          <a
            {...externalLinkProps(brandLinks.telegram)}
            className="rounded-full bg-white/80 px-4 py-3 text-sm font-semibold text-mauveInk transition hover:-translate-y-0.5 hover:text-roseGold"
          >
            <Send className="mr-2 inline h-4 w-4 text-roseGold" />
            Join deal alerts
          </a>
          <span className="rounded-full bg-white/80 px-4 py-3 text-sm font-semibold text-mauveInk">
            <Sparkles className="mr-2 inline h-4 w-4 text-roseGold" />
            Styled to convert
          </span>
        </div>
      </div>
    </footer>
  );
}
