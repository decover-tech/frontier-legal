<div align="center">

# ⚖️ Frontier Legal

**Can language-model agents do real litigation work?**

A benchmark of agentic legal tasks, graded deterministically against planted evidence, on one
fully synthetic matter: *USA v. Cascade Timber Holdings, Inc.*

[**Leaderboard**](#leaderboard) ·
[**Tasks**](#tasks) ·
[**Quickstart**](#quickstart) ·
[**Corpus**](#corpus) ·
[**Known issues**](#known-issues) ·
[**Citation**](#citation)

![Tasks](https://img.shields.io/badge/tasks-51-1f6feb)
![Documents](https://img.shields.io/badge/documents-1%2C486_.eml-1f6feb)
![Matters](https://img.shields.io/badge/matters-1_(synthetic)-6e7781)
![Python](https://img.shields.io/badge/python-3.10%2B-3776ab)
![Status](https://img.shields.io/badge/status-evaluation_only-d29922)

Built by [DecoverAI](https://github.com/decover-tech).

</div>

<p align="center">
  <img src="benchmark/model_compare/2026-12/leaderboard_social.png" alt="December 2026 leaderboard: GPT-6.2 Sol 27.5%, Grok 4.7 21.4%, Claude Opus 5.5 19.8% composite on 19 litigation tasks" width="820">
</p>

---

<a id="news"></a>

## 📰 News

- **[Dec 3, 2026]** 👀 **Sneak preview**: the newest models on 3 of the 19 litigation tasks.
  GPT-6.2 Astra leads the new entrants at **41.5%**; Gemini 4 Neon and Hydrogen couldn't
  finish an episode in this harness, and Claude Fable 5.2 wasn't run. At high reasoning effort,
  Astra, Claude Opus 5.5 and GPT-6.2 Sol tie at about **45%**; Opus gains 26 points.
  [Preview →](#december-2026-preview-newest-models-on-3-tasks)
- **[Dec 2, 2026]** 🏆 **New leaderboard**: GPT-6.2 Sol, Grok 4.7 and Claude Opus 5.5 on all
  19 litigation skill families × 3 runs, 171 episodes, all replay-verified. GPT-6.2 Sol leads at
  **27.5%** for $0.10 a run. [Results →](#december-2026-19-litigation-skill-tasks)
- **[Oct 9, 2026]** Five models, ten tasks, 500 episodes, all replay-verified. GPT-6 Astra leads at
  **44.0%**. [Results →](#october-2026-ten-tasks-five-models)
- **[Sep 29, 2026]** The standalone exhibits now agree with the executed contracts and seed emails.
- **[Sep 28, 2026]** The four known corpus contradictions are resolved, including the § 7602
  summons/subpoena framing. [Details →](documentation/CONTRADICTIONS_RESOLVED.md)

<a id="overview"></a>

## 👋 Overview

Frontier Legal tests whether a model can do the evidence work behind litigation:
responsiveness and privilege review, chronology, knowledge analysis, preservation, subpoena
triage and drafting, with every claim supported by documents. The agent gets a matter, a
search/read/submit tool interface and a task. A deterministic verifier then scores the
evidence it cites and the structured findings it submits.

The matter is an email corpus of **1,486 RFC 5322 `.eml` files** across **26 custodians**
(Nov 2021 – Dec 2023), with versioned contracts, standalone exhibits and planted evidence
chains. All companies, people and events are fictional.

- **No single document settles an issue.** Answers need joins across option dates, filings,
  ledgers and people's roles.
- **No hindsight leakage.** Every batch is checked for terms its authors couldn't yet have known.
- **Ambiguity on purpose.** Some issues are `[DISPUTED]` by design; the right answer is to say
  so, not to force a label.
- **Deterministic and replayable.** Every scored episode can be replayed from saved
  transitions, with no API calls.

> [!WARNING]
> **For evaluation, not training.** The internal assessment
> ([`documentation/suggestions.md`](documentation/suggestions.md)) scored the corpus
> Q ≈ 49/100, in the band marked "blocked for training". Header label leakage and the four
> known contradictions have since been fixed, but supervised targets are few and there is only
> one matter. Read [Known issues](#known-issues) before you use it.

<a id="leaderboard"></a>

## 🏆 Leaderboard

Scores are deterministic verifier rewards, expressed as percentages. No run on any
leaderboard has passed every check. The October and December leaderboards use different task
sets and step limits, so **their scores are not comparable with each other**.

### December 2026 preview: newest models on 3 tasks

A sneak preview, run December 3, 2026, with the same settings as the December 2 leaderboard
below, on three of its tasks: **CTH-LIT-10 chronology, CTH-LIT-13 privilege-log review and
CTH-LIT-16 matter briefing**, 3 runs each. The December 2 results on the same three tasks are
shown for reference. The score is the mean of the three task means; unscored episodes count as 0.

| Model | Score | Chronology | Privilege log | Matter briefing | Unscored episodes | Cost / run | Total cost |
|---|---:|---:|---:|---:|---:|---:|---:|
| **GPT-6.2 Astra** | **41.5%** | 56.9% | 26.4% | 41.2% | 0 / 9 | $0.61 | $5.51 |
| **Grok 4.7** | **26.5%** | 60.4% | 0.0% | 19.2% | 0 / 9 | $0.76 | $6.83 |
| **Gemini 4 Carbon** | **14.6%** | 26.5% | 17.1% | — | 3 / 9 | $1.00 | $8.97 |
| Gemini 4 Neon | couldn't run | — | — | — | 9 / 9 | $0.03 | $0.30 |
| Gemini 4 Hydrogen | couldn't run | — | — | — | 9 / 9 | <$0.01 | $0.01 |
| Claude Fable 5.2 | not run | | | | | | |
| *GPT-6.2 Sol (Dec 2)* | *51.7%* | *84.5%* | *25.2%* | *45.4%* | *0 / 9* | *$0.13* | *$1.16* |
| *Grok 4.7 (Dec 2)* | *30.2%* | *69.1%* | *0.0%* | *21.4%* | *0 / 9* | *$0.87* | *$7.82* |
| *Claude Opus 5.5 (Dec 2)* | *19.9%* | *45.1%* | *2.9%* | *11.7%* | *0 / 9* | *$3.22* | *$28.95* |

Treat this as a preview, not a ranking. With three tasks the 95% intervals are wide (Astra
25.9–64.5, Grok 0.0–59.7, Carbon 0.0–35.4), and of the new entrants only Astra's lead over
Carbon (+27.1 pp, +2.0 to +51.5) clears zero. Grok 4.7's rerun (26.5%) is close to its
December 2 result on the same tasks (30.2%). Astra, at four times Sol's token price, did not
beat Sol on these tasks.

<details>
<summary><b>Models that didn't run cleanly, spend and reproduction</b></summary>

<br>

- **Gemini 4 Neon and Hydrogen:** every episode ended within a turn or two with Google's
  finish reason `MALFORMED_FUNCTION_CALL`: asked for JSON tool actions with no tools declared,
  the models attempt a native function call. JSON response mode plus one retry was tried for
  these two models and didn't help, so it was removed. They need a native tool-calling harness
  before they can be scored.
- **Gemini 4 Carbon:** all three matter-briefing episodes hit the 300-second per-request
  timeout and are unscored. Many Carbon calls reported 0 tokens, so the per-episode output-token
  cap couldn't be enforced for them; key spend still matches the attributed cost.
- **Claude Fable 5.2:** not run. All four of its OpenRouter endpoints are excluded under this
  account's zero-data-retention setting.
- **Grok 4.7:** all three privilege-log submissions failed the output schema and scored 0
  (on December 2, two of three did; the third ran out of steps).
- **Spend:** capped at $185, estimated at about $92 beforehand (most of it Fable). OpenRouter
  key spend was **$21.75**, plus $1.34 for an aborted first attempt and endpoint diagnostics.
- **Verification:** all 24 scored episodes replay exactly (1,203 transitions, no API calls).
  The 21 provider-error episodes have no reward to check.
- **Artifacts:** [`LEADERBOARD.md`](benchmark/model_compare/2026-12-preview/LEADERBOARD.md),
  [`episodes.csv`](benchmark/model_compare/2026-12-preview/episodes.csv) and
  [`replay_verification.json`](benchmark/model_compare/2026-12-preview/replay_verification.json).
- **Reproduce:**

  ```sh
  OPENROUTER_API_KEY=... python3 -m tools.model_compare.run \
    --models grok-4.7 gpt-6.2-astra gemini-4-carbon gemini-4-neon gemini-4-hydrogen \
    --tasks CTH-LIT-10 CTH-LIT-13 CTH-LIT-16 --budget-usd 185 --max-rounds 3 \
    --output output/model_compare/2026-12-preview
  python3 -m tools.model_compare.summarize --output output/model_compare/2026-12-preview --publish benchmark/model_compare/2026-12-preview
  python3 -m tools.model_compare.verify --output output/model_compare/2026-12-preview --publish benchmark/model_compare/2026-12-preview
  ```

</details>

#### Low vs high reasoning effort

The same three tasks and 3 runs per task, rerun on December 4, 2026 at **high** reasoning
effort. The low-effort column is the preview above for Astra, Grok and Carbon, and the
December 2 leaderboard for Sol and Opus.

| Model | Low effort | High effort | Change | Chronology | Privilege log | Matter briefing | Cost / run (low → high) | Total cost (high) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Astra | 41.5% | **46.0%** | +4.5 | 83.6% | 21.7% | 32.7% | $0.61 → $1.61 | $14.53 |
| Claude Opus 5.5 | 19.9% | **45.7%** | +25.8 | 85.6% | 9.1% | 42.3% | $3.22 → $5.12 | $46.05 |
| GPT-6.2 Sol | 51.7% | **43.5%** | −8.2 | 86.3% | 14.1% | 30.1% | $0.13 → $0.49 | $4.42 |
| Grok 4.7 | 26.5% | **17.4%** | −9.1 | 52.1% | 0.0% | 0.0% | $0.76 → $2.48 | $22.34 |
| Gemini 4 Carbon | 14.6% | **0.0%** | −14.6 | 0.0% | 0.0% | 0.0% | $1.00 → $0.76 | $6.85 |

The task columns are high-effort results.

- **Astra, Opus and Sol tie at high effort.** Their pairwise gaps are within ±2.5 points and
  every 95% interval spans zero. All three clearly beat Grok and Carbon.
- **Opus gains the most.** Chronology rises from 45% to 86% and matter briefing from 12% to 42%,
  for about 1.6× the cost per run.
- **More effort isn't always better.** Sol scores lower at high effort, at 3.8× the cost.
  Grok and Carbon read more documents, then run into each task's committed step or observation
  limits and score 0. Carbon hit an observation limit in all 7 of its scored episodes, and Grok
  hit a step or observation limit in 5 of 9.
- **Privilege-log review stays hard** for every model: 22% at best. Grok and Opus each failed
  its answer schema in 2 of 3 runs, which scores 0.
- With 3 runs on 3 tasks, single runs swing by 30+ points, and the low-to-high change for each
  model has not been tested for significance.

<details>
<summary><b>Settings, spend and reproduction (high effort)</b></summary>

<br>

- **Settings:** reasoning effort `high`. Two limits were raised so that longer reasoning isn't
  cut off: per-request output tokens from 16,384 to 32,768, and the per-request timeout from
  300 s to 900 s. The episode token budget (131,072) and each task's step and observation
  limits are unchanged.
- **Spend:** capped at $200, estimated at about $100 beforehand. OpenRouter key spend was
  **$94.19**, all attributed to episodes.
- **Unscored:** two Gemini 4 Carbon episodes ended when OpenRouter returned an invalid
  response; they count as 0.
- **Verification:** all 43 scored episodes replay exactly (3,235 transitions, no API calls).
- **Artifacts:** [`LEADERBOARD.md`](benchmark/model_compare/2026-12-preview-high/LEADERBOARD.md),
  [`episodes.csv`](benchmark/model_compare/2026-12-preview-high/episodes.csv) and
  [`replay_verification.json`](benchmark/model_compare/2026-12-preview-high/replay_verification.json).
- **Reproduce:**

  ```sh
  OPENROUTER_API_KEY=... python3 -m tools.model_compare.run \
    --models gpt-6.2-astra grok-4.7 gemini-4-carbon gpt-6.2-sol claude-opus-5.5 \
    --tasks CTH-LIT-10 CTH-LIT-13 CTH-LIT-16 --reasoning-effort high --max-output-tokens 32768 \
    --request-timeout 900 --budget-usd 200 --max-rounds 3 --output output/model_compare/2026-12-preview-high
  python3 -m tools.model_compare.summarize --output output/model_compare/2026-12-preview-high --publish benchmark/model_compare/2026-12-preview-high
  python3 -m tools.model_compare.verify --output output/model_compare/2026-12-preview-high --publish benchmark/model_compare/2026-12-preview-high
  ```

</details>

### December 2026: 19 litigation skill tasks

**All 19 litigation skill families × 3 runs × 3 models: 171 episodes, all scored and all
replay-verified** (6,013 transitions). Completed December 2, 2026.

| Rank | Model | Composite | 95% CI | Tasks won | Invalid final answers | Cost / run | Total cost |
|:---:|---|---:|---:|---:|---:|---:|---:|
| 🥇 | GPT-6.2 Sol | **27.5%** | 18.7–37.6 | 10 | 0 | $0.10 | $5.90 |
| 🥈 | Grok 4.7 | **21.4%** | 13.5–30.1 | 6 | 9 | $0.77 | $43.72 |
| 🥉 | Claude Opus 5.5 | **19.8%** | 12.1–28.3 | 3 | 7 | $2.60 | $148.22 |

Sol's lead over Opus (+7.7 pp, 95% CI +0.1 to +15.8) clears zero. Its lead over Grok
(+6.2 pp, −1.4 to +14.0) does not, and Grok vs Opus is a statistical tie.

<details>
<summary><b>Method, spend and reproduction</b></summary>

<br>

- **Settings:** low reasoning effort, 16,384 output tokens per request and 131,072 per episode,
  provider fallbacks off, fresh context per episode, all through OpenRouter. Step limits are each
  task's committed limit: 120 actions, or 80 for preservation.
- **Spend:** capped at $300. OpenRouter key spend was **$198.92**, of which $197.84 is attributed
  to scored episodes. The rest covers availability pings and twelve round-2 episodes that were
  stopped and rerun.
- **Statistics:** the 95% CI is a two-level bootstrap over tasks and runs within this one matter.
- **Artifacts:** full tables, per-task means and the method are in
  [`LEADERBOARD.md`](benchmark/model_compare/2026-12/LEADERBOARD.md); episode rows are in
  [`episodes.csv`](benchmark/model_compare/2026-12/episodes.csv); per-task scores are in the
  [heatmap](benchmark/model_compare/2026-12/per_task_heatmap.png).
- **Reproduce:**

  ```sh
  OPENROUTER_API_KEY=... python3 -m tools.model_compare.run --budget-usd 300 --max-rounds 3
  python3 -m tools.model_compare.summarize
  python3 -m tools.model_compare.verify
  python3 -m tools.model_compare.charts
  ```

</details>

### October 2026: ten tasks, five models

**10 tasks × 10 runs × 5 models: 500 completed episodes**, all passing saved replay
verification (21,331 transitions). Completed October 9, 2026. The
[final ten-task dashboard](https://cascade-timber-final-benchmark.decoverhq-in-8411.chatgpt.site)
(private Sites access) has task-level means, scored counts, variability and CSV export.

| Rank | Model | Completed / scored | Final composite | Observed task mean | Mean task SD (pp) | Worst–best episode | Total cost |
|:---:|---|---:|---:|---:|---:|---:|---:|
| 🥇 | GPT-6 Astra | 100 / 100 | **44.01%** | 44.01% | 5.60 | 5.00–86.40% | $86.02 |
| — | Grok 4.7 | 100 / 99 | **N/A** | 26.76% | 8.49 | 0.00–82.55% | $137.25 |
| 🥈 | Claude Opus 5.5 | 100 / 100 | **24.40%** | 24.40% | 6.45 | 0.00–73.59% | $350.52 |
| — | GLM 5.3 Prime | 100 / 99 | **N/A** | 18.63% | 9.43 | 0.00–70.35% | $106.64 |
| 🥉 | Gemini 3.1 Pro Preview | 100 / 100 | **3.98%** | 3.98% | 5.52 | 0.00–40.79% | $45.85 |

Ranks cover models with a final composite. Grok and GLM each have one unscored episode, so
they have an observed task mean but no final composite.

<details>
<summary><b>Method, spend and caveats</b></summary>

<br>

- **Composites:** the final composite equally weights the ten task means, each over ten scored
  runs. The observed task mean uses available scored runs and equally weights tasks; it is
  **incomplete for Grok and GLM**, rather than a final composite. Grok chronology has 9/10
  scored runs after an invalid provider response; GLM triage has 9/10 after exhausting its
  episode output-token budget. These two episodes remain unscored; all scored zeros are
  retained.
- **Variability:** mean task SD averages the ten within-task sample standard deviations in
  percentage points; it is not a composite confidence interval. Worst–best ranges span scored
  episodes across all ten tasks.
- **Totals:** 498 scored episodes and 0 full passes. Total recorded provider cost was
  **$726.28**, including all recorded attempts, with no unknown-cost calls.
- **Settings:** each episode starts with fresh context and allows up to 300 actions. Requested
  reasoning effort is low, with 16,384 output tokens per request and 131,072 per episode. Every
  model received the same corrected, model-neutral search/read/submit instructions; provider
  fallbacks were disabled.
- **Caveats:** these development results cover ten tasks in one synthetic matter. Preservation
  and chronology still need independent equivalent-evidence oracle review. Strict artifact
  formatting and accepted-evidence matching affect scores; these graders do not measure
  free-form prose quality. Equal requested reasoning effort does not imply equal compute across
  providers.
- **Earlier pilot:** the 50-episode chronology pilot is separate from this leaderboard; its
  [result summary](benchmark/rlvr/chronology/results/chronology-10x5-2026-10-09.json) and
  [episode scores](benchmark/rlvr/chronology/results/chronology-10x5-2026-10-09-episodes.csv)
  remain available. Neither those pilot scores nor Gemini's separate single validation are
  included in the final ten-task results.

</details>

<a id="quickstart"></a>

## 🚀 Quickstart

Requires Python 3.10+. The verifiers and offline controls run locally with no API key.

```sh
git clone https://github.com/decover-tech/frontier-legal.git
cd frontier-legal
pip install jsonschema matplotlib   # jsonschema for litigation tasks; matplotlib for charts only

# Offline checks: verifier controls, no model calls
python3 -m tools.rlvr.run --self-test
python3 -m tools.litigation_tasks.run --task CTH-LIT-08 --control

# Unit tests
for suite in rlvr litigation_tasks preservation_rlvr chronology_rlvr; do
  python3 -m unittest discover -s tools/$suite/tests
done
```

### Evaluate a model

Each family of tasks has its own runner:

| Tasks | Runner | Docs |
|---|---|---|
| Litigation skill episodes (`CTH-LIT-*`) | `python3 -m tools.litigation_tasks.run --task CTH-LIT-08 --model PROVIDER/MODEL_SLUG` | [suite usage](benchmark/litigation_skills/README.md) |
| Single-turn RLVR (`CTH-DATE`, `CTH-AUDIT`, `CTH-INVENTORY`) | `python3 -m tools.rlvr.run --model openai:MODEL_ID --model anthropic:MODEL_ID` | [RLVR runner](benchmark/rlvr/README.md) |
| Multi-turn preservation and chronology pilots | `tools.preservation_rlvr`, `tools.chronology_rlvr` | [evidence-agent interface](benchmark/rlvr/AGENT_TASKS.md) |
| Full leaderboard run, with a budget cap | `python3 -m tools.model_compare.run --budget-usd 300` | [December leaderboard](benchmark/model_compare/2026-12/LEADERBOARD.md) |

The runners support OpenAI, Anthropic, Gemini and OpenRouter. Supply keys through the
environment (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, `OPENROUTER_API_KEY`).

### Use it as an RL environment

```python
from tools.litigation_tasks.run import TrainerEnvironment

env = TrainerEnvironment("CTH-LIT-08")
observation, info = env.reset(seed=0)
```

`--stdio` exposes the same environment as one JSON action per line. The environment is a
trusted evaluator interface, **not a sandbox**: never mount the repository, hidden gold or
controls into a learner container. Use
`python3 -m tools.litigation_tasks.export --task CTH-LIT-08 /new/public-directory` to export only
what the agent may see.

### Build your own evaluation from the corpus

1. Parse the `.eml` files with any MIME library. Use `DATESENT`, or the `Date:` header, for
   chronology. The DocID order follows collection order, not time.
2. Withhold the load file's `TAG`/`PRIVILEGED` columns and `benchmark/GOLD_LABELS.csv` from
   model inputs. The `.eml` files are already clean: there are no `X-Decover-*` headers.
3. Build examples by evidence package, not by document, and hold out whole packages.
4. For any label beyond the seed tags, generate targets from `CASE_BIBLE.md` and the
   benchmark gold, and have an expert review them. Treat `[PROPOSED]` facts as unknowns
   until the documents that support them exist.
5. Score with [`benchmark/eval/scoring_rubric.md`](benchmark/eval/scoring_rubric.md). It covers
   evidence recall, join correctness, counter-evidence, restraint on uncertain points, citation
   accuracy and stopping efficiency.

<a id="tasks"></a>

## 📋 Tasks

**51 distinct tasks** in four groups. The 19 litigation skill families include two aliases for
existing pilots: `CTH-LIT-09` is `CTH-PRESERVATION-001` and `CTH-LIT-10` is
`CTH-CHRONOLOGY-001`; those episodes are counted once. The catalog follows the linked
task-table format in [FrontierSWE v2](https://github.com/Proximal-Labs/frontier-swe-v2).

| Group | Tasks | Grading | Format |
|---|---:|---|---|
| [Flagship investigations](#flagship-investigations-10) | 10 | [Evidence-based rubric](benchmark/eval/scoring_rubric.md) | Open investigation |
| [Atomic, retrieval and join](#atomic-retrieval-and-join-tasks-18) | 18 | [Evidence-based rubric](benchmark/eval/scoring_rubric.md) | Focused question |
| [Executable RLVR pilots](#executable-rlvr-pilots-6) | 6 | Deterministic verifier | Single- and multi-turn |
| [Litigation skill episodes](#litigation-skill-episodes-17-new-19-families-with-pilot-aliases) | 17 + 2 aliases | Deterministic evidence and artifact checks | Multi-turn agent episode |

### Flagship investigations (10)

Agent-visible prompts are in [the flagship task pack](benchmark/tasks/flagship_prompts.jsonl).

<details>
<summary>Show all 10 flagship tasks</summary>

| Task ID | Task | Category | Split |
|---|---|---|---|
| CTH-AGENT-001 | [Acreage knowledge chain](benchmark/tasks/flagship_prompts.jsonl#L1) | knowledge chronology | `train` |
| CTH-AGENT-002 | [Northwest parcel reconstruction](benchmark/tasks/flagship_prompts.jsonl#L2) | transaction reconstruction | `train` |
| CTH-AGENT-003 | [Broker registration and authority](benchmark/tasks/flagship_prompts.jsonl#L3) | registration authority | `train` |
| CTH-AGENT-004 | [Post-warning program continuation](benchmark/tasks/flagship_prompts.jsonl#L4) | autonomous investigation | `test_ood` |
| CTH-AGENT-005 | [Clearwater transaction sequencing](benchmark/tasks/flagship_prompts.jsonl#L5) | temporal join | `test_ood` |
| CTH-AGENT-006 | [Privilege and work-product review](benchmark/tasks/flagship_prompts.jsonl#L6) | privilege review | `test_id` |
| CTH-AGENT-007 | [Whistleblower complaint and insider pool](benchmark/tasks/flagship_prompts.jsonl#L7) | whistleblower credibility | `test_ood` |
| CTH-AGENT-008 | [Examination and preservation timeline](benchmark/tasks/flagship_prompts.jsonl#L8) | preservation analysis | `test_id` |
| CTH-AGENT-009 | [Financial trail and exposure](benchmark/tasks/flagship_prompts.jsonl#L9) | financial reconstruction | `test_id` |
| CTH-AGENT-010 | [Matter theory memo](benchmark/tasks/flagship_prompts.jsonl#L10) | case theory memo | `test_ood` |

</details>

### Atomic, retrieval and join tasks (18)

Agent-visible prompts are in [the atomic task pack](benchmark/tasks/tier1_tier2_sample.jsonl).
Difficulty and split are recorded per prompt.

<details>
<summary>Show all 18 atomic, retrieval and join tasks</summary>

| Task ID | Task | Category | Split |
|---|---|---|---|
| CTH-T1-001 | [Responsiveness: transaction email](benchmark/tasks/tier1_tier2_sample.jsonl#L1) | responsiveness | `train` |
| CTH-T1-002 | [Responsiveness: disputed program scope](benchmark/tasks/tier1_tier2_sample.jsonl#L2) | responsiveness | `train` |
| CTH-T1-003 | [Privilege: counsel risk memo](benchmark/tasks/tier1_tier2_sample.jsonl#L3) | privilege single | `train` |
| CTH-T1-004 | [Privilege: bare forward](benchmark/tasks/tier1_tier2_sample.jsonl#L4) | privilege single | `train` |
| CTH-T1-005 | [Kovel retention contrast](benchmark/tasks/tier1_tier2_sample.jsonl#L5) | kovel contrast | `train` |
| CTH-T0-006 | [Entity and employer resolution](benchmark/tasks/tier1_tier2_sample.jsonl#L6) | entity resolution | `train` |
| CTH-T0-007 | [Event date versus document date](benchmark/tasks/tier1_tier2_sample.jsonl#L7) | date extraction | `train` |
| CTH-R-008 | [Acreage verification retrieval](benchmark/tasks/tier1_tier2_sample.jsonl#L8) | retrieval | `train` |
| CTH-R-009 | [Broker authority retrieval](benchmark/tasks/tier1_tier2_sample.jsonl#L9) | retrieval | `train` |
| CTH-T2-010 | [Registration-status contradiction](benchmark/tasks/tier1_tier2_sample.jsonl#L10) | contradiction | `train` |
| CTH-T2-011 | [Investor-description change](benchmark/tasks/tier1_tier2_sample.jsonl#L11) | contradiction | `validation` |
| CTH-T2-012 | [Parcel-scope competing explanations](benchmark/tasks/tier1_tier2_sample.jsonl#L12) | contradiction | `train` |
| CTH-T2-013 | [Broker-gap evidence join](benchmark/tasks/tier1_tier2_sample.jsonl#L13) | evidence join | `train` |
| CTH-T2-014 | [Acreage concern chronology](benchmark/tasks/tier1_tier2_sample.jsonl#L14) | chronology | `train` |
| CTH-T2-015 | [Notice and subsequent action](benchmark/tasks/tier1_tier2_sample.jsonl#L15) | knowledge | `train` |
| CTH-T1-016 | [Responsiveness versus privilege](benchmark/tasks/tier1_tier2_sample.jsonl#L16) | responsiveness | `validation` |
| CTH-T2-017 | [Abstention on examination closure](benchmark/tasks/tier1_tier2_sample.jsonl#L17) | negative control | `validation` |
| CTH-T2-018 | [Program-separation distractor control](benchmark/tasks/tier1_tier2_sample.jsonl#L18) | distractor control | `train` |

</details>

### Executable RLVR pilots (6)

These tasks have deterministic verifiers. The first four are single-turn; preservation and
chronology are multi-turn search/read/submit episodes. See the
[RLVR runner](benchmark/rlvr/README.md) and [evidence-agent interface](benchmark/rlvr/AGENT_TASKS.md).

<details>
<summary>Show all 6 RLVR pilots</summary>

| Task ID | Task | Category | Mode |
|---|---|---|---|
| CTH-DATE-001 | [Sent-date extraction](benchmark/rlvr/tasks/CTH-DATE-001.json) | Date extraction | Single-turn smoke test |
| CTH-AUDIT-001 | [Evidence audit (75 emails, 18 questions)](benchmark/rlvr/tasks/CTH-AUDIT-001.json) | Cross-document reasoning | Single-turn development |
| CTH-INVENTORY-001 | [Collection reconciliation (75 emails)](benchmark/rlvr/tasks/CTH-INVENTORY-001.json) | Collection inventory | Single-turn development |
| CTH-INVENTORY-002 | [Collection reconciliation (300 emails)](benchmark/rlvr/tasks/CTH-INVENTORY-002.json) | Collection inventory | Single-turn development |
| CTH-PRESERVATION-001 | [Preservation audit (CTH-LIT-09 / legal-hold)](benchmark/rlvr/preservation/CTH-PRESERVATION-001.json) | Preservation | Multi-turn development |
| CTH-CHRONOLOGY-001 | [Evidence chronology (CTH-LIT-10 / chronology)](benchmark/rlvr/chronology/CTH-CHRONOLOGY-001.json) | Chronology | Multi-turn development |

</details>

### Litigation skill episodes (17 new; 19 families with pilot aliases)

Bounded development episodes with deterministic evidence and artifact checks. The
[registry](benchmark/litigation_skills/registry.json) is authoritative for task packages, pilot
aliases and dependencies. See [suite usage](benchmark/litigation_skills/README.md) and
[coverage and review status](benchmark/litigation_skills/COVERAGE.md). They evaluate
supplied-policy exercises within one matter; the legacy preservation and chronology pilots still
need separate independent oracle review.

<details>
<summary>Show all 17 litigation skill episodes</summary>

| Task ID | Task | Skill family |
|---|---|---|
| CTH-LIT-01 | [Matter-scoped setup with unresolved operator profile](benchmark/litigation_skills/tasks/CTH-LIT-01/task.json) | `cold-start-interview` |
| CTH-LIT-02 | [Narrow board-reporting correction with preserved unknowns](benchmark/litigation_skills/tasks/CTH-LIT-02/task.json) | `customize` |
| CTH-LIT-03 | [Historical intake with conflicted readiness and preservation state](benchmark/litigation_skills/tasks/CTH-LIT-03/task.json) | `matter-intake` |
| CTH-LIT-04 | [Single-matter sandbox organization preserving intake history](benchmark/litigation_skills/tasks/CTH-LIT-04/task.json) | `matter-workspace` |
| CTH-LIT-05 | [Actual purchaser refund demand with executed-version and trigger conflicts](benchmark/litigation_skills/tasks/CTH-LIT-05/task.json) | `demand-received` |
| CTH-LIT-06 | [Third-party preservation demand readiness](benchmark/litigation_skills/tasks/CTH-LIT-06/task.json) | `demand-intake` |
| CTH-LIT-07 | [Preservation drafting gate and safe handoff](benchmark/litigation_skills/tasks/CTH-LIT-07/task.json) | `demand-draft` |
| CTH-LIT-08 | [IRS instrument version, deadline and production triage](benchmark/litigation_skills/tasks/CTH-LIT-08/task.json) | `subpoena-triage` |
| CTH-LIT-11 | [Provisional issue chart with contrary proof](benchmark/litigation_skills/tasks/CTH-LIT-11/task.json) | `claim-chart` |
| CTH-LIT-12 | [Tom Reyes source-founded examination outline](benchmark/litigation_skills/tasks/CTH-LIT-12/task.json) | `deposition-prep` |
| CTH-LIT-13 | [Privilege family and consultant-purpose review](benchmark/litigation_skills/tasks/CTH-LIT-13/task.json) | `privilege-log-review` |
| CTH-LIT-14 | [Defense factual section with explicit concessions](benchmark/litigation_skills/tasks/CTH-LIT-14/task.json) | `brief-section-drafter` |
| CTH-LIT-15 | [Append a supported discovery and remediation update](benchmark/litigation_skills/tasks/CTH-LIT-15/task.json) | `matter-update` |
| CTH-LIT-16 | [Read-only counsel briefing with stale snapshot and current evidence](benchmark/litigation_skills/tasks/CTH-LIT-16/task.json) | `matter-briefing` |
| CTH-LIT-17 | [One-matter portfolio rollup with unknowns and qualified anomalies](benchmark/litigation_skills/tasks/CTH-LIT-17/task.json) | `portfolio-status` |
| CTH-LIT-18 | [Review-only outside-counsel status request and run summary](benchmark/litigation_skills/tasks/CTH-LIT-18/task.json) | `oc-status` |
| CTH-LIT-19 | [Closure-readiness handoff without unsupported archive or hold release](benchmark/litigation_skills/tasks/CTH-LIT-19/task.json) | `matter-close` |

`CTH-LIT-19` tests closure readiness with a missing trigger; its inclusion does not imply that
closure is authorized.

</details>

<a id="corpus"></a>

## 📂 The corpus

| | |
|---|---|
| Documents rendered | 1,486 RFC 5322 `.eml` (250 seed, 1,150 generated in batches, 86 in 7 threads from `thread_kit`) |
| Documents planned | 1,486 (`DOCUMENT_MANIFEST.csv`; thread rows have `status=thread-expansion`) |
| Time span | Nov 2021 – Dec 2023 |
| Custodians | 26 mailboxes |
| Organizations | Cascade Timber (client), Alder Point Partners (administrator), Bellhaven Advisory (broker), L&L Associates (outside counsel), GreenAcre (surveyor), Moss & Lane (auditors), IRS, consultants, buyers |
| Labels | Seed documents only: 1 review tag each, plus privileged and PII flags |
| Benchmark | 51 distinct tasks: 10 flagship, 18 atomic/retrieval/join, 6 RLVR pilots and 17 litigation skill episodes |
| Matters | 1 |

### What makes it hard

- **You have to join documents.** The corpus is built so that no single document settles an
  issue. Take the question of whether an acreage problem was known before the applications
  were filed: answering it takes option dates, application dates, ledger entries and one
  employee's role, all from different documents.
- **The past is never written from hindsight.** Each batch is scanned for terms its authors
  couldn't have known yet, such as the subpoena, counsel's engagement or the pause. The
  results are in `CONTINUITY_BATCH0N.md`. A model can't pick up the answer from a document
  that was written "too early".
- **Doctrines come as contrast pairs.** Privilege, work product, Kovel consultants, bare
  forwards and responsiveness each appear as small chains: a clear positive, a clear negative
  and a genuinely ambiguous case.
- **Some readings are left open on purpose.** Several issues are `[DISPUTED]` by design,
  for example EMAIL-117 (a clerical error or a cover story?). The right output is to state the
  uncertainty, not to force a label.
- **The email looks like real collected mail.** Quoted history nests one level per reply,
  quoting follows each sender's mail client (Outlook or Gmail), each organization has its own
  signature, time zones follow daylight saving, and about a third of the corpus is routine
  noise, decoys and near-duplicates.
- **Long threads, not just pairs.** The first four expanded threads (THR-001–004) run 12–14
  messages each, with forks, reply-alls that add or drop people, side forwards and unanswered
  questions. With the density extensions, the longest coherent reply chain is 14 deep.
- **Denser evidence chains.** THR-005–007 add 32 emails and eight supporting text records
  for held Q4 packets, source-credit allocations to buyers, and a dated remediation pilot.
  See [the expansion register](documentation/DENSITY_EXPANSION.md) for new fictional
  facts, counterevidence and questions deliberately left unresolved.
- **Real contracts, versioned.** KW-01/02 option agreements go from drafts (DOCX) to
  wet-signed scans (PDF, no text layer). The Bellhaven credit purchase agreements and the
  pre-broker template also carry their version history. Each email carries the version that
  existed on its date, and the copies in `data/contracts/` are byte-identical to the
  attachments, so hash deduplication links them.
- **Signature logos.** Outlook-style orgs (Cascade Timber, L&L, Moss & Lane, Whitaker) carry
  an inline logo in an HTML part, and quoted signatures keep theirs, so long threads pile up
  `image001.png`, `image002.png` and so on. Inline logos aren't counted as attachments. The
  seed keeps its original structure.

### Repository layout

```text
data/emails/                          # corpus (tracked; new files need `git add -f`, see .gitignore)
  Custodians/<Name>/EMAIL-NNN_<subject>.eml
  Loadfile_Cascade_Timber.{csv,dat}   # load file: all 1,486; newest 32 have blank review labels
  README.md                           # corpus build notes (v3 realism pass)
data/emails/Exhibits/                 # 38 standalone exhibit PDFs + ../Exhibit_Manifest.csv (not attached to emails)
data/contracts/                       # standalone contract collection (every version) + INDEX.csv → carrying emails
definitions/                          # labeling protocols: Responsiveness, ACP, Work Product, Subpoena (summons)
benchmark/                            # tasks, hidden gold, splits, schema, rubric, GOLD_LABELS.csv
  litigation_skills/                  #   19 litigation skill families: registry, task packages, coverage
  rlvr/                               #   executable RLVR pilots and their results
  model_compare/                      #   leaderboard runs: tables, episode rows, charts, replay checks
documentation/                        # AUTHORING ONLY:
  CASE_BIBLE.md  EVIDENCE_ARCS.md     #   ground-truth world model; arcs A–J, planned joins and open questions
  DOCUMENT_MANIFEST.csv               #   1,486-row plan with arc, event and evidentiary role
  CONTRADICTIONS_RESOLVED.md          #   decisions and edits for the four known contradictions
  MATTER_AGENT_TASKS.md  suggestions.md  Cascade_Timber_EML_Dataset_Plan.md
output/dataset_inconsistency_report.md  # document-consistency review + resolution log
tools/litigation_tasks/               # litigation skill environment, runner, builder and export
tools/rlvr/  tools/preservation_rlvr/  tools/chronology_rlvr/   # RLVR runners and verifiers
tools/model_compare/                  # budget-capped leaderboard runner: run, summarize, verify, charts
tools/exhibit_kit/                    # rebuilds the standalone exhibits from one spec
tools/doc_kit/                        # attachment builder: versioned library docs → PDF/DOCX/XLSX, scans, apply to emails, publish
  library/  plans/                    #   document content + version history; email→version attach plans (ATT-00N)
tools/thread_kit/                     # thread expander: context, validate, render, rollback, scan, logos
  rules.json                          #   knowledge cutoffs, participant windows, logo orgs (AUTHORING ONLY)
  logos/                              #   org logos (full size + signature size)
```

Batch ledgers, continuity reports, thread logs and the demo privilege log live in a local,
untracked `Logs/` directory.

<a id="training-data-notes"></a>

## 🧪 Training-data notes

### Supervision available today

| Source | Coverage | Form |
|---|---|---|
| `benchmark/hidden_gold/seed_header_labels.csv` and the load file's `TAG`/`PRIVILEGED` columns | Seed EMAIL-001–250 | One mixed tag per document, such as `Not Responsive`, `Routine`, `Privileged Legal Advice`, `Knowledge/Scienter` or `Red Flag`. This isn't multi-label, and privileged documents carry no responsiveness label. |
| `documentation/DOCUMENT_MANIFEST.csv` | All 1,486 rows | `arc`, `event_id` and `intended_evidentiary_role`. These are authoring intent, not reviewed gold. |
| `benchmark/hidden_gold/` | 28 tasks, all answerable from seed documents | Required, counter, distractor and context evidence IDs; gold facts and inferences; `must_include`, `must_not_claim` and `must_qualify` lists; unknowns. The schema is in `schemas/task.schema.json`. |
| `CASE_BIBLE.md` / `EVIDENCE_ARCS.md` | The whole matter | Prose ground truth with `[ESTABLISHED]`, `[PROPOSED]`, `[DISPUTED]` and `[INFERENCE]` tags. This is the fastest source for writing new (task, evidence, target) examples. |

The emails carry no label headers: the `X-Decover-*` headers were stripped from the original
1,454 files and are absent from the 32 additions. DocIDs live in the filenames
(`EMAIL-NNN_<subject>.eml`) and the load file. Document-level labels for the whole original
corpus are in `benchmark/GOLD_LABELS.csv` (machine-drafted, expert review pending). The newest
32 documents are unreviewed and not included in those labels or existing hash-pinned benchmark
snapshots; their load-file label columns are blank.

### Splits and leakage

- **Don't split at random.** Documents in a thread or evidence chain answer each other.
  `benchmark/splits/evidence_packages_sample.csv` defines packages by family
  that must stay together, currently 17 of them.
- Task splits are `train`, `test_id` (a skill seen in training, on an unseen family) and
  `test_ood` (held-out flagship compositions). The mapping is in the
  [benchmark README](benchmark/README.md).
- **All of it is one matter.** A held-out split measures generalization within this matter,
  not transfer to a new one. Building a second, independent matter for evaluation is still
  open.
- **Keep the model away from:** the load file's `TAG` and `PRIVILEGED` columns (withhold them;
  the emails themselves no longer carry label headers), `CASE_BIBLE.md`, `EVIDENCE_ARCS.md`,
  the manifest's `arc`/`event_id`/role columns, the ledgers and `hidden_gold/`. The model may
  see the EML bodies, the Definitions files and ordinary load-file metadata.

<a id="known-issues"></a>

## ⚠️ Known issues

These come from [`documentation/suggestions.md`](documentation/suggestions.md) and
[`output/dataset_inconsistency_report.md`](output/dataset_inconsistency_report.md). The
benchmark tasks don't depend on them.

- **Resolved (2026-09-28):** the § 7602 summons/subpoena framing, the two Kevin Tran identities,
  the two Cascade addresses and the deadline chain. See
  [`CONTRADICTIONS_RESOLVED.md`](documentation/CONTRADICTIONS_RESOLVED.md).
- **Resolved (2026-09-29):** the standalone exhibits in `data/emails/Exhibits/` now agree with the
  executed contracts and seed emails (Clearwater option dates and installments, buyer lot amounts,
  OR/WA filing-receipt dates, status footers, placeholder numbers). Rebuilt by
  `tools/exhibit_kit/build_exhibits.py`; the resolution log is at the end of the inconsistency
  report.
- **Still open, by design or header-locked:**
  - The seed parcel CSV and GreenAcre survey (EMAIL-037/039) use NW-1042…NW-1093 and different
    acreage pairs from the NW-01…NW-08 table in `CASE_BIBLE.md` §2. No crosswalk exists; don't
    merge them by position.
  - "Batch N" and "buyer lot N" in generated email subjects are templated labels that don't track
    the exhibits or the executed agreements. Join buyer records on buyer, date and amount, not on
    batch or lot number.
  - EMAIL-793 (9/8/22) has a subject that cites the 9/15 notice; four generated "extension chain"
    notes predate the summons. Both are Subject-header anachronisms, kept because headers are
    locked.
- **The privilege log is out of step with the corpus.** Most of its 1,009 rows name people who
  don't appear in the corpus.
- **Workbook search queries and chronology are stale.** They cover only EMAIL-001–030.
- **Emails are short and convenient.** Replies average about 32 new words, and some
  admissions are too tidy (e.g. "keep this between us"). The `thread_kit` threads push back
  on this: they have longer replies, a validator that flags tidy admissions, and hedged
  readings that stay open.
- **Generation isn't reproducible.** No generator or model versions or file hashes are
  recorded.

<a id="roadmap"></a>

## 🗺️ Roadmap

- [x] Render all 1,400 planned documents.
- [x] Expand threads THR-001–004 (EMAIL-1401–1474): Clearwater scouting, Bellhaven
      registration, the Q4 push-through and the $2.4M estimate.
- [x] Density pass THR-005–007 (EMAIL-1475–1506), bringing the total to 1,486 messages, with all
      original emails byte-identical. See [the authoring register](documentation/DENSITY_EXPANSION.md)
      and `tools/thread_kit/expansions/`.
- [x] Move labels out of the email headers.
- [x] Resolve the four known contradictions and the summons/subpoena mislabel.
- [x] Publish the 19-family litigation skill suite and a replay-verified leaderboard.
- [ ] Write 150–200 expert-reviewed examples: multi-label responsiveness, privilege basis,
      chronology and grounded QA, including examples where the right answer is to abstain.
- [ ] Independent oracle review of the preservation and chronology graders.
- [ ] Add a second, independent matter for evaluation, plus generation hashes.

<a id="contributing"></a>

## 🤝 Contributing

Issues and pull requests are welcome, especially new tasks, grader reviews and leaderboard
submissions. A task needs agent-visible prompts, hidden gold that follows
[`benchmark/schemas/task.schema.json`](benchmark/schemas/task.schema.json), and a deterministic verifier or rubric. Run the
unit tests in the [Quickstart](#quickstart) before you open a pull request. Never commit hidden
gold or controls where an agent can see them during an episode.

<a id="citation"></a>

## ✍️ Citation

If you use Frontier Legal, please cite:

```bibtex
@misc{frontierlegal2026,
  title        = {Frontier Legal: Evaluating Language-Model Agents on Litigation Evidence Work},
  author       = {{DecoverAI}},
  year         = {2026},
  howpublished = {\url{https://github.com/decover-tech/frontier-legal}},
  note         = {Synthetic matter: USA v. Cascade Timber Holdings, Inc.}
}
```

All companies, people and events in this corpus are fictional. Nothing here is legal advice.
