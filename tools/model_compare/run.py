"""Run every litigation skill family for several OpenRouter models under a hard USD cap.

Rounds are complete passes (every task x every model). A new round starts only when
its cost, projected from measured episodes, fits under the cap. Spend is metered by the
OpenRouter key's own usage counter, so in-flight and failed calls are counted too; if it
reaches the cap, running episodes are terminated and nothing new starts.

    OPENROUTER_API_KEY=... python3 -m tools.model_compare.run --budget-usd 300

Settings (reasoning effort, per-request token limit, request timeout) are fixed per output directory.
Pick a subset with --models (keys of MODELS) and --tasks; the selection is stored in the
output directory's state.json, which summarize and verify read back. When resuming, models
or tasks passed explicitly are added to the stored selection.

The key is read only from the environment and passed to child runners the same way.
Re-running with the same --output resumes: finished episodes are not repeated.
"""
import argparse, json, os, subprocess, sys, time, urllib.request
from datetime import datetime, timezone
from pathlib import Path

from tools.rlvr.environment import ROOT
from tools.rlvr.providers import tls_context

MODELS = {'grok-4.7': 'x-ai/grok-4.7', 'claude-opus-5.5': 'anthropic/claude-opus-5.5', 'gpt-6.2-sol': 'openai/gpt-6.2-sol',
          'gpt-6.2-astra': 'openai/gpt-6.2-astra', 'claude-fable-5.2': 'anthropic/claude-fable-5.2',
          'gemini-4-neon': 'google/gemini-4-neon', 'gemini-4-hydrogen': 'google/gemini-4-hydrogen',
          'gemini-4-carbon': 'google/gemini-4-carbon'}
LABELS = {'grok-4.7': 'Grok 4.7', 'claude-opus-5.5': 'Claude Opus 5.5', 'gpt-6.2-sol': 'GPT-6.2 Sol',
          'gpt-6.2-astra': 'GPT-6.2 Astra', 'claude-fable-5.2': 'Claude Fable 5.2', 'gemini-4-neon': 'Gemini 4 Neon',
          'gemini-4-hydrogen': 'Gemini 4 Hydrogen', 'gemini-4-carbon': 'Gemini 4 Carbon'}
DEFAULT_MODELS = ['grok-4.7', 'claude-opus-5.5', 'gpt-6.2-sol']
# Models that only work with the episode actions declared as native tools; they always run
# through tools.model_compare.native_tools, and state.json lists them under native_tools.
NATIVE_TOOLS = {'gemini-4-neon'}
TASKS = [f'CTH-LIT-{i:02d}' for i in range(1, 20)]
LEGACY = {'CTH-LIT-09': 'tools.preservation_rlvr.run', 'CTH-LIT-10': 'tools.chronology_rlvr.run'}
SETTINGS = {'reasoning_effort': 'low', 'max_output_tokens': 16384, 'episode_output_tokens': 131072,
            'request_timeout_seconds': 300, 'provider_fallbacks': False}
# Worst-case reservation per in-flight episode before measurements exist (USD).
# Astra and Fable list at 4x Sol's and 2x Opus 5.5's token prices; Gemini 4 Neon, Hydrogen and Carbon
# at 0.75x, 0.375x and 1x Opus 5.5's.
RESERVE = {'claude-opus-5.5': 12.0, 'grok-4.7': 5.0, 'gpt-6.2-sol': 4.0, 'gpt-6.2-astra': 10.0, 'claude-fable-5.2': 24.0,
           'gemini-4-neon': 10.0, 'gemini-4-hydrogen': 6.0, 'gemini-4-carbon': 12.0}


def selection(out):
    """The models ({key: OpenRouter id}) and tasks a run directory was started with."""
    state = json.loads((out / 'state.json').read_text())
    return state['models'], state['tasks']


def log(*parts):
    print(datetime.now().strftime('%H:%M:%S'), *parts, flush=True)


def key_usage():
    request = urllib.request.Request('https://openrouter.ai/api/v1/key',
                                     headers={'Authorization': 'Bearer ' + os.environ['OPENROUTER_API_KEY']})
    with urllib.request.urlopen(request, context=tls_context(), timeout=30) as response:
        return float(json.load(response)['data']['usage'])


