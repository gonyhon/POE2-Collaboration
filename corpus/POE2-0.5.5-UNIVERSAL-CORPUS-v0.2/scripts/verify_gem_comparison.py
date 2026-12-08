"""Record tests, byte-identical reruns and final protected-input audit."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'derived/gem_comparison'


def main():
    runs = []

    def run(script, *args):
        cmd = [sys.executable, '-X', 'utf8', 'scripts/' + script, *args]
        result = subprocess.run(cmd, cwd=ROOT, capture_output=True,
                                env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
        runs.append({'command': cmd, 'exit_code': result.returncode,
                     'stdout': result.stdout.decode('utf-8'), 'stderr': result.stderr.decode('utf-8')})
        print(script, 'exit', result.returncode)
        return result.returncode

    codes = [run('test_compare_gems.py'), run('compare_gems.py')]
    files = ('results.json', 'followups.json', 'SUMMARY.md')
    first = {n: hashlib.sha256((OUT / n).read_bytes()).hexdigest() for n in files}
    codes.append(run('compare_gems.py'))
    second = {n: hashlib.sha256((OUT / n).read_bytes()).hexdigest() for n in files}
    codes.append(run('audit_gem_comparison.py', 'after'))
    report = {'python': sys.executable, 'runs': runs, 'first_sha256': first,
              'second_sha256': second, 'byte_identical_rerun': first == second}
    (OUT / 'verification.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    print('byte-identical rerun:', first == second)
    return int(any(codes) or first != second)


if __name__ == '__main__':
    raise SystemExit(main())
