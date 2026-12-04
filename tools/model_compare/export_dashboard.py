"""Write the dashboard's data files ({rows, meta} JSON) from a published summary.json."""
import json, sys
from pathlib import Path

publish = Path(sys.argv[1] if len(sys.argv) > 1 else 'benchmark/model_compare/2026-12')
s = json.loads((publish / 'summary.json').read_text())
code = [{'label': 'export_dashboard.py', 'value': Path(__file__).read_text(), 'type': 'code', 'lang': 'python'},
        {'label': 'summarize.py', 'value': (Path(__file__).parent / 'summarize.py').read_text(), 'type': 'code', 'lang': 'python'},
        {'label': 'Input', 'value': 'output/model_compare/2026-12 (171 replay-verified episodes) → summary.json'}]
board = [{'model': m['model'], 'label': m['label'], 'rank': i + 1,
          'composite_pct': round(100 * m['strict_composite'], 1),
          'ci_low_pct': round(100 * m['strict_composite_ci95'][0], 1), 'ci_high_pct': round(100 * m['strict_composite_ci95'][1], 1),
          'episodes': m['episodes'], 'scored': m['scored'], 'task_wins': m['task_wins'], 'schema_failures': m['schema_failures'],
          'zero_scores': m['zero_scores'], 'full_passes': m['full_passes'],
          'mean_task_sd_pp': round(100 * m['mean_task_sd'], 1), 'best_episode_pct': round(100 * m['max_episode'], 1),
          'cost_usd': m['cost_usd'], 'cost_per_episode_usd': round(m['cost_per_episode_usd'], 2)}
         for i, m in enumerate(s['models'])]
gaps = []
for i, a in enumerate(s['models']):
    for b in s['models'][i + 1:]:
        g = a['gaps'][b['model']]
        gaps.append({'comparison': f"{a['label']} vs {b['label']}", 'leader': a['label'], 'trailer': b['label'],
                     'gap_pp': round(100 * g['mean'], 1), 'ci_low_pp': round(100 * g['ci95'][0], 1),
                     'ci_high_pp': round(100 * g['ci95'][1], 1), 'p_greater': round(g['p_greater'], 3),
                     'crosses_zero': 'yes' if g['ci95'][0] <= 0 <= g['ci95'][1] else 'no'})
(publish / 'dashboard_leaderboard.json').write_text(json.dumps({'rows': board, 'meta': code}, indent=1))
(publish / 'dashboard_gaps.json').write_text(json.dumps({'rows': gaps, 'meta': code}, indent=1))
print(json.dumps(board, indent=1)); print(json.dumps(gaps, indent=1))