def command(model, task, directory, s=SETTINGS):
    wrap = [sys.executable, '-m', 'tools.model_compare.native_tools'] if model in NATIVE_TOOLS else [sys.executable, '-m']
    if task in LEGACY:
        return wrap + [LEGACY[task], '--model', 'openrouter:' + MODELS[model], '--output-dir', str(directory),
                '--reasoning-effort', s['reasoning_effort'], '--max-output-tokens', str(s['max_output_tokens']),
                '--episode-output-tokens', str(s['episode_output_tokens']), '--timeout', str(s['request_timeout_seconds']),
                '--wall-timeout', str(s['request_timeout_seconds'])]
    return wrap + ['tools.litigation_tasks.run', '--task', task, '--model', MODELS[model],
            '--output', str(directory), '--reasoning-effort', s['reasoning_effort'],
            '--max-output-tokens', str(s['max_output_tokens']), '--episode-output-tokens', str(s['episode_output_tokens']),
            '--request-timeout', str(s['request_timeout_seconds'])]


def episode_dir(out, model, task, rnd):
    return out / 'episodes' / model / task / f'run{rnd}'


def read_episode(directory):
    """Return the runner's result.json (one run subdirectory per episode directory), or None."""
    found = sorted(directory.glob('*/result.json'))
    return json.loads(found[-1].read_text()) if found else None


