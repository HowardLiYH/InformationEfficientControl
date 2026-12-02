#!/usr/bin/env python3
"""One-worker CPU accounting wrapper; reserves budget before any scientific imports."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import resource
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'results/ApplicationBridge'
LEDGER = OUT / 'runs.jsonl'
LIMIT = 1800.0
RESERVATION = 182.0  # 180-second soft / 181-second hard child limit plus slack.


def append(row):
    with LEDGER.open('a') as f:
        f.write(json.dumps(row, sort_keys=True) + '\n')
        f.flush()
        os.fsync(f.fileno())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--label', required=True)
    parser.add_argument('--worker', choices=['audit_application_bridge.py'], default='audit_application_bridge.py')
    args = parser.parse_args()
    if not args.label.replace('-', '').replace('_', '').isalnum():
        raise SystemExit('Use an alphanumeric run label.')
    OUT.mkdir(parents=True, exist_ok=True)
    rows = [json.loads(s) for s in LEDGER.read_text().splitlines()] if LEDGER.exists() else []
    starts = {r['run']: r for r in rows if r['event'] == 'reserved'}
    finishes = {r['run']: r for r in rows if r['event'] == 'finished'}
    if set(starts) != set(finishes):
        raise SystemExit('Unresolved reservation: investigate before any further scientific run.')
    used = sum(r['scientific_cpu_seconds'] for r in finishes.values())
    if used + RESERVATION > LIMIT:
        raise SystemExit('Insufficient remaining scientific CPU allowance for this reservation.')
    run = f'{len(starts)+1:02d}-{args.label}'
    run_dir = OUT / run
    run_dir.mkdir(exist_ok=False)
    sources = [ROOT/'research/ApplicationBridge/BASELINE_CONTRACT.md'] + sorted((ROOT/'references/ApplicationBridge').rglob('*')) + sorted((ROOT/'scripts').glob('*application_bridge*.py'))
    sources = [p for p in sources if p.is_file() and '__pycache__' not in str(p)]
    (run_dir/'source_manifest.json').write_text(json.dumps([{'path':str(p.relative_to(ROOT)), 'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sources],indent=2)+'\n')
    env = dict(os.environ)
    for key in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
                'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS', 'BLIS_NUM_THREADS'):
        env[key] = '1'
    env['PYTHONPATH'] = str(ROOT / 'src')
    env['IEC_AB_RUN_DIR'] = str(run_dir)
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    env['CUDA_VISIBLE_DEVICES'] = ''
    env['PYTEST_DISABLE_PLUGIN_AUTOLOAD'] = '1'
    env['PYTHONHASHSEED'] = '0'
    interpreter = '/opt/anaconda3/bin/python3'
    command = [interpreter, str(ROOT / 'scripts' / args.worker)]
    append({'event': 'reserved', 'run': run, 'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'reserved_cpu_seconds': RESERVATION, 'previous_cpu_seconds': used,
            'ceiling_cpu_seconds': LIMIT, 'workers': 1, 'numerical_threads': 1,
            'command': [interpreter, 'scripts/'+args.worker]})
    def child_limit():
        resource.setrlimit(resource.RLIMIT_CPU, (180, 181))
    start = resource.getrusage(resource.RUSAGE_CHILDREN)
    wall = time.monotonic()
    with (run_dir / 'stdout.txt').open('w') as out, (run_dir / 'stderr.txt').open('w') as err:
        try:
            result = subprocess.run(command, cwd=ROOT, env=env, stdout=out, stderr=err,
                                    preexec_fn=child_limit, timeout=300)
            code, outcome = result.returncode, 'exited'
        except subprocess.TimeoutExpired:
            code, outcome = 124, 'wall_timeout'
    end = resource.getrusage(resource.RUSAGE_CHILDREN)
    cpu = end.ru_utime + end.ru_stime - start.ru_utime - start.ru_stime
    row = {'event': 'finished', 'run': run, 'exit_code': code, 'outcome': outcome,
           'scientific_cpu_seconds': cpu, 'cumulative_cpu_seconds': used + cpu,
           'wall_seconds': time.monotonic() - wall,
           'accounting': 'OS RUSAGE_CHILDREN user+system, includes imports, tests, failed work and solvers'}
    append(row)
    print(json.dumps(row, indent=2))
    print((run_dir / 'stdout.txt').read_text())
    if code:
        print((run_dir / 'stderr.txt').read_text(), file=sys.stderr)
    return code


if __name__ == '__main__':
    raise SystemExit(main())
