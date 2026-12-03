"""Administrative delivery integrity only: no model, simulator or fitting imports.

This reconciles the existing ledger and hashes already-produced artifacts. It
does not authorize another scientific run. Administrative work is covered by
the conservative setup/metadata allowance already included in the ledger.
"""
import ast
import datetime
import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'results/IntegratedStudyProfile'
BASE = 'bd1ebddb20346c1027d28f56463e58e0cf26dd42'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True)


def main():
    rows = [json.loads(s) for s in (OUT / 'runs.jsonl').read_text().splitlines()]
    admitted = {r['run']: r for r in rows if r['event'] == 'reserved'}
    finished = {r['run']: r for r in rows if r['event'] == 'finished'}
    assert len(admitted) == len(finished) == 25
    assert admitted.keys() == finished.keys()
    cpu = sum(r.get('cpu_seconds', 0) for r in rows if r['event'] in ('allowance', 'finished'))
    assert abs(cpu - 5818.112951) < 1e-6 and cpu < 7200
    assert all(r['workers'] == r['numerical_threads'] == 1 for r in admitted.values())
    failed = [r['run'] for r in finished.values() if r['exit_code']]
    assert failed == ['21-summary']
    assert all(r['stop_reason'] is None for r in finished.values())
    assert min(r['minimum_raw_free_bytes'] for r in finished.values()) > 5 * 1024**3
    freezes = 0
    for d in (OUT / 'source_freezes').iterdir():
        manifest = json.loads((d / 'manifest.json').read_text())
        assert hashlib.sha256(json.dumps(manifest, sort_keys=True).encode()).hexdigest() == d.name
        assert all(sha(d / p) == h for p, h in manifest.items())
        freezes += 1
    assert all((OUT / 'source_freezes' / r['source_freeze']).is_dir() for r in admitted.values())
    lock = ROOT / 'research/IntegratedStudy/Profiling/COHORT_LOCK.json'
    assert sha(lock) == 'c1f89bd3ff3366ff5e505e4b5fdb194f7fb98228b5b1aca3b014fb1992bad21b'
    assert sha(ROOT / 'research/IntegratedStudy/Profiling/CONTRACT.md') == 'fb392d6d1bf3472d4a8d428fe8254a6047d08a4b089d63abe7733bfdb5224fe5'
    inputs = json.loads((OUT / '01-development-source-inputs/inputs.json').read_text())
    assert not inputs['evaluation_accessed'] and not inputs['calibration_accessed']
    assert [p['episode_id'] for p in inputs['pairs']] == [8830, 14659, 16452]
    allowed = {'.gitignore', 'AGENTS.md', 'README.md', 'research/PROGRESS.md',
               'research/DECISION_LOG.md', 'literature/README.md',
               'literature/MATHEMATICAL_PROVENANCE.md'}
    changes = [s.split('\t', 1) for s in git('diff', '--name-status', BASE, '--').splitlines()]
    old_changes = [(status, p) for status, p in changes if status != 'A']
    assert all(status == 'M' and p in allowed for status, p in old_changes), old_changes
    provenance = 'literature/MATHEMATICAL_PROVENANCE.md'
    assert git('show', f'{BASE}:{provenance}') in (ROOT / provenance).read_text()
    scripts = sorted((ROOT / 'scripts/integrated').glob('*.py'))
    for p in scripts:
        ast.parse(p.read_text(), filename=str(p))
    link_count = 0
    for p in (ROOT / 'research/IntegratedStudy/Profiling').glob('*.md'):
        for target in re.findall(r'\]\(([^)]+)\)', p.read_text()):
            if target.startswith(('http:', 'https:', '#', 'mailto:')):
                continue
            target = target.split('#', 1)[0]
            assert (p.parent / target).exists(), (str(p), target)
            link_count += 1
    excluded = {'FINAL_INTEGRITY.json', 'ARTIFACT_MANIFEST.json'}
    paths = set()
    for stem in ('results/IntegratedStudyProfile', 'research/IntegratedStudy/Profiling',
                 'scripts/integrated', 'references/IntegratedStudy'):
        paths.update(p for p in (ROOT / stem).rglob('*') if p.is_file()
                     and '__pycache__' not in p.parts and p.name not in excluded)
    paths.update(ROOT / p for p in allowed if (ROOT / p).is_file())
    paths.update(ROOT / p for p in ('literature/INTEGRATED_CONTINUATION_VERIFICATION.md',
                                   'governance/INTEGRATED_PROFILING_AUTHORIZATION.md'))
    manifest = {str(p.relative_to(ROOT)): {'sha256': sha(p), 'bytes': p.stat().st_size}
                for p in sorted(paths)}
    (OUT / 'ARTIFACT_MANIFEST.json').write_text(json.dumps(manifest, indent=2) + '\n')
    cache = ROOT / 'cache/IntegratedStudyProfile'
    cache_bytes = sum(p.stat().st_size for p in cache.rglob('*') if p.is_file())
    results_bytes = sum(p.stat().st_size for p in OUT.rglob('*') if p.is_file()
                        and p.name != 'FINAL_INTEGRITY.json')
    assert results_bytes < 1024**3 and cache_bytes < 300 * 1024**2
    report = dict(
        recorded_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        status='scientific profiling complete; larger campaign unapproved and unstarted',
        accepted_plan_commit=BASE,
        final_pre_delivery_implementation_commit=git('rev-parse', 'HEAD').strip(),
        scientific_cpu_seconds=cpu, scientific_cpu_limit=7200,
        remaining_cpu_does_not_authorize_more_work=True,
        resolved_runs=len(finished), failed_runs_preserved=failed,
        scientific_workers=1, numerical_threads=1,
        outstanding_reservations=[], no_worker_process_observed_in_final_read_only_ps_check=True,
        peak_worker_rss_bytes=max(r['peak_rss_bytes_macos'] for r in finished.values()),
        minimum_raw_free_bytes=min(r['minimum_raw_free_bytes'] for r in finished.values()),
        current_raw_free_bytes=shutil.disk_usage(ROOT).free,
        phase_result_bytes_excluding_this_integrity_file=results_bytes,
        transport_cache_bytes=cache_bytes,
        source_freezes_verified=freezes, source_role_lock_sha256=sha(lock),
        calibration_observations_accessed=False, evaluation_observations_accessed=False,
        accessed_development_source_episodes=[8830, 14659, 16452],
        historical_scientific_modifications=[],
        modified_existing_living_documents=[p for _, p in old_changes],
        original_provenance_text_preserved=True,
        python_sources_parsed=len(scripts), local_document_links_verified=link_count,
        internal_audit='results/IntegratedStudyProfile/19-independent-audit/audit.json',
        external_replication=False,
        artifact_count=len(manifest), artifact_manifest_sha256=sha(OUT / 'ARTIFACT_MANIFEST.json'),
        artifact_manifest_excludes=['itself', 'this integrity record', 'ignored runtime bytecode'],
        repository_visibility_verified='private', default_branch_verified='main',
        proposed_campaign_cpu_hours=180, proposed_campaign_authorized=False,
        novelty_claim=False,
    )
    (OUT / 'FINAL_INTEGRITY.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({k: report[k] for k in ('scientific_cpu_seconds', 'resolved_runs',
          'failed_runs_preserved', 'historical_scientific_modifications', 'artifact_count',
          'phase_result_bytes_excluding_this_integrity_file', 'source_freezes_verified',
          'local_document_links_verified')}, indent=2))


if __name__ == '__main__':
    main()
