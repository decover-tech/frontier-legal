"""Summarize a tools.model_compare run into episodes.csv, summary.json and LEADERBOARD.md.

Scoring follows the October 2026 leaderboard conventions: rewards are deterministic verifier
scores; provider/transport errors, output-token exhaustion and budget/wall-clock aborts are
unscored (never zero); every scored zero is kept. The composite weights the task means
equally and needs at least one scored run per task. The strict composite counts unscored
episodes as zero, so a model cannot gain from failing to finish.
"""
import argparse, csv, json, random, statistics
from pathlib import Path

from tools.rlvr.environment import ROOT
from .run import LABELS, read_episode, selection

TOKEN_LIMIT = {'episode_output_token_limit', 'EPISODE_OUTPUT_TOKEN_LIMIT'}


def classify(r):
    """Return (reward or None, status)."""
    if r is None:
        return None, 'aborted'
    res = r.get('result') or {}
    codes = set(res.get('failure_codes') or []) | {r.get('request_error')} - {None}
    if codes & TOKEN_LIMIT:
        return None, 'output_token_limit'
    if r.get('request_error') or res.get('status') == 'request_error' or res.get('reward') is None:
        return None, 'provider_error'
    return float(res['reward']), 'scored'


def steps(directory, r):
    if r and 'steps' in r:
        return r['steps']
    found = sorted(directory.glob('*/trajectory.json'))
    return len(json.loads(found[-1].read_text()).get('transitions', [])) if found else None


def summarize(out):
    skills = {row['task_id']: row['skill'] for row in json.loads((ROOT / 'benchmark/litigation_skills/registry.json').read_text())}
    selected, tasks = selection(out)
    rows = []
    aborted = {a.split(':')[0] for a in json.loads((out / 'state.json').read_text()).get('aborted', [])}
    for model in selected:
        for task in tasks:
            for d in sorted((out / 'episodes' / model / task).glob('run*')):
                r = read_episode(d)
                if r is None and f'{model}|{task}|{d.name[3:]}' not in aborted:
                    continue  # still running
                reward, status = classify(r)
                rows.append({'model': model, 'label': LABELS.get(model, model), 'task_id': task, 'skill': skills[task],
                             'run': int(d.name[3:]), 'status': status, 'reward': reward,
                             'terminal_error': (r or {}).get('result', {}) and ((r.get('result') or {}).get('error') or ','.join((r.get('result') or {}).get('failure_codes') or [])) or None,
                             'passed': bool(r and (r.get('result') or {}).get('passed') or (r and (r.get('result') or {}).get('success'))),
                             'cost_usd': round(float((r or {}).get('reported_cost_usd') or (r or {}).get('known_cost_subtotal_usd') or 0), 6),
                             'cost_complete': bool(r) and r.get('reported_cost_usd') is not None,
                             'output_tokens': (r or {}).get('reported_output_tokens'), 'steps': steps(d, r)})
    models = []
    for model in selected:
        mine = [x for x in rows if x['model'] == model]
        per_task, sds, strict = {}, [], []
        for task in tasks:
            ep = [x for x in mine if x['task_id'] == task]
            scored = [x['reward'] for x in ep if x['reward'] is not None]
            per_task[task] = {'mean': statistics.mean(scored) if scored else None, 'scored': len(scored), 'episodes': len(ep),
                              'sd': statistics.stdev(scored) if len(scored) > 1 else None}
            if len(scored) > 1: sds.append(statistics.stdev(scored))
            if ep: strict.append(statistics.mean([x['reward'] or 0.0 for x in ep]))
        means = [v['mean'] for v in per_task.values()]
        observed = [m for m in means if m is not None]
        scored_rewards = [x['reward'] for x in mine if x['reward'] is not None]
        models.append({'model': model, 'label': LABELS.get(model, model), 'openrouter_id': selected[model],
                       'episodes': len(mine), 'scored': len(scored_rewards),
                       'unscored_by_status': {s: sum(x['status'] == s for x in mine) for s in ('provider_error', 'output_token_limit', 'aborted') if any(x['status'] == s for x in mine)},
                       'composite': statistics.mean(means) if observed and len(observed) == len(tasks) else None,
                       'observed_task_mean': statistics.mean(observed) if observed else None,
                       'strict_composite': statistics.mean(strict) if len(strict) == len(tasks) else None,
                       'mean_task_sd': statistics.mean(sds) if sds else None,
                       'min_episode': min(scored_rewards) if scored_rewards else None,
                       'max_episode': max(scored_rewards) if scored_rewards else None,
                       'full_passes': sum(x['passed'] for x in mine),
                       'zero_scores': sum(x['reward'] == 0 for x in mine),
                       'schema_failures': sum(x['terminal_error'] == 'format_failure' for x in mine),
                       'task_wins': 0, 'cost_usd': round(sum(x['cost_usd'] for x in mine), 2),
                       'cost_per_episode_usd': round(sum(x['cost_usd'] for x in mine) / len(mine), 3) if mine else None,
                       'mean_steps': statistics.mean([x['steps'] for x in mine if x['steps'] is not None] or [0]),
                       'per_task': per_task})
    for task in tasks:
        best = max((m['per_task'][task]['mean'] for m in models if m['per_task'][task]['mean'] is not None), default=None)
        for m in models:
            if best is not None and m['per_task'][task]['mean'] == best: m['task_wins'] += 1
    bootstrap(rows, models, tasks)
    models.sort(key=lambda m: -(m['strict_composite'] or 0))
    state = json.loads((out / 'state.json').read_text())
    return rows, {'benchmark': f'Frontier Legal — Cascade Timber litigation skills ({len(tasks)} task families)', 'tasks': tasks,
                  'skills': skills, 'settings': state['settings'], 'started': state['started'], 'finished': state.get('finished'),
                  'budget_usd': state['budget_usd'], 'key_spend_usd': state.get('final_key_spend_usd'),
                  'runs_per_task': max((x['run'] for x in rows), default=0), 'models': models,
                  **({'native_tools': state['native_tools']} if state.get('native_tools') else {})}


