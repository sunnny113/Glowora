import { ArrowRight, Instagram, Send } from "lucide-react";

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
          <span className="hidden rounded-full bg-white/70 px-3 py-2 text-xs font-semibold text-mauveInk md:inline-flex">
            <Instagram className="mr-2 h-4 w-4 text-roseGold" />
            Insta-ready
          </span>
          <span className="hidden rounded-full bg-white/70 px-3 py-2 text-xs font-semibold text-mauveInk lg:inline-flex">
            <Send className="mr-2 h-4 w-4 text-roseGold" />
            Telegram drops
          </span>
          <a
            href="#deals"
            className="inline-flex items-center gap-2 rounded-full bg-mauveInk px-4 py-3 text-sm font-semibold text-white transition hover:-translate-y-0.5 hover:bg-roseGold"
          >
            Shop Picks
            <ArrowRight className="h-4 w-4" />
          </a>
        </div>
      </nav>
    </header>
  );
}
