import { ArrowRight, ShieldCheck, Sparkles, Stars } from "lucide-react";

export function Hero({ heroImage, stats }) {
  return (
    <section className="relative overflow-hidden px-4 pb-12 pt-8 md:px-8 md:pb-16 md:pt-10">
      <div className="mx-auto grid max-w-7xl gap-8 lg:grid-cols-[1.08fr_0.92fr] lg:items-center">
        <div className="relative">
          <div className="mb-5 inline-flex items-center gap-2 rounded-full border border-white/70 bg-white/70 px-4 py-2 text-sm font-semibold text-roseGold shadow-glass">
            <Sparkles className="h-4 w-4" />
            Premium beauty affiliate brand for India
          </div>
          <h1 className="max-w-2xl font-display text-6xl leading-[0.9] text-mauveInk sm:text-7xl lg:text-8xl">
            Glow Deals for You ✨
          </h1>
          <p className="text-balance mt-6 max-w-xl text-lg leading-8 text-mauveInk/75 md:text-xl">
            Discover skincare, cosmetics, and haircare finds that feel luxe, look beautiful on your shelf,
            and stay smart on your spend.
          </p>

          <div className="mt-8 flex flex-wrap gap-4">
            <a
              href="#deals"
              className="inline-flex items-center gap-2 rounded-full bg-mauveInk px-6 py-4 text-base font-semibold text-white transition hover:-translate-y-0.5 hover:bg-roseGold"
            >
              Explore Today&apos;s Picks
              <ArrowRight className="h-5 w-5" />
            </a>
            <a
              href="#trending"
              className="inline-flex items-center gap-2 rounded-full border border-white/80 bg-white/70 px-6 py-4 text-base font-semibold text-mauveInk shadow-glass transition hover:-translate-y-0.5"
            >
              <Stars className="h-5 w-5 text-roseGold" />
              See Trending
            </a>
          </div>

          <div className="mt-10 grid gap-4 sm:grid-cols-3">
            <div className="glass-panel soft-card rounded-[28px] p-5">
              <p className="text-xs uppercase tracking-[0.28em] text-roseGold">Catalog</p>
              <p className="mt-3 text-3xl font-semibold text-mauveInk">{stats.total_products}+</p>
              <p className="mt-1 text-sm text-mauveInk/70">Beauty deals curated across top networks</p>
            </div>
            <div className="glass-panel soft-card rounded-[28px] p-5">
              <p className="text-xs uppercase tracking-[0.28em] text-roseGold">Budget Love</p>
              <p className="mt-3 text-3xl font-semibold text-mauveInk">{stats.budget_finds}</p>
              <p className="mt-1 text-sm text-mauveInk/70">Finds under ₹499 worth the cart space</p>
            </div>
            <div className="glass-panel soft-card rounded-[28px] p-5">
              <p className="text-xs uppercase tracking-[0.28em] text-roseGold">Brand Promise</p>
              <div className="mt-3 flex items-center gap-2 text-lg font-semibold text-mauveInk">
                <ShieldCheck className="h-5 w-5 text-roseGold" />
                Smart spends only
              </div>
              <p className="mt-1 text-sm text-mauveInk/70">Polished deals with a feminine editorial feel</p>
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
                alt="Glowora beauty editorial"
                className="h-[500px] w-full rounded-[30px] object-cover object-center"
              />
            </div>
            <div className="glass-panel absolute -bottom-5 left-4 rounded-[26px] px-5 py-4 shadow-glass">
              <p className="text-xs uppercase tracking-[0.28em] text-roseGold">Today&apos;s vibe</p>
              <p className="mt-2 font-display text-2xl font-semibold text-mauveInk">Soft luxe beauty energy</p>
            </div>
            <div className="glass-panel absolute -right-4 top-8 rounded-[24px] px-4 py-4 shadow-glass">
              <p className="text-xs uppercase tracking-[0.24em] text-roseGold">Fresh drop</p>
              <p className="mt-1 text-sm font-semibold text-mauveInk">New affiliate finds every 1 to 2 hours</p>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
