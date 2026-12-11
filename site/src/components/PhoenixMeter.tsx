import { useEffect, useState } from "react";
import { useStore } from "../state/store";

/** Emma's weekly goal, shown as the phoenix filling with colour from the tail up. */
export default function PhoenixMeter() {
  const { state } = useStore();
  const pct = Math.min(100, Math.round((state.weekXp / state.weekGoal) * 100));
  // Start empty, then fill once: the single orchestrated motion on the page.
  const [shown, setShown] = useState(0);
  useEffect(() => {
    const id = requestAnimationFrame(() => setShown(pct));
    return () => cancelAnimationFrame(id);
  }, [pct]);

  const left = Math.max(0, state.weekGoal - state.weekXp);

  return (
    <section className="meter" aria-labelledby="meter-title">
      <div className="meter-bird" role="img" aria-label={`Weekly goal ${pct}% complete`}>
        <span className="meter-empty" />
        <span className="meter-fill" style={{ ["--fill" as string]: `${shown}%` }} />
      </div>
      <div>
        <h2 id="meter-title">{pct >= 100 ? "Weekly goal reached" : `${left} XP to your weekly goal`}</h2>
        <p>
          {pct >= 100
            ? "Your phoenix is fully lit. Anything more this week counts towards your streak."
            : "Your phoenix fills up as you practise. Short sessions count, so even one question a day helps."}
        </p>
        <div className="meter-stats">
          <div className="meter-stat">
            <span className="num">{state.weekXp}</span>
            <span>of {state.weekGoal} XP this week</span>
          </div>
          <div className="meter-stat">
            <span className="num">{state.streak}</span>
            <span>day streak</span>
          </div>
          <div className="meter-stat">
            <span className="num">{state.xp.toLocaleString("en")}</span>
            <span>XP in total</span>
          </div>
        </div>
      </div>
    </section>
  );
}
