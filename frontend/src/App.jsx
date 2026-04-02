import { useState } from "react";

import { CategoryPills } from "./components/CategoryPills";
import { CommunityProof } from "./components/CommunityProof";
import { CountdownBanner } from "./components/CountdownBanner";
import { Footer } from "./components/Footer";
import { Hero } from "./components/Hero";
import { Navbar } from "./components/Navbar";
import { ProductGrid } from "./components/ProductGrid";
import { StickyCTA } from "./components/StickyCTA";
import { TrendingStrip } from "./components/TrendingStrip";
import { ViralTicker } from "./components/ViralTicker";
import { useHeroImage } from "./hooks/useHeroImage";
import { useProducts } from "./hooks/useProducts";

export default function App() {
  const [activeCategory, setActiveCategory] = useState("all");
  const heroImage = useHeroImage();
  const { data, loading, error } = useProducts(activeCategory);

  return (
    <div className="min-h-screen bg-halo text-mauveInk">
      <div className="pointer-events-none fixed inset-0 overflow-hidden">
        <div className="absolute left-[7%] top-24 h-40 w-40 rounded-full bg-blush/30 blur-3xl" />
        <div className="absolute right-[10%] top-[30%] h-56 w-56 rounded-full bg-lavenderMist blur-3xl" />
        <div className="absolute bottom-16 left-[25%] h-44 w-44 rounded-full bg-petal/20 blur-3xl" />
      </div>

      <div className="relative">
        <Navbar />
        <ViralTicker />
        <Hero heroImage={heroImage} stats={data.stats} />
        <CountdownBanner />
        <CommunityProof />
        <CategoryPills
          categories={data.categories}
          activeCategory={activeCategory}
          onSelect={setActiveCategory}
        />
        <TrendingStrip products={data.featured} />
        <ProductGrid loading={loading} error={error} products={data.products} />
        <Footer />
        <StickyCTA />
      </div>
    </div>
  );
}
