// Hero leaderboard card for frontierlegal.ai, styled to match the hero's case-file card.
// Drop-in: put it inside the hero's right column, in place of <article className="ds-casefile">
// (keep the surrounding <div className="ds-file-scene"> for the stacked-paper effect).
// Numbers come from README.md "December 2026 preview" (composite, high reasoning effort).
import "./hero-leaderboard.css";

export const LEADERBOARD = {
  title: "Leaderboard",
  edition: "Preview / Dec 2026",
  caption: "Composite score",
  scope: "3 litigation tasks × 3 runs · high reasoning effort",
  href: "https://github.com/decover-tech/frontier-legal#december-2026-preview-newest-models-on-3-tasks",
  rows: [
    { model: "GPT-6.2 Astra", score: 46.0 },
    { model: "Claude Opus 5.5", score: 45.7 },
    { model: "GPT-6.2 Sol", score: 43.5 },
    { model: "Gemini 4 Neon", score: 29.1 },
    { model: "Grok 4.7", score: 17.4 },
    { model: "Gemini 4 Carbon", score: 0.0 },
  ],
  note: "Top three statistically tied",
};

export default function HeroLeaderboard({ data = LEADERBOARD }) {
  const max = Math.max(...data.rows.map((r) => r.score), 1);
  return (
    <article className="ds-casefile ds-lb" aria-label={`${data.title}: ${data.caption}`}>
      <div className="ds-casefile-top ds-mono">
        <span>Frontier Legal</span>
        <span>{data.edition}</span>
      </div>
      <div className="ds-lb-head">
        <p className="ds-mono">{data.title}</p>
        <h2 className="ds-serif">{data.caption}</h2>
      </div>
      <ol className="ds-lb-rows">
        {data.rows.map((row, i) => (
          <li key={row.model}>
            <span className="ds-lb-rank ds-mono">{String(i + 1).padStart(2, "0")}</span>
            <span className="ds-lb-model">{row.model}</span>
            <span className="ds-lb-bar" aria-hidden="true">
              <span style={{ width: `${(row.score / max) * 100}%` }} />
            </span>
            <span className="ds-lb-score">{row.score.toFixed(1)}%</span>
          </li>
        ))}
      </ol>
      <div className="ds-file-foot">
        <span className="ds-mono ds-lb-scope">{data.scope}</span>
        <a className="ds-mono ds-lb-link" href={data.href}>
          {data.note} →
        </a>
      </div>
    </article>
  );
}
