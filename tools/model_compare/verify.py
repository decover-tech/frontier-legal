"""Replay every saved episode of a model_compare run offline (no API calls) and check that
each recorded observation and the final reward reproduce exactly."""
import argparse, json
from pathlib import Path

from tools.rlvr.environment import ROOT
from tools.litigation_tasks.run import replay as replay_litigation
from tools.chronology_rlvr.environment import ChronologyEnvironment
from tools.preservation_rlvr.environment import PreservationEnvironment
from .run import LEGACY, selection

LEGACY_ENV = {'CTH-LIT-09': PreservationEnvironment, 'CTH-LIT-10': ChronologyEnvironment}


def replay_legacy(task, run_dir):
    env = LEGACY_ENV[task](); env.reset()
    result = json.loads((run_dir / 'result.json').read_text())['result']
    transitions = 0; actual = None
    for line in (run_dir / 'trajectory.jsonl').read_text().splitlines():
        record = json.loads(line); expected = record.get('environment')
        if expected is None:
            continue
        actual = env._finish('EPISODE_OUTPUT_TOKEN_LIMIT') if expected.get('failure_codes') == ['EPISODE_OUTPUT_TOKEN_LIMIT'] else env.step(record['completion'])
        transitions += 1
        if actual != expected:
            raise ValueError(f'diverged at transition {transitions}')
    if actual != result:
        raise ValueError('final result changed')
    return transitions


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'output/model_compare/2026-12')
    parser.add_argument('--publish', type=Path, default=ROOT / 'benchmark/model_compare/2026-12')
    args = parser.parse_args(argv)
    ok, failures, transitions, skipped = 0, [], 0, []
    models, tasks = selection(args.output)
    for model in models:
        for task in tasks:
            for result_path in sorted((args.output / 'episodes' / model / task).glob('run*/*/result.json')):
                run_dir = result_path.parent
                saved = json.loads(result_path.read_text())
                if saved.get('request_error') or (saved.get('result') or {}).get('status') == 'request_error':
                    skipped.append(str(run_dir.relative_to(args.output)))  # provider error: unscored, no reward to check
                    continue
                try:
                    if task in LEGACY:
                        transitions += replay_legacy(task, run_dir)
                    else:
                        transitions += replay_litigation(json.loads((run_dir / 'trajectory.json').read_text()))['matched_transitions']
                    ok += 1
                except Exception as exc:  # report, do not stop
                    failures.append({'episode': str(run_dir.relative_to(args.output)), 'error': f'{type(exc).__name__}: {exc}'})
    report = {'replayed_episodes': ok, 'failed_episodes': len(failures), 'replayed_transitions': transitions,
              'api_calls': 0, 'failures': failures,
              **({'skipped_unscored_provider_errors': skipped} if skipped else {})}
    (args.publish / 'replay_verification.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({k: (len(v) if isinstance(v, list) else v) for k, v in report.items() if k != 'failures'}), failures[:5])
    return 1 if failures else 0


if __name__ == '__main__':
    raise SystemExit(main())
