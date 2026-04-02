import { ArrowUpRight, Flame } from "lucide-react";

import { buildDealMetrics } from "../lib/deals";

export function TrendingStrip({ products }) {
  return (
    <section id="trending" className="px-4 py-8 md:px-8">
      <div className="mx-auto max-w-7xl">
        <div className="mb-5 flex items-center justify-between">
          <div>
            <p className="text-sm font-semibold uppercase tracking-[0.3em] text-roseGold">Trending now</p>
            <h2 className="mt-2 font-display text-4xl font-semibold text-mauveInk">The Glowora Luxe edit</h2>
          </div>
          <div className="hidden items-center gap-2 rounded-full bg-white/70 px-4 py-2 text-sm font-semibold text-mauveInk md:inline-flex">
            <Flame className="h-4 w-4 text-roseGold" />
            Viral beauty energy, curated for conversion
          </div>
        </div>
        <div className="grid gap-4 lg:grid-cols-3">
          {products.slice(0, 3).map((product) => {
            const metrics = buildDealMetrics(product);

            return (
              <article
                key={product.id}
                className="glass-panel group overflow-hidden rounded-[32px] border border-white/80 p-4 shadow-glass transition hover:-translate-y-1"
              >
                <div className="relative overflow-hidden rounded-[26px]">
                  <img
                    src={product.image}
                    alt={product.title}
                    className="h-60 w-full object-cover transition duration-500 group-hover:scale-105"
                  />
                  <span className="absolute left-4 top-4 rounded-full bg-white/85 px-3 py-1 text-xs font-bold uppercase tracking-[0.2em] text-roseGold">
                    Most shared
                  </span>
                  <span className="absolute bottom-4 right-4 rounded-full bg-mauveInk px-3 py-1 text-xs font-semibold text-white">
                    {metrics.viewingNow} browsing now
                  </span>
                </div>
                <div className="px-2 pb-2 pt-4">
                  <div className="flex items-center justify-between gap-3">
                    <h3 className="text-lg font-semibold text-mauveInk">{product.title}</h3>
                    <span className="rounded-full bg-blush/35 px-3 py-1 text-sm font-bold text-roseGold">
                      {product.price_label}
                    </span>
                  </div>
                  <p className="mt-3 text-sm text-mauveInk/70">{product.description}</p>
                  <div className="mt-4 flex flex-wrap gap-2">
                    <span className="rounded-full bg-white/75 px-3 py-1 text-xs font-semibold text-mauveInk">
                      Save about Rs {metrics.savings}
                    </span>
                    <span className="rounded-full bg-white/75 px-3 py-1 text-xs font-semibold text-mauveInk">
                      {metrics.claimedToday}+ taps today
                    </span>
                  </div>
                  <a
                    href={product.affiliate_link}
                    target="_blank"
                    rel="noreferrer"
                    className="mt-4 inline-flex items-center gap-2 text-sm font-semibold text-mauveInk transition hover:text-roseGold"
                  >
                    Shop this pick
                    <ArrowUpRight className="h-4 w-4" />
                  </a>
                </div>
              </article>
            );
          })}
        </div>
      </div>
    </section>
  );
}
