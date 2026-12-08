"""Record read-only input hashes and exact validator invocations."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'derived/gem_comparison'


def hashes():
    paths = [p for folder in ('raw', 'db', 'derived') for p in (ROOT / folder).rglob('*')
             if p.is_file() and OUT not in p.parents and not p.name.endswith(('.sqlite-wal', '.sqlite-shm'))]
    paths += [ROOT / name for name in ('snapshot_manifest.json', 'detail_snapshot_manifest.json')]
    return {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(paths)}


def runtime_sidecars():
    return {p.relative_to(ROOT).as_posix(): {'sha256': hashlib.sha256(p.read_bytes()).hexdigest(),
                                           'bytes': p.stat().st_size}
            for p in sorted((ROOT / 'db').glob('*.sqlite-*')) if p.is_file()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('phase', choices=('before', 'after'))
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    target = OUT / f'audit_{args.phase}.json'
    if args.phase == 'before' and target.exists():
        raise SystemExit('Refusing to overwrite original before hashes')
    initial = hashes()
    sidecars_before = runtime_sidecars()
    runs = []
    for script in ('validate_snapshot.py', 'validate_v0_2.py', 'validate_gems.py'):
        command = [sys.executable, '-X', 'utf8', f'scripts/{script}']
        result = subprocess.run(command, cwd=ROOT, capture_output=True,
                                env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
        runs.append({'command': command, 'exit_code': result.returncode,
                     'stdout': result.stdout.decode('utf-8'), 'stderr': result.stderr.decode('utf-8')})
    final = hashes()
    report = {'python': sys.executable, 'python_version': sys.version, 'phase': args.phase,
              'sqlite_runtime_sidecars_before': sidecars_before, 'sqlite_runtime_sidecars_after': runtime_sidecars(),
              'sidecar_policy': 'WAL/SHM runtime files logged separately; original SQLite and all input files remain hash-protected',
              'hashes': initial, 'validator_runs': runs, 'unchanged_during_validation': initial == final}
    if args.phase == 'after':
        before = json.loads((OUT / 'audit_before.json').read_text(encoding='utf-8'))['hashes']
        report['unchanged_since_before'] = before == final
    target.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    for r in runs:
        print(r['command'][-1], 'exit', r['exit_code'])
    print('protected files:', len(initial), 'unchanged:', initial == final)
    if any(r['exit_code'] for r in runs) or initial != final or not report.get('unchanged_since_before', True):
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
