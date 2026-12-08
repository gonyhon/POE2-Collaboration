"""Recount actual raw occurrences against archived pre-fix and current projections."""
import json
import os
import subprocess
import sys
from gem_reference import ROOT, OUTPUT, Blocks, protected, load


def main():
    dest = OUTPUT / 'fix_audit_20260909'
    runs = []
    for args in (['scripts/test_gem_reference_fixes.py'], ['scripts/verify_gem_reference.py']):
        command = [sys.executable, '-X', 'utf8', *args]
        result = subprocess.run(command, cwd=ROOT, capture_output=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
        runs.append({'command': command, 'exit_code': result.returncode, 'stdout': result.stdout.decode('utf-8'), 'stderr': result.stderr.decode('utf-8')})
        print(args[0], 'exit', result.returncode, flush=True)
    before = load(dest / 'reference_before.json')
    after = load(OUTPUT / 'reference.json')
    occurrences = {k: [] for k in ('restriction', 'attribute', 'multiplier', 'level')}
    for vid, v in after['popups'].items():
        parser = Blocks()
        parser.feed((ROOT / v['source_path']).read_text(encoding='utf-8'))
        for b in parser.output():
            text = b['text']
            kind = None
            if '동일한 유형의 보조 젬' in text or 'multiple Support Gems of the same Category' in text:
                kind = 'restriction'
            elif '보조 요구사항:' in text or 'Support Requirements:' in text:
                kind = 'attribute'
            elif '소모 배율:' in text or 'Cost Multiplier:' in text:
                kind = 'multiplier'
            elif '이 스킬은 스킬이 장착되어 있는 젬의 레벨을 따릅니다' in text or 'This Skill will copy the Level of the Gem it is Socketed in' in text:
                kind = 'level'
            if kind:
                occurrences[kind].append({'variant_id': vid, 'path': v['source_path'], 'source_url': v['source_url'], **b})
    stats = {}
    target = {'restriction': 'application_restrictions', 'attribute': 'requirements', 'multiplier': 'cost_multiplier', 'level': 'level_conditions'}
    for kind, records in occurrences.items():
        stats[kind] = {'raw_blocks': len(records), 'raw_popups': len({r['variant_id'] for r in records}),
                       'after_correct_field': sum(any(b['text'] == r['text'] for b in after['popups'][r['variant_id']]['fields'][target[kind]]) for r in records)}
    stats['restriction']['before_missing'] = sum(not any(b['text'] == r['text'] for b in before['popups'][r['variant_id']]['all_blocks']) for r in occurrences['restriction'])
    stats['attribute']['before_false_absent'] = sum(before['popups'][r['variant_id']]['property_availability']['속성 요구'].startswith('absent') for r in occurrences['attribute'])
    stats['multiplier']['before_fixed_cost_label_absent'] = sum(before['popups'][r['variant_id']]['property_availability']['비용'].startswith('absent') for r in occurrences['multiplier'])
    stats['multiplier']['before_separate_multiplier_field'] = 0
    stats['level']['before_tag_misclassified'] = sum(any(b['text'] == r['text'] for b in before['popups'][r['variant_id']]['fields']['tags']) for r in occurrences['level'])
    unchanged = load(dest / 'protected_before.json') == protected()
    report = {'python': sys.executable, 'runs': runs, 'nested_verification': 'derived/gem_reference/verification.json',
              'stats': stats, 'raw_occurrences': occurrences, 'protected_unchanged': unchanged,
              'protected_count': len(protected()), 'after_sha256': protected()}
    (dest / 'report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(stats, indent=2))
    print('protected unchanged:', unchanged)
    return int(any(r['exit_code'] for r in runs) or not unchanged or any(s['raw_blocks'] != s['after_correct_field'] for s in stats.values()))


if __name__ == '__main__':
    raise SystemExit(main())
