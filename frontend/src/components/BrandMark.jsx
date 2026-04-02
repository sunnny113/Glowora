export function BrandMark({ compact = false }) {
  return (
    <div className="flex items-center gap-3">
      <div className="glass-panel flex h-12 w-12 items-center justify-center rounded-2xl shadow-float">
        <img
          src="/brand/favicon.svg"
          alt="Glowora icon"
          className="h-8 w-8 object-contain"
        />
      </div>
      {!compact && (
        <div>
          <p className="font-display text-3xl font-semibold leading-none text-mauveInk">
            Glowora
          </p>
          <p className="text-xs uppercase tracking-[0.32em] text-roseGold">
            Glow Better, Spend Smarter
          </p>
        </div>
      )}
    </div>
  );
}
