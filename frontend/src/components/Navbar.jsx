import { ArrowRight, Instagram, Send } from "lucide-react";

import { brandLinks, externalLinkProps } from "../lib/brand";
import { BrandMark } from "./BrandMark";

export function Navbar() {
  return (
    <header className="sticky top-0 z-30 px-4 pt-4 md:px-8">
      <nav className="glass-panel mx-auto flex max-w-7xl items-center justify-between rounded-[28px] px-5 py-4 shadow-glass md:px-7">
        <BrandMark />
        <div className="hidden items-center gap-6 text-sm font-medium text-mauveInk/80 md:flex">
          <a href="#deals" className="transition hover:text-roseGold">
            Deals
          </a>
          <a href="#trending" className="transition hover:text-roseGold">
            Trending
          </a>
          <a href="#categories" className="transition hover:text-roseGold">
            Categories
          </a>
        </div>
        <div className="flex items-center gap-2">
          <a
            {...externalLinkProps(brandLinks.instagram)}
            className="hidden rounded-full bg-white/70 px-3 py-2 text-xs font-semibold text-mauveInk transition hover:-translate-y-0.5 hover:text-roseGold md:inline-flex"
          >
            <Instagram className="mr-2 h-4 w-4 text-roseGold" />
            Viral on social
          </a>
          <a
            {...externalLinkProps(brandLinks.telegram)}
            className="hidden rounded-full bg-white/70 px-3 py-2 text-xs font-semibold text-mauveInk transition hover:-translate-y-0.5 hover:text-roseGold lg:inline-flex"
          >
            <Send className="mr-2 h-4 w-4 text-roseGold" />
            Join alerts
          </a>
          <a
            href="#trending"
            className="inline-flex items-center gap-2 rounded-full bg-mauveInk px-4 py-3 text-sm font-semibold text-white transition hover:-translate-y-0.5 hover:bg-roseGold"
          >
            Shop Viral Picks
            <ArrowRight className="h-4 w-4" />
          </a>
        </div>
      </nav>
    </header>
  );
}
