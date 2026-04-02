import { ProductCard } from "./ProductCard";

export function ProductGrid({ loading, error, products }) {
  return (
    <section id="deals" className="px-4 pb-24 pt-8 md:px-8">
      <div className="mx-auto max-w-7xl">
        <div className="mb-8 flex flex-col gap-3 md:flex-row md:items-end md:justify-between">
          <div>
            <p className="text-sm font-semibold uppercase tracking-[0.3em] text-roseGold">Shop the edit</p>
            <h2 className="mt-2 font-display text-4xl font-semibold text-mauveInk">
              Beauty picks built to convert faster
            </h2>
          </div>
          <p className="max-w-xl text-sm leading-7 text-mauveInk/70">
            Each card now leads with stronger urgency, clearer savings, and low-friction sharing so Glowora Luxe feels more viral without getting noisy.
          </p>
        </div>

        <div className="mb-6 flex flex-wrap gap-3">
          <span className="rounded-full bg-white/80 px-4 py-2 text-xs font-semibold uppercase tracking-[0.2em] text-mauveInk">
            Premium feel
          </span>
          <span className="rounded-full bg-white/80 px-4 py-2 text-xs font-semibold uppercase tracking-[0.2em] text-mauveInk">
            Faster urgency cues
          </span>
          <span className="rounded-full bg-white/80 px-4 py-2 text-xs font-semibold uppercase tracking-[0.2em] text-mauveInk">
            Shareable deal actions
          </span>
        </div>

        {loading && (
          <div className="grid gap-5 md:grid-cols-2 xl:grid-cols-3">
            {Array.from({ length: 6 }).map((_, index) => (
              <div
                key={index}
                className="glass-panel h-[520px] animate-pulse rounded-[34px] border border-white/80"
              />
            ))}
          </div>
        )}

        {!loading && error && (
          <div className="glass-panel rounded-[28px] px-6 py-8 text-center text-mauveInk">
            <p className="text-lg font-semibold">{error}</p>
          </div>
        )}

        {!loading && !error && (
          <div className="grid gap-5 md:grid-cols-2 xl:grid-cols-3">
            {products.map((product) => (
              <ProductCard key={product.id} product={product} />
            ))}
          </div>
        )}
      </div>
    </section>
  );
}
