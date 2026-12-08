#!/usr/bin/env python3
"""Validate reproducibility, DB projection, source integrity and parser edge cases."""
import json
import sqlite3
from collections import Counter
from normalize_gems import ROOT, OUT, PopupParser, build, language, raw_hashes


def main():
    parser = PopupParser()
    parser.feed('<div class="GemPopup"><div class="property">피해 <span>10</span>%<br>Fire damage</div></div>'
                '<div class="GemPopup"><div>두 번째</div><div>두 번째</div></div>')
    assert [[r['text'] for r in v] for v in parser.variants] == [['피해 10%', 'Fire damage'], ['두 번째', '두 번째']]
    assert [language(s) for s in ('피해', 'Damage', '피해 Damage', '10%')] == ['ko', 'en', 'mixed', 'und']
    actual = json.loads(OUT.read_text(encoding='utf-8'))
    linked = {r['row_id'] for r in actual['refs']}
    missing = [r['row_id'] for r in actual['rows'] if r['row_id'] not in linked]
    print('unlinked index rows:', len(missing))
    if missing:
        print(f'FAIL - {len(missing)} unlinked source row(s)')
        # Escape identifiers too: future source IDs may contain non-ASCII text.
        print('missing row IDs:', json.dumps(missing, ensure_ascii=True))
        return 1
    assert actual == build(), 'Derived projection differs from sources'
    report = json.loads((ROOT / 'derived/gem_normalization_report.json').read_text(encoding='utf-8'))
    assert raw_hashes() == report['raw_sha256'], 'Raw files changed'
    con = sqlite3.connect(ROOT / 'db/poe2_0_5_5_reference.sqlite')
    assert con.execute('PRAGMA integrity_check').fetchall() == [('ok',)]
    assert not con.execute('PRAGMA foreign_key_check').fetchall()
    for table in ('rows', 'variants', 'lines', 'refs'):
        expected = [tuple(json.dumps(v, ensure_ascii=False) if isinstance(v, dict) else v for v in r.values()) for r in actual[table]]
        assert Counter(con.execute(f'SELECT * FROM gem_{table}').fetchall()) == Counter(expected), table
        print(f'{table}: {len(expected)} PASS')
    print('line languages:', dict(Counter(r['language'] for r in actual['lines'])))
    print(f'raw files: {len(report["raw_sha256"])} unchanged PASS')
    print('PASS - normalization; does not establish semantic patch completeness')
    con.close()
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