def episode_cost(result):
    return float(result.get('reported_cost_usd') or result.get('known_cost_subtotal_usd') or 0.0)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--budget-usd', type=float, default=300.0)
    parser.add_argument('--max-rounds', type=int, default=5)
    parser.add_argument('--concurrency', type=int, default=12)
    parser.add_argument('--projection-margin', type=float, default=1.2, help='Multiply projected round cost by this')
    parser.add_argument('--episode-wall-hours', type=float, default=3.0)
    parser.add_argument('--models', nargs='+', choices=list(MODELS), help=f'Default: {" ".join(DEFAULT_MODELS)}')
    parser.add_argument('--tasks', nargs='+', choices=TASKS, help='Default: all')
    parser.add_argument('--reasoning-effort', choices=['low', 'medium', 'high'], help=f"Default: {SETTINGS['reasoning_effort']}")
    parser.add_argument('--max-output-tokens', type=int, help=f"Per request. Default: {SETTINGS['max_output_tokens']}")
    parser.add_argument('--request-timeout', type=int, help=f"Seconds per request. Default: {SETTINGS['request_timeout_seconds']}")
    parser.add_argument('--output', type=Path, default=ROOT / 'output/model_compare/2026-12')
    args = parser.parse_args(argv)
    if 'OPENROUTER_API_KEY' not in os.environ:
        parser.error('Set OPENROUTER_API_KEY in the environment')
    out = args.output.resolve(); out.mkdir(parents=True, exist_ok=True)
    state_path = out / 'state.json'
    state = json.loads(state_path.read_text()) if state_path.exists() else {
        'started': datetime.now(timezone.utc).isoformat(), 'baseline_key_usage_usd': key_usage(),
        'budget_usd': args.budget_usd, 'models': {m: MODELS[m] for m in args.models or DEFAULT_MODELS},
        'tasks': args.tasks or TASKS, 'rounds_started': 0, 'aborted': [],
        'settings': {**SETTINGS, **({'reasoning_effort': args.reasoning_effort} if args.reasoning_effort else {}),
                     **({'max_output_tokens': args.max_output_tokens} if args.max_output_tokens else {}),
                     **({'request_timeout_seconds': args.request_timeout} if args.request_timeout else {})}}
    if state_path.exists() and any((args.reasoning_effort and args.reasoning_effort != state['settings']['reasoning_effort'],
                                    args.max_output_tokens and args.max_output_tokens != state['settings']['max_output_tokens'],
                                    args.request_timeout and args.request_timeout != state['settings']['request_timeout_seconds'])):
        parser.error('This output directory was started with different settings; use a new --output')
    added = [m for m in args.models or [] if m not in state['models']] + [t for t in args.tasks or [] if t not in state['tasks']]
    state['models'].update({m: MODELS[m] for m in args.models or [] if m not in state['models']})
    state['tasks'] += [t for t in args.tasks or [] if t not in state['tasks']]
    if added:
        log(f'added to the stored selection: {added}')
    models, tasks = list(state['models']), state['tasks']
    if NATIVE_TOOLS & set(models):
        state['native_tools'] = sorted(NATIVE_TOOLS & set(models))
    state['budget_usd'] = args.budget_usd
    save = lambda: state_path.write_text(json.dumps(state, indent=2) + '\n')
    save()
    spent = lambda: key_usage() - state['baseline_key_usage_usd']

    def finished(model, task, rnd):
        return read_episode(episode_dir(out, model, task, rnd)) is not None or f'{model}|{task}|{rnd}' in state['aborted']

    def measured_per_model():
        costs = {m: [] for m in models}
        for m in models:
            for p in (out / 'episodes' / m).glob('*/*/*/result.json'):
                costs[m].append(episode_cost(json.loads(p.read_text())))
        return costs

    rnd = 1
    while rnd <= args.max_rounds:
        pending = [(m, t) for t in tasks for m in models if not finished(m, t, rnd)]
        if pending and rnd > state['rounds_started']:
            costs = measured_per_model()
            if all(costs.values()):
                projected = sum(sum(c) / len(c) * len(tasks) for c in costs.values())
                now = spent()
                log(f'round {rnd}: spent ${now:.2f}, projected round cost ${projected:.2f} (x{args.projection_margin})')
                if now + projected * args.projection_margin > args.budget_usd:
                    log(f'stopping before round {rnd}: would exceed ${args.budget_usd:.0f} cap'); break
            state['rounds_started'] = rnd; save()
        # Long legacy episodes first so they do not trail the round.
        pending.sort(key=lambda mt: (mt[1] not in LEGACY, TASKS.index(mt[1])))
        running = {}
        halted = False
        last_check = 0.0
        while pending or running:
            for key, (proc, started, handle) in list(running.items()):
                if proc.poll() is not None or time.monotonic() - started > args.episode_wall_hours * 3600:
                    if proc.poll() is None:
                        proc.terminate(); proc.wait(); state['aborted'].append(f'{key[0]}|{key[1]}|{rnd}:wall_timeout'); save()
                    handle.close(); del running[key]
                    r = read_episode(episode_dir(out, *key, rnd))
                    reward = None if not r else (r.get('result') or {}).get('reward')
                    log(f'done r{rnd} {key[0]:16} {key[1]} reward={reward} cost=${episode_cost(r) if r else 0:.2f}')
            if time.monotonic() - last_check > 30:
                last_check = time.monotonic(); now = spent()
                if now >= args.budget_usd - 2:
                    log(f'HARD STOP: key spend ${now:.2f} reached cap'); halted = True
                    for key, (proc, _, handle) in running.items():
                        proc.terminate(); proc.wait(); handle.close(); state['aborted'].append(f'{key[0]}|{key[1]}|{rnd}:budget')
                    running.clear(); save(); break
            if pending and len(running) < args.concurrency:
                m, t = pending[0]
                reserved = sum(RESERVE[k[0]] for k in running) + RESERVE[m]
                if spent() + reserved <= args.budget_usd:
                    pending.pop(0)
                    d = episode_dir(out, m, t, rnd); d.mkdir(parents=True, exist_ok=True)
                    handle = (d / 'runner.log').open('w')
                    proc = subprocess.Popen(command(m, t, d, state['settings']), cwd=ROOT, stdout=handle, stderr=subprocess.STDOUT)
                    running[(m, t)] = (proc, time.monotonic(), handle)
                    log(f'start r{rnd} {m:16} {t} (running {len(running)}, pending {len(pending)})')
                    continue
            time.sleep(5)
        if halted:
            break
        rnd += 1
    state['finished'] = datetime.now(timezone.utc).isoformat(); state['final_key_spend_usd'] = spent(); save()
    log(f'complete: key spend ${state["final_key_spend_usd"]:.2f}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
