import { ArrowRight, Flame, Send, Sparkles, Stars } from "lucide-react";

import { brandLinks, externalLinkProps } from "../lib/brand";

export function Hero({ heroImage, stats }) {
  return (
    <section className="relative overflow-hidden px-4 pb-12 pt-8 md:px-8 md:pb-16 md:pt-10">
      <div className="mx-auto grid max-w-7xl gap-8 lg:grid-cols-[1.08fr_0.92fr] lg:items-center">
        <div className="relative">
          <div className="mb-5 inline-flex items-center gap-2 rounded-full border border-white/70 bg-white/70 px-4 py-2 text-sm font-semibold text-roseGold shadow-glass">
            <Sparkles className="h-4 w-4" />
            Viral beauty deals curated for India
          </div>
          <h1 className="max-w-3xl font-display text-6xl leading-[0.9] text-mauveInk sm:text-7xl lg:text-8xl">
            Shop the beauty drops people want to save before they scroll away
          </h1>
          <p className="text-balance mt-6 max-w-2xl text-lg leading-8 text-mauveInk/75 md:text-xl">
            Glowora Luxe turns skincare, makeup, and haircare finds into share-worthy beauty drops with premium styling, smarter pricing, and cleaner reasons to click.
          </p>

          <div className="mt-6 flex flex-wrap gap-2">
            <span className="rounded-full bg-white/75 px-4 py-2 text-sm font-semibold text-mauveInk shadow-glass">
              Fast-moving skincare
            </span>
            <span className="rounded-full bg-white/75 px-4 py-2 text-sm font-semibold text-mauveInk shadow-glass">
              Budget beauty edits
            </span>
            <span className="rounded-full bg-white/75 px-4 py-2 text-sm font-semibold text-mauveInk shadow-glass">
              Share-first product drops
            </span>
          </div>

          <div className="mt-8 flex flex-wrap gap-4">
            <a
              href="#trending"
              className="inline-flex items-center gap-2 rounded-full bg-mauveInk px-6 py-4 text-base font-semibold text-white transition hover:-translate-y-0.5 hover:bg-roseGold"
            >
              Shop Viral Picks
              <ArrowRight className="h-5 w-5" />
            </a>
            <a
              {...externalLinkProps(brandLinks.telegram)}
              className="inline-flex items-center gap-2 rounded-full border border-white/80 bg-white/70 px-6 py-4 text-base font-semibold text-mauveInk shadow-glass transition hover:-translate-y-0.5"
            >
              <Send className="h-5 w-5 text-roseGold" />
              Join Glow Alerts
            </a>
          </div>

          <div className="mt-10 grid gap-4 sm:grid-cols-3">
            <div className="glass-panel soft-card rounded-[28px] p-5">
              <p className="text-xs uppercase tracking-[0.28em] text-roseGold">Catalog</p>
              <p className="mt-3 text-3xl font-semibold text-mauveInk">{stats.total_products}+</p>
              <p className="mt-1 text-sm text-mauveInk/70">Beauty deals curated across top affiliate sources</p>
            </div>
            <div className="glass-panel soft-card rounded-[28px] p-5">
              <p className="text-xs uppercase tracking-[0.28em] text-roseGold">Budget Love</p>
              <p className="mt-3 text-3xl font-semibold text-mauveInk">{stats.budget_finds}</p>
              <p className="mt-1 text-sm text-mauveInk/70">Low-price finds placed to convert fast</p>
            </div>
            <div className="glass-panel soft-card rounded-[28px] p-5">
              <p className="text-xs uppercase tracking-[0.28em] text-roseGold">Why It Clicks</p>
              <div className="mt-3 flex items-center gap-2 text-lg font-semibold text-mauveInk">
                <Flame className="h-5 w-5 text-roseGold" />
                Trend energy plus trust
              </div>
              <p className="mt-1 text-sm text-mauveInk/70">Editorial beauty styling with cleaner conversion cues</p>
            </div>
          </div>
        </div>

        <div className="relative">
          <div className="absolute -left-3 top-8 hidden h-28 w-28 rounded-full bg-blush/45 blur-3xl lg:block" />
          <div className="absolute bottom-6 right-4 hidden h-36 w-36 rounded-full bg-lavenderMist blur-3xl lg:block" />
          <div className="relative animate-drift">
            <div className="glass-panel rounded-[38px] border border-white/80 p-4 shadow-luxe">
              <img
                src={heroImage}
                alt="Glowora Luxe beauty editorial"
                className="h-[500px] w-full rounded-[30px] object-cover object-center"
              />
            </div>
            <div className="glass-panel absolute -bottom-5 left-4 rounded-[26px] px-5 py-4 shadow-glass">
              <p className="text-xs uppercase tracking-[0.28em] text-roseGold">Today&apos;s vibe</p>
              <p className="mt-2 font-display text-2xl font-semibold text-mauveInk">
                Soft-luxe beauty with reel-ready appeal
              </p>
            </div>
            <div className="glass-panel absolute -right-4 top-8 rounded-[24px] px-4 py-4 shadow-glass">
              <p className="text-xs uppercase tracking-[0.24em] text-roseGold">Fresh drop</p>
              <p className="mt-1 text-sm font-semibold text-mauveInk">
                New affiliate finds, captions, and share hooks every 1 to 2 hours
              </p>
            </div>
            <div className="glass-panel absolute right-8 top-[56%] hidden rounded-[24px] px-4 py-4 shadow-glass md:block">
              <p className="text-xs uppercase tracking-[0.24em] text-roseGold">Trend signal</p>
              <div className="mt-2 flex items-center gap-2 text-sm font-semibold text-mauveInk">
                <Stars className="h-4 w-4 text-roseGold" />
                Scroll-stopping beauty finds
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