def bootstrap(rows, models, tasks, draws=10000, seed=7):
    """Two-level bootstrap of the strict composite: resample tasks, then runs within each task.
    Adds a 95% interval per model and pairwise gap intervals (same draws for every model)."""
    by = {}
    for x in rows:
        by.setdefault(x['model'], {}).setdefault(x['task_id'], []).append(x['reward'] or 0.0)
    rng = random.Random(seed); keys = [m['model'] for m in models]
    samples = {k: [] for k in keys}
    for _ in range(draws):
        picked = [rng.choice(tasks) for _ in tasks]
        for k in keys:
            samples[k].append(statistics.mean(statistics.mean(rng.choices(by[k][t], k=len(by[k][t]))) for t in picked))
    ci = lambda xs: (sorted(xs)[int(0.025 * draws)], sorted(xs)[int(0.975 * draws) - 1])
    for m in models:
        m['strict_composite_ci95'] = ci(samples[m['model']])
        m['gaps'] = {}
        for other in keys:
            if other != m['model']:
                d = [a - b for a, b in zip(samples[m['model']], samples[other])]
                m['gaps'][other] = {'mean': statistics.mean(d), 'ci95': ci(d), 'p_greater': sum(v > 0 for v in d) / draws}


def pct(v):
    return 'N/A' if v is None else f'{100 * v:.2f}%'


def sd(v):
    return 'N/A' if v is None else f'{100 * v:.2f}'


