import { BRAND_NAME, BRAND_TAGLINE } from "../lib/brand";

export function BrandMark({ compact = false }) {
  return (
    <div className="flex items-center gap-3">
      <div className="glass-panel flex h-12 w-12 items-center justify-center rounded-2xl shadow-float">
        <img
          src="/brand/favicon.svg"
          alt="Glowora Luxe icon"
          className="h-8 w-8 object-contain"
        />
      </div>
      {!compact && (
        <div>
          <p className="font-display text-3xl font-semibold leading-none text-mauveInk">{BRAND_NAME}</p>
          <p className="text-xs uppercase tracking-[0.32em] text-roseGold">{BRAND_TAGLINE}</p>
        </div>
      )}
    </div>
  );
}
