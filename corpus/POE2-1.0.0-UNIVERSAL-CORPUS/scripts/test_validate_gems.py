"""Run the actual validator in an isolated fixture with one unlinked row."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    original = (ROOT / 'derived/gems_normalized.json').read_bytes()
    data = json.loads(original)
    target = data['rows'][0]['row_id']
    data['refs'] = [r for r in data['refs'] if r['row_id'] != target]
    linked = {r['row_id'] for r in data['refs']}
    assert sum(r['row_id'] not in linked for r in data['rows']) == 1
    with tempfile.TemporaryDirectory(prefix='gem-validator-') as tmp:
        fixture = Path(tmp)
        (fixture / 'scripts').mkdir()
        (fixture / 'derived').mkdir()
        for name in ('validate_gems.py', 'normalize_gems.py'):
            shutil.copyfile(ROOT / 'scripts' / name, fixture / 'scripts' / name)
        (fixture / 'derived/gems_normalized.json').write_text(json.dumps(data), encoding='utf-8')
        # Coverage must fail before accessing raw, a database or regeneration.
        for encoding in ('cp949', 'ascii', 'utf-8'):
            env = dict(os.environ, PYTHONIOENCODING=encoding, PYTHONUTF8='0')
            result = subprocess.run([sys.executable, 'scripts/validate_gems.py'], cwd=fixture,
                                    env=env, capture_output=True)
            output = result.stdout.decode(encoding)
            assert result.returncode == 1, (result.returncode, result.stderr)
            assert 'unlinked index rows: 1' in output and 'FAIL - 1 unlinked source row(s)' in output
            assert 'PASS' not in output and not result.stderr, (output, result.stderr)
            print(f'{encoding}: isolated unlinked row FAIL / exit 1 confirmed')
    assert (ROOT / 'derived/gems_normalized.json').read_bytes() == original
    print('PASS - isolated regression test; production data untouched')


if __name__ == '__main__':
    main()
