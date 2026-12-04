# Frontier Legal model comparison — 2026-12-04

3 litigation skill tasks × 3 runs × 5 models on the Cascade Timber matter. Deterministic verifier rewards, as percentages. Budget cap $185; recorded key spend $21.75.

| Model | Episodes / scored | Strict composite | 95% CI | Composite | Mean task SD (pp) | Worst–best episode | Task wins | Full passes | Schema-invalid submissions | Cost (USD) | $/episode |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Astra | 9 / 9 | **41.51%** | 25.9–64.5 | 41.51% | 16.23 | 8.02%–82.82% | 2 | 0 | 0 | $5.51 | $0.61 |
| Grok 4.7 | 9 / 9 | **26.54%** | 0.0–59.7 | 26.54% | 3.94 | 0.00%–70.04% | 1 | 0 | 3 | $6.83 | $0.76 |
| Gemini 4 Carbon | 9 / 6 | **14.56%** | 0.0–35.4 | N/A | 30.49 | 0.00%–79.65% | 0 | 0 | 0 | $8.97 | $1.00 |
| Gemini 4 Neon | 9 / 0 | **0.00%** | 0.0–0.0 | N/A | N/A | N/A–N/A | 0 | 0 | 0 | $0.30 | $0.03 |
| Gemini 4 Hydrogen | 9 / 0 | **0.00%** | 0.0–0.0 | N/A | N/A | N/A–N/A | 0 | 0 | 0 | $0.01 | $0.00 |

## Pairwise gaps (strict composite)

| Comparison | Gap (pp) | 95% CI | Bootstrap P(gap > 0) |
|---|---:|---:|---:|
| GPT-6.2 Astra − Grok 4.7 | +14.9 | -10.9 to +26.4 | 0.898 |
| GPT-6.2 Astra − Gemini 4 Carbon | +27.1 | +2.0 to +51.5 | 0.982 |
| GPT-6.2 Astra − Gemini 4 Neon | +41.7 | +25.9 to +64.5 | 1.000 |
| GPT-6.2 Astra − Gemini 4 Hydrogen | +41.7 | +25.9 to +64.5 | 1.000 |
| Grok 4.7 − Gemini 4 Carbon | +12.2 | -16.2 to +40.7 | 0.787 |
| Grok 4.7 − Gemini 4 Neon | +26.8 | +0.0 to +59.7 | 0.964 |
| Grok 4.7 − Gemini 4 Hydrogen | +26.8 | +0.0 to +59.7 | 0.964 |
| Gemini 4 Carbon − Gemini 4 Neon | +14.6 | +0.0 to +35.4 | 0.913 |
| Gemini 4 Carbon − Gemini 4 Hydrogen | +14.6 | +0.0 to +35.4 | 0.913 |
| Gemini 4 Neon − Gemini 4 Hydrogen | +0.0 | +0.0 to +0.0 | 0.000 |

## Per-task means

| Task | Skill | GPT-6.2 Astra | Grok 4.7 | Gemini 4 Carbon | Gemini 4 Neon | Gemini 4 Hydrogen |
|---|---|---:|---:|---:|---:|---:|
| CTH-LIT-10 | `chronology` | 56.88% | 60.44% | 26.55% | N/A (0/3) | N/A (0/3) |
| CTH-LIT-13 | `privilege-log-review` | 26.39% | 0.00% | 17.13% | N/A (0/3) | N/A (0/3) |
| CTH-LIT-16 | `matter-briefing` | 41.25% | 19.19% | N/A (0/3) | N/A (0/3) | N/A (0/3) |

## Method

- Settings: reasoning effort `low`, 16,384 output tokens per request, 131,072 per episode, provider fallbacks disabled, fresh context per episode, all via OpenRouter.
- **Strict composite** equally weights the 3 task means and counts unscored episodes (provider errors, output-token exhaustion, aborts) as 0. **Composite** follows the October convention: unscored episodes are excluded, and it is N/A unless every task has a scored run.
- The 95% CI is a two-level bootstrap (resample the 3 tasks, then runs within each task; 10,000 draws, seed 7). It reflects task and run sampling within this one matter only.
- Step limits are the committed per-task limits (120 actions; 80 for CTH-LIT-09 preservation). The October 2026 leaderboard allowed 300 actions on a different 10-task set, so scores are not directly comparable with it.
- Mean task SD averages within-task sample standard deviations; with few runs per task it is a rough variability signal, not a confidence interval.
- A schema-invalid final submission (for example, a citation quote under the schema minimum of 20 characters) scores 0 for the whole episode, as the task contract states; these are counted separately.
- Task wins count tasks where the model has the highest mean (ties credit every tied model).
- One synthetic matter, development-grade tasks. CTH-LIT-09 (preservation) and CTH-LIT-10 (chronology) use the legacy pilot graders, which still need independent oracle review. Graders score evidence-backed structured findings, not prose quality. Equal requested reasoning effort does not mean equal compute across providers.

Unscored episodes — Gemini 4 Carbon: 3 provider error; Gemini 4 Neon: 9 provider error; Gemini 4 Hydrogen: 9 provider error.
