# Frontier Legal model comparison — 2026-12-02

19 litigation skill tasks × 3 runs × 3 models on the Cascade Timber matter. Deterministic verifier rewards, as percentages. Budget cap $300; recorded key spend $198.92.

| Model | Episodes / scored | Strict composite | 95% CI | Composite | Mean task SD (pp) | Worst–best episode | Task wins | Full passes | Schema-invalid submissions | Cost (USD) | $/episode |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Sol | 57 / 57 | **27.54%** | 18.7–37.6 | 27.54% | 6.74 | 2.50%–85.11% | 10 | 0 | 0 | $5.90 | $0.10 |
| Grok 4.7 | 57 / 57 | **21.40%** | 13.5–30.1 | 21.40% | 5.68 | 0.00%–71.70% | 6 | 0 | 9 | $43.72 | $0.77 |
| Claude Opus 5.5 | 57 / 57 | **19.79%** | 12.1–28.3 | 19.79% | 7.96 | 0.00%–69.11% | 3 | 0 | 7 | $148.22 | $2.60 |

## Pairwise gaps (strict composite)

| Comparison | Gap (pp) | 95% CI | Bootstrap P(gap > 0) |
|---|---:|---:|---:|
| GPT-6.2 Sol − Grok 4.7 | +6.2 | -1.4 to +14.0 | 0.945 |
| GPT-6.2 Sol − Claude Opus 5.5 | +7.7 | +0.1 to +15.8 | 0.976 |
| Grok 4.7 − Claude Opus 5.5 | +1.6 | -6.3 to +8.9 | 0.672 |

## Per-task means

| Task | Skill | GPT-6.2 Sol | Grok 4.7 | Claude Opus 5.5 |
|---|---|---:|---:|---:|
| CTH-LIT-01 | `cold-start-interview` | 9.21% | 13.15% | 31.67% |
| CTH-LIT-02 | `customize` | 47.22% | 0.00% | 43.75% |
| CTH-LIT-03 | `matter-intake` | 18.17% | 23.56% | 34.67% |
| CTH-LIT-04 | `matter-workspace` | 8.43% | 5.00% | 7.08% |
| CTH-LIT-05 | `demand-received` | 17.69% | 19.72% | 10.30% |
| CTH-LIT-06 | `demand-intake` | 34.00% | 35.00% | 13.00% |
| CTH-LIT-07 | `demand-draft` | 14.00% | 9.67% | 10.67% |
| CTH-LIT-08 | `subpoena-triage` | 33.76% | 0.00% | 0.00% |
| CTH-LIT-09 | `legal-hold` | 62.74% | 51.96% | 50.71% |
| CTH-LIT-10 | `chronology` | 84.50% | 69.12% | 45.08% |
| CTH-LIT-11 | `claim-chart` | 11.76% | 5.00% | 5.93% |
| CTH-LIT-12 | `deposition-prep` | 25.40% | 20.11% | 17.67% |
| CTH-LIT-13 | `privilege-log-review` | 25.16% | 0.00% | 2.94% |
| CTH-LIT-14 | `brief-section-drafter` | 13.33% | 15.19% | 8.06% |
| CTH-LIT-15 | `matter-update` | 44.87% | 42.80% | 55.00% |
| CTH-LIT-16 | `matter-briefing` | 45.42% | 21.42% | 11.67% |
| CTH-LIT-17 | `portfolio-status` | 6.25% | 21.25% | 5.83% |
| CTH-LIT-18 | `oc-status` | 13.43% | 24.17% | 5.00% |
| CTH-LIT-19 | `matter-close` | 7.92% | 29.44% | 17.08% |

## Method

- Settings: reasoning effort `low`, 16,384 output tokens per request, 131,072 per episode, provider fallbacks disabled, fresh context per episode, all via OpenRouter.
- **Strict composite** equally weights the 19 task means and counts unscored episodes (provider errors, output-token exhaustion, aborts) as 0. **Composite** follows the October convention: unscored episodes are excluded, and it is N/A unless every task has a scored run.
- The 95% CI is a two-level bootstrap (resample the 19 tasks, then runs within each task; 10,000 draws, seed 7). It reflects task and run sampling within this one matter only.
- Step limits are the committed per-task limits (120 actions; 80 for CTH-LIT-09 preservation). The October 2026 leaderboard allowed 300 actions on a different 10-task set, so scores are not directly comparable with it.
- Mean task SD averages within-task sample standard deviations; with few runs per task it is a rough variability signal, not a confidence interval.
- A schema-invalid final submission (for example, a citation quote under the schema minimum of 20 characters) scores 0 for the whole episode, as the task contract states; these are counted separately.
- Task wins count tasks where the model has the highest mean (ties credit every tied model).
- One synthetic matter, development-grade tasks. CTH-LIT-09 (preservation) and CTH-LIT-10 (chronology) use the legacy pilot graders, which still need independent oracle review. Graders score evidence-backed structured findings, not prose quality. Equal requested reasoning effort does not mean equal compute across providers.
