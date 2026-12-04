# Hero leaderboard for frontierlegal.ai

A leaderboard card for the frontierlegal.ai hero, styled like the hero's existing case-file card.
The site's source lives in its Replit workspace, so this folder carries the component for it.

1. Copy `HeroLeaderboard.jsx` and `hero-leaderboard.css` into the site's `src/` folder.
2. In the hero, keep `<div className="ds-file-scene">` and replace the
   `<article className="ds-casefile">` inside it with `<HeroLeaderboard />`.
3. Redeploy from Replit.

The card reuses the site's `.ds-casefile`, `.ds-casefile-top`, `.ds-file-foot`, `.ds-mono` and
`.ds-serif` classes. Its numbers are the composite scores, at high reasoning effort, in the
README's "December 2026 preview" table. Update `LEADERBOARD` in `HeroLeaderboard.jsx` whenever
that table changes.
