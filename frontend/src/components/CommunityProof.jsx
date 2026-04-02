import { ArrowUpRight, HeartHandshake, Rocket, ShieldCheck, Sparkles } from "lucide-react";

import { brandLinks, externalLinkProps } from "../lib/brand";

const reasons = [
  {
    icon: Sparkles,
    eyebrow: "Beauty-first curation",
    title: "Only beauty deals that match the Glowora Luxe moodboard",
    copy: "Skincare, makeup, and haircare picks are filtered to feel polished, feminine, and worth sharing.",
  },
  {
    icon: Rocket,
    eyebrow: "Shareable by design",
    title: "Built for Telegram drops, reels, and WhatsApp-forward energy",
    copy: "The strongest deals now have clearer hooks, fast urgency cues, and low-friction sharing actions.",
  },
  {
    icon: ShieldCheck,
    eyebrow: "Conversion-minded trust",
    title: "Premium vibe without fake scarcity or noisy discount clutter",
    copy: "Glowora Luxe leans on smart proof, cleaner pricing, and direct CTAs so the page feels premium and still sells.",
  },
];

export function CommunityProof() {
  return (
    <section className="px-4 py-8 md:px-8">
      <div className="mx-auto grid max-w-7xl gap-5 lg:grid-cols-[1.05fr_0.95fr]">
        <div className="glass-panel rounded-[36px] px-6 py-7 shadow-glass md:px-8 md:py-8">
          <p className="text-sm font-semibold uppercase tracking-[0.3em] text-roseGold">Why Glowora Luxe spreads</p>
          <h2 className="mt-3 max-w-2xl font-display text-4xl font-semibold text-mauveInk md:text-5xl">
            A beauty brand people want to follow, not just visit once
          </h2>
          <p className="mt-4 max-w-2xl text-base leading-8 text-mauveInk/72">
            Glowora Luxe leans more editorial, more trend-aware, and more share-friendly so each deal feels like a creator recommendation instead of a generic affiliate post.
          </p>
          <div className="mt-6 flex flex-wrap gap-3">
            <a
              {...externalLinkProps(brandLinks.telegram)}
              className="inline-flex items-center gap-2 rounded-full bg-mauveInk px-5 py-3 text-sm font-semibold text-white transition hover:-translate-y-0.5 hover:bg-roseGold"
            >
              <HeartHandshake className="h-4 w-4" />
              Join Glow Alerts
            </a>
            <a
              href="#deals"
              className="inline-flex items-center gap-2 rounded-full border border-white/80 bg-white/75 px-5 py-3 text-sm font-semibold text-mauveInk shadow-glass transition hover:-translate-y-0.5 hover:text-roseGold"
            >
              Shop the best sellers
              <ArrowUpRight className="h-4 w-4" />
            </a>
          </div>
        </div>

        <div className="grid gap-4">
          {reasons.map(({ icon: Icon, eyebrow, title, copy }) => (
            <article key={title} className="glass-panel rounded-[30px] px-5 py-5 shadow-glass">
              <div className="flex items-start gap-4">
                <div className="flex h-12 w-12 items-center justify-center rounded-2xl bg-white/85 text-roseGold shadow-float">
                  <Icon className="h-5 w-5" />
                </div>
                <div>
                  <p className="text-xs font-semibold uppercase tracking-[0.24em] text-roseGold">{eyebrow}</p>
                  <h3 className="mt-2 text-lg font-semibold text-mauveInk">{title}</h3>
                  <p className="mt-2 text-sm leading-7 text-mauveInk/72">{copy}</p>
                </div>
              </div>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
}
