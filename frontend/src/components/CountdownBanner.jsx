import { Clock3, Sparkles } from "lucide-react";
import { useEffect, useState } from "react";

function nextDropDate() {
  const date = new Date();
  date.setHours(date.getHours() + 2);
  return date;
}

function formatCountdown(target) {
  const difference = Math.max(target.getTime() - Date.now(), 0);
  const totalSeconds = Math.floor(difference / 1000);
  const hours = String(Math.floor(totalSeconds / 3600)).padStart(2, "0");
  const minutes = String(Math.floor((totalSeconds % 3600) / 60)).padStart(2, "0");
  const seconds = String(totalSeconds % 60).padStart(2, "0");
  return `${hours}:${minutes}:${seconds}`;
}

export function CountdownBanner() {
  const [target, setTarget] = useState(nextDropDate);
  const [countdown, setCountdown] = useState(formatCountdown(target));

  useEffect(() => {
    const timer = window.setInterval(() => {
      const newCountdown = formatCountdown(target);
      setCountdown(newCountdown);
      if (newCountdown === "00:00:00") {
        setTarget(nextDropDate());
      }
    }, 1000);

    return () => window.clearInterval(timer);
  }, [target]);

  return (
    <section className="px-4 py-4 md:px-8">
      <div className="glass-panel mx-auto flex max-w-7xl flex-col gap-4 rounded-[32px] px-6 py-5 shadow-glass md:flex-row md:items-center md:justify-between">
        <div>
          <p className="inline-flex items-center gap-2 text-sm font-semibold uppercase tracking-[0.28em] text-roseGold">
            <Sparkles className="h-4 w-4" />
            Limited-time beauty drop
          </p>
          <p className="mt-2 text-lg font-semibold text-mauveInk">
            The next curated affiliate post goes live soon. Fresh picks keep the feed moving all day.
          </p>
        </div>
        <div className="soft-card rounded-[26px] bg-white/80 px-6 py-4 text-center shadow-float">
          <p className="inline-flex items-center gap-2 text-xs uppercase tracking-[0.28em] text-roseGold">
            <Clock3 className="h-4 w-4" />
            Next drop in
          </p>
          <p className="mt-2 font-display text-4xl font-semibold text-mauveInk">{countdown}</p>
        </div>
      </div>
    </section>
  );
}
