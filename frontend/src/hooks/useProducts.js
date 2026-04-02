import { useEffect, useState } from "react";

import { BRAND_NAME, BRAND_TAGLINE } from "../lib/brand";

const API_BASE = import.meta.env.VITE_API_URL || "http://localhost:8000";

export function useProducts(category = "all") {
  const [data, setData] = useState({
    brand: { name: BRAND_NAME, tagline: BRAND_TAGLINE },
    categories: [],
    featured: [],
    products: [],
    stats: { total_products: 0, budget_finds: 0, last_updated_at: "" },
  });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    const controller = new AbortController();

    async function loadProducts() {
      try {
        setLoading(true);
        setError("");
        const query = new URLSearchParams({
          limit: "24",
          ...(category && category !== "all" ? { category } : {}),
        });

        const response = await fetch(`${API_BASE}/products?${query}`, {
          signal: controller.signal,
        });
        if (!response.ok) {
          throw new Error(`Request failed with ${response.status}`);
        }
        const payload = await response.json();
        setData(payload);
      } catch (loadError) {
        if (loadError.name !== "AbortError") {
          setError("Glow deals are taking a moment to load. Please retry.");
        }
      } finally {
        setLoading(false);
      }
    }

    loadProducts();
    return () => controller.abort();
  }, [category]);

  return { data, loading, error };
}
