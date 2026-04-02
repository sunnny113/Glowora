export function CategoryPills({ categories, activeCategory, onSelect }) {
  return (
    <section id="categories" className="px-4 py-5 md:px-8">
      <div className="mx-auto flex max-w-7xl flex-wrap gap-3">
        {categories.map((category) => {
          const isActive = activeCategory === category.slug;
          return (
            <button
              key={category.slug}
              type="button"
              onClick={() => onSelect(category.slug)}
              className={[
                "rounded-full px-5 py-3 text-sm font-semibold transition",
                isActive
                  ? "bg-mauveInk text-white shadow-glass"
                  : "glass-panel text-mauveInk hover:-translate-y-0.5 hover:text-roseGold",
              ].join(" ")}
            >
              {category.label}
              <span className="ml-2 rounded-full bg-white/70 px-2 py-1 text-xs text-roseGold">
                {category.total}
              </span>
            </button>
          );
        })}
      </div>
    </section>
  );
}
