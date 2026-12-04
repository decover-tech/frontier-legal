# Frontier Legal model comparison — 2026-12-04

3 litigation skill tasks × 3 runs × 6 models on the Cascade Timber matter. Deterministic verifier rewards, as percentages. Budget cap $200; recorded key spend $115.40.

| Model | Episodes / scored | Strict composite | 95% CI | Composite | Mean task SD (pp) | Worst–best episode | Task wins | Full passes | Schema-invalid submissions | Cost (USD) | $/episode |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Astra | 9 / 9 | **46.02%** | 21.8–83.4 | 46.02% | 2.28 | 20.95%–85.88% | 1 | 0 | 0 | $14.53 | $1.61 |
| Claude Opus 5.5 | 9 / 9 | **45.68%** | 12.2–85.5 | 45.68% | 7.66 | 0.00%–87.31% | 1 | 0 | 2 | $46.05 | $5.12 |
| GPT-6.2 Sol | 9 / 9 | **43.51%** | 14.8–86.2 | 43.51% | 5.49 | 9.40%–86.95% | 0 | 0 | 0 | $4.42 | $0.49 |
| Gemini 4 Neon | 9 / 9 | **29.07%** | 0.0–87.1 | 29.07% | 0.45 | 0.00%–88.74% | 1 | 0 | 0 | $17.18 | $1.91 |
| Grok 4.7 | 9 / 9 | **17.36%** | 0.0–53.5 | 17.36% | 15.19 | 0.00%–84.53% | 0 | 0 | 2 | $22.34 | $2.48 |
| Gemini 4 Carbon | 9 / 7 | **0.00%** | 0.0–0.0 | 0.00% | 0.00 | 0.00%–0.00% | 0 | 0 | 0 | $6.85 | $0.76 |

## Pairwise gaps (strict composite)

| Comparison | Gap (pp) | 95% CI | Bootstrap P(gap > 0) |
|---|---:|---:|---:|
| GPT-6.2 Astra − Claude Opus 5.5 | +0.3 | -9.6 to +12.9 | 0.489 |
| GPT-6.2 Astra − GPT-6.2 Sol | +2.5 | -3.4 to +8.7 | 0.777 |
| GPT-6.2 Astra − Gemini 4 Neon | +17.0 | -3.4 to +32.1 | 0.960 |
| GPT-6.2 Astra − Grok 4.7 | +28.7 | +15.0 to +46.7 | 1.000 |
| GPT-6.2 Astra − Gemini 4 Carbon | +46.0 | +21.8 to +83.4 | 1.000 |
| Claude Opus 5.5 − GPT-6.2 Sol | +2.2 | -7.9 to +13.0 | 0.636 |
| Claude Opus 5.5 − Gemini 4 Neon | +16.6 | -1.6 to +41.8 | 0.917 |
| Claude Opus 5.5 − Grok 4.7 | +28.3 | +6.1 to +49.7 | 0.999 |
| Claude Opus 5.5 − Gemini 4 Carbon | +45.7 | +12.2 to +85.5 | 0.999 |
| GPT-6.2 Sol − Gemini 4 Neon | +14.5 | -0.8 to +29.5 | 0.960 |
| GPT-6.2 Sol − Grok 4.7 | +26.2 | +11.7 to +46.0 | 1.000 |
| GPT-6.2 Sol − Gemini 4 Carbon | +43.5 | +14.8 to +86.2 | 1.000 |
| Gemini 4 Neon − Grok 4.7 | +11.7 | +0.0 to +40.8 | 0.702 |
| Gemini 4 Neon − Gemini 4 Carbon | +29.1 | +0.0 to +87.1 | 0.702 |
| Grok 4.7 − Gemini 4 Carbon | +17.4 | +0.0 to +53.5 | 0.686 |

## Per-task means

| Task | Skill | GPT-6.2 Astra | Claude Opus 5.5 | GPT-6.2 Sol | Gemini 4 Neon | Grok 4.7 | Gemini 4 Carbon |
|---|---|---:|---:|---:|---:|---:|---:|
| CTH-LIT-10 | `chronology` | 83.59% | 85.63% | 86.30% | 87.22% | 52.08% | 0.00% |
| CTH-LIT-13 | `privilege-log-review` | 21.72% | 9.12% | 14.12% | 0.00% | 0.00% | 0.00% (2/3) |
| CTH-LIT-16 | `matter-briefing` | 32.73% | 42.29% | 30.11% | 0.00% | 0.00% | 0.00% (2/3) |

## Method

- Settings: reasoning effort `high`, 32,768 output tokens per request, 131,072 per episode, provider fallbacks disabled, fresh context per episode, all via OpenRouter.
- **Strict composite** equally weights the 3 task means and counts unscored episodes (provider errors, output-token exhaustion, aborts) as 0. **Composite** follows the October convention: unscored episodes are excluded, and it is N/A unless every task has a scored run.
- The 95% CI is a two-level bootstrap (resample the 3 tasks, then runs within each task; 10,000 draws, seed 7). It reflects task and run sampling within this one matter only.
- Step limits are the committed per-task limits (120 actions; 80 for CTH-LIT-09 preservation). The October 2026 leaderboard allowed 300 actions on a different 10-task set, so scores are not directly comparable with it.
- Mean task SD averages within-task sample standard deviations; with few runs per task it is a rough variability signal, not a confidence interval.
- A schema-invalid final submission (for example, a citation quote under the schema minimum of 20 characters) scores 0 for the whole episode, as the task contract states; these are counted separately.
- Task wins count tasks where the model has the highest mean (ties credit every tied model).
- One synthetic matter, development-grade tasks. CTH-LIT-09 (preservation) and CTH-LIT-10 (chronology) use the legacy pilot graders, which still need independent oracle review. Graders score evidence-backed structured findings, not prose quality. Equal requested reasoning effort does not mean equal compute across providers.

Native tools: gemini-4-neon ran with the episode actions declared as native tools (tools/model_compare/native_tools.py), because without them the model attempts function calls the API rejects. Environments and graders are unchanged.

Unscored episodes — Gemini 4 Carbon: 2 provider error.