def markdown(summary):
    s = summary
    lines = [f"# Frontier Legal model comparison — {s['started'][:10]}", '',
             f"{len(s['tasks'])} litigation skill tasks × {s['runs_per_task']} runs × {len(s['models'])} models on the Cascade Timber matter. "
             f"Deterministic verifier rewards, as percentages. Budget cap ${s['budget_usd']:.0f}; recorded key spend ${s['key_spend_usd'] or 0:.2f}.", '',
             '| Model | Episodes / scored | Strict composite | 95% CI | Composite | Mean task SD (pp) | Worst–best episode | Task wins | Full passes | Schema-invalid submissions | Cost (USD) | $/episode |',
             '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for m in s['models']:
        lines.append(f"| {m['label']} | {m['episodes']} / {m['scored']} | **{pct(m['strict_composite'])}** | {100 * m['strict_composite_ci95'][0]:.1f}–{100 * m['strict_composite_ci95'][1]:.1f} | {pct(m['composite'])} | "
                     f"{sd(m['mean_task_sd'])} | {pct(m['min_episode'])}–{pct(m['max_episode'])} | "
                     f"{m['task_wins']} | {m['full_passes']} | {m['schema_failures']} | ${m['cost_usd']:.2f} | ${m['cost_per_episode_usd']:.2f} |")
    lines += ['', '## Pairwise gaps (strict composite)', '', '| Comparison | Gap (pp) | 95% CI | Bootstrap P(gap > 0) |', '|---|---:|---:|---:|']
    for i, a in enumerate(s['models']):
        for b in s['models'][i + 1:]:
            g = a['gaps'][b['model']]
            lines.append(f"| {a['label']} − {b['label']} | {100 * g['mean']:+.1f} | {100 * g['ci95'][0]:+.1f} to {100 * g['ci95'][1]:+.1f} | {g['p_greater']:.3f} |")
    lines += ['', '## Per-task means', '', '| Task | Skill | ' + ' | '.join(m['label'] for m in s['models']) + ' |',
              '|---|---|' + '---:|' * len(s['models'])]
    for t in s['tasks']:
        lines.append(f"| {t} | `{s['skills'][t]}` | " + ' | '.join(
            pct(m['per_task'][t]['mean']) + ('' if m['per_task'][t]['scored'] == m['per_task'][t]['episodes'] else f" ({m['per_task'][t]['scored']}/{m['per_task'][t]['episodes']})")
            for m in s['models']) + ' |')
    lines += ['', '## Method', '',
              f"- Settings: reasoning effort `{s['settings']['reasoning_effort']}`, {s['settings']['max_output_tokens']:,} output tokens per request, "
              f"{s['settings']['episode_output_tokens']:,} per episode, provider fallbacks disabled, fresh context per episode, all via OpenRouter.",
              f"- **Strict composite** equally weights the {len(s['tasks'])} task means and counts unscored episodes (provider errors, output-token exhaustion, aborts) as 0. "
              '**Composite** follows the October convention: unscored episodes are excluded, and it is N/A unless every task has a scored run.',
              f"- The 95% CI is a two-level bootstrap (resample the {len(s['tasks'])} tasks, then runs within each task; 10,000 draws, seed 7). It reflects task and run sampling within this one matter only.",
              '- Step limits are the committed per-task limits (120 actions; 80 for CTH-LIT-09 preservation). The October 2026 leaderboard allowed 300 actions on a different 10-task set, so scores are not directly comparable with it.',
              '- Mean task SD averages within-task sample standard deviations; with few runs per task it is a rough variability signal, not a confidence interval.',
              '- A schema-invalid final submission (for example, a citation quote under the schema minimum of 20 characters) scores 0 for the whole episode, as the task contract states; these are counted separately.',
              '- Task wins count tasks where the model has the highest mean (ties credit every tied model).',
              '- One synthetic matter, development-grade tasks. CTH-LIT-09 (preservation) and CTH-LIT-10 (chronology) use the legacy pilot graders, which still need independent oracle review. '
              'Graders score evidence-backed structured findings, not prose quality. Equal requested reasoning effort does not mean equal compute across providers.', '']
    if s.get('native_tools'):
        lines += ['Native tools: ' + ', '.join(s['native_tools']) + ' ran with the episode actions declared as native tools '
                  '(tools/model_compare/native_tools.py), because without them the model attempts function calls the API rejects. '
                  'Environments and graders are unchanged.', '']
    unscored = [f"{m['label']}: " + ', '.join(str(v) + ' ' + k.replace('_', ' ') for k, v in m['unscored_by_status'].items()) for m in s['models'] if m['unscored_by_status']]
    if unscored:
        lines += ['Unscored episodes — ' + '; '.join(unscored) + '.', '']
    return '\n'.join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'output/model_compare/2026-12')
    parser.add_argument('--publish', type=Path, default=ROOT / 'benchmark/model_compare/2026-12')
    args = parser.parse_args(argv)
    rows, summary = summarize(args.output.resolve())
    args.publish.mkdir(parents=True, exist_ok=True)
    with (args.publish / 'episodes.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    (args.publish / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    (args.publish / 'LEADERBOARD.md').write_text(markdown(summary))
    print(markdown(summary))


if __name__ == '__main__':
    raise SystemExit(main())
