"""Render social-media and results-page charts from a published summary.json."""
import argparse, json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

from tools.rlvr.environment import ROOT

SURFACE, INK, INK2, GRID = '#ffffff', '#191919', '#666666', '#e6e6e6'
BAR = '#257de0'          # one hue for ranked bars (reference palette slot 1)
COST = '#8a8a8a'         # neutral for the secondary measure
plt.rcParams.update({'font.family': ['Helvetica Neue', 'Arial', 'DejaVu Sans'], 'text.color': INK,
                     'axes.edgecolor': GRID, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK})


def hbar(ax, labels, values, color, fmt, title, xmax, ci=None):
    y = range(len(labels))[::-1]
    ax.barh(list(y), values, color=color, height=0.56, edgecolor=SURFACE, linewidth=2)
    for i, (yi, v) in enumerate(zip(y, values)):
        end = v
        if ci:
            lo, hi = ci[i]; end = hi
            ax.plot([lo, hi], [yi, yi], color=INK, linewidth=1.5, solid_capstyle='butt')
            ax.plot([lo, lo], [yi - 0.1, yi + 0.1], color=INK, linewidth=1.5); ax.plot([hi, hi], [yi - 0.1, yi + 0.1], color=INK, linewidth=1.5)
        ax.text(end + xmax * 0.015, yi, fmt(v), va='center', ha='left', fontsize=15, fontweight='bold', color=INK)
    ax.set_yticks(list(y), labels, fontsize=15)
    ax.set_xlim(0, xmax); ax.set_xticks([])
    for s in ('top', 'right', 'bottom'): ax.spines[s].set_visible(False)
    ax.spines['left'].set_color(GRID)
    ax.tick_params(axis='y', length=0, pad=10)
    ax.set_title(title, loc='left', fontsize=13, color=INK2, pad=10)


def social(summary, path):
    ms = summary['models']  # already sorted by strict composite, best first
    labels = [m['label'] for m in ms]
    score = [100 * (m['strict_composite'] or 0) for m in ms]
    cost = [m['cost_per_episode_usd'] for m in ms]
    fig = plt.figure(figsize=(12, 6.75), dpi=150, facecolor=SURFACE)
    fig.text(0.05, 0.9, 'Frontier Legal: which model handles litigation work best?', fontsize=24, fontweight='bold')
    fig.text(0.05, 0.84, f"{len(summary['tasks'])} agentic litigation tasks · {summary['runs_per_task']} runs each · "
             'deterministic evidence-backed grading', fontsize=14, color=INK2)
    a1 = fig.add_axes([0.2, 0.2, 0.42, 0.52], facecolor=SURFACE)
    ci = [(100 * m['strict_composite_ci95'][0], 100 * m['strict_composite_ci95'][1]) for m in ms]
    hbar(a1, labels, score, BAR, lambda v: f'{v:.1f}%', 'Composite score, with 95% interval (higher is better)', max(h for _, h in ci) * 1.22 or 1, ci)
    a2 = fig.add_axes([0.72, 0.2, 0.22, 0.52], facecolor=SURFACE)
    hbar(a2, [''] * len(ms), cost, COST, lambda v: f'${v:.2f}', 'Cost per task run', max(cost) * 1.45 or 1)
    a2.set_yticks([])
    fig.text(0.05, 0.07, 'Synthetic matter USA v. Cascade Timber Holdings · OpenRouter, low reasoning effort, equal token budgets · '
             f"{summary['started'][:10]}", fontsize=10.5, color=INK2)
    fig.text(0.95, 0.07, 'DecoverAI · Frontier Legal', fontsize=11, color=INK, ha='right', fontweight='bold')
    fig.savefig(path, facecolor=SURFACE); plt.close(fig)


def heatmap(summary, path):
    ms, tasks = summary['models'], summary['tasks']
    data = [[(m['per_task'][t]['mean'] or 0) * 100 for m in ms] for t in tasks]
    cmap = LinearSegmentedColormap.from_list('seq', ['#eef5fd', '#9cc5f2', '#257de0', '#0d3b73'])
    fig, ax = plt.subplots(figsize=(8.5, 11), dpi=150, facecolor=SURFACE)
    ax.imshow(data, cmap=cmap, vmin=0, vmax=100, aspect='auto')
    for i, row in enumerate(data):
        for j, v in enumerate(row):
            ax.text(j, i, f'{v:.0f}', ha='center', va='center', fontsize=11, color='#ffffff' if v > 55 else INK)
    ax.set_xticks(range(len(ms)), [m['label'] for m in ms], fontsize=12); ax.xaxis.tick_top()
    ax.set_yticks(range(len(tasks)), [f"{t}  {summary['skills'][t]}" for t in tasks], fontsize=10.5)
    ax.tick_params(length=0)
    for s in ax.spines.values(): s.set_visible(False)
    ax.set_xticks([x - 0.5 for x in range(1, len(ms))], minor=True); ax.set_yticks([y - 0.5 for y in range(1, len(tasks))], minor=True)
    ax.grid(which='minor', color=SURFACE, linewidth=2); ax.tick_params(which='minor', length=0)
    ax.set_title('Mean score by task (%)', loc='left', fontsize=14, pad=34)
    fig.tight_layout(); fig.savefig(path, facecolor=SURFACE); plt.close(fig)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--publish', type=Path, default=ROOT / 'benchmark/model_compare/2026-12')
    args = parser.parse_args(argv)
    summary = json.loads((args.publish / 'summary.json').read_text())
    social(summary, args.publish / 'leaderboard_social.png')
    heatmap(summary, args.publish / 'per_task_heatmap.png')
    print(args.publish)


if __name__ == '__main__':
    raise SystemExit(main())
