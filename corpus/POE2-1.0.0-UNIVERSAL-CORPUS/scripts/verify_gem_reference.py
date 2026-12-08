"""Run real CLI examples/tests/legacy validators and record protected hashes."""
import json
import os
import subprocess
import sys
from gem_reference import ROOT, OUTPUT, EXAMPLES, protected, load


def main():
    runs = []
    def run(args):
        cmd = [sys.executable, '-X', 'utf8', *args]
        p = subprocess.run(cmd, cwd=ROOT, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'), capture_output=True)
        runs.append({'command': cmd, 'exit_code': p.returncode, 'stdout': p.stdout.decode('utf-8'), 'stderr': p.stderr.decode('utf-8')})
        print(args[0], 'exit', p.returncode, flush=True)
    run(['scripts/gem_reference.py', '--build'])
    run(['scripts/test_gem_reference.py'])
    for slug, reason in EXAMPLES:
        run(['scripts/search_corpus.py', slug, '--gems', '--output', f'derived/gem_reference/query_{slug}.md'])
    run(['scripts/search_corpus.py', '뼈 박살', '--gems', '--json', '--baseline', '--output', 'derived/gem_reference/query_baseline_separate.json'])
    run(['scripts/search_corpus.py', 'Spark', '--dataset', 'skill_gems', '--limit', '1'])
    for script in ('validate_snapshot.py', 'validate_v0_2.py', 'validate_gems.py'):
        run(['scripts/' + script])
    before = load(OUTPUT / 'protected_before.json')
    after = protected()
    report = {'python': sys.executable, 'runs': runs, 'protected_count': len(before),
              'protected_unchanged': before == after, 'after_sha256': after}
    (OUTPUT / 'verification.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    print('protected unchanged:', before == after)
    return int(any(r['exit_code'] for r in runs) or before != after)


if __name__ == '__main__':
    raise SystemExit(main())
