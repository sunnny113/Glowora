import { useEffect, useState } from "react";

const fallbackImages = [
  "https://images.unsplash.com/photo-1524504388940-b1c1722653e1?auto=format&fit=crop&w=1200&q=80",
  "https://images.unsplash.com/photo-1526045612212-70caf35c14df?auto=format&fit=crop&w=1200&q=80",
  "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?auto=format&fit=crop&w=1200&q=80",
];

export function useHeroImage() {
  const [image, setImage] = useState(fallbackImages[0]);

  useEffect(() => {
    const accessKey = import.meta.env.VITE_UNSPLASH_ACCESS_KEY;
    if (!accessKey) {
      setImage(fallbackImages[Math.floor(Math.random() * fallbackImages.length)]);
      return undefined;
    }

    const controller = new AbortController();

    async function loadHero() {
      try {
        const query = new URLSearchParams({
          query: "Indian beauty skincare portrait soft pink editorial",
          orientation: "landscape",
          per_page: "8",
          client_id: accessKey,
        });
        const response = await fetch(`https://api.unsplash.com/search/photos?${query}`, {
          signal: controller.signal,
        });
        if (!response.ok) {
          throw new Error("Unsplash request failed");
        }
        const payload = await response.json();
        if (payload.results?.length) {
          const choice = payload.results[Math.floor(Math.random() * payload.results.length)];
          setImage(choice.urls.regular);
        }
      } catch (error) {
        if (error.name !== "AbortError") {
          setImage(fallbackImages[Math.floor(Math.random() * fallbackImages.length)]);
        }
      }
    }

    loadHero();
    return () => controller.abort();
  }, []);

  return image;
}
