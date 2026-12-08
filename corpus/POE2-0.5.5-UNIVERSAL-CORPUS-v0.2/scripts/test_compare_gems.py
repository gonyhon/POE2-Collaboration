"""Real-data coverage/provenance plus isolated, deliberately damaged fixtures."""
from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from compare_gems import ROOT, AUX, PRIMARY, FIELDS, compare_number, compare_text, compare_quality_text, produce


def put(root, path, value):
    dest = root / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(value, ensure_ascii=False), encoding='utf-8')


def fixture(root):
    put(root, 'snapshot_manifest.json', {'records': []})
    put(root, 'detail_snapshot_manifest.json', {'target': '0.5.5'})
    put(root, 'raw/gemling_table/gem_catalog.json', {'version': '0.5'})
    row = {'id': 'External/Alpha', 'name': 'Alpha', 'poe2db_url': 'https://poe2db.tw/us/Alpha',
           'description': 'Supports attacks.', 'explicits': ['20 % more Damage'], 'tags': {'support': True}}
    for dataset in PRIMARY:
        put(root, f'raw/gemling_table/{dataset}.json', [row] if dataset == 'support_gems' else [])
    for dataset, wrapper in AUX.items():
        data = {wrapper: [] if dataset == 'gemling_quality' else {}, 'version': '0.5'}
        if dataset == 'skill_dps':
            data['excluded'] = {}
        if dataset == 'poe2db_supportedby':
            data['errors'] = []
        if dataset.startswith('support_compatibility'):
            data['by_support'] = {}
        if dataset == 'gemling_quality':
            data[wrapper] = [{'name': 'Alpha', 'generic_quality_mod': '10% increased Damage',
                              'gemling_effect': '20% more Damage'}]
        put(root, f'raw/gemling_table/{dataset}.json', data)
    source = {'slug': 'Alpha', 'href': '/kr/Alpha', 'name_ko': 'Alpha', 'tags': []}
    put(root, 'derived/index.json', [source])
    v = {'variant_id': 'kr:0', 'position': 0, 'source_url': 'https://cdn.poe2db.tw/cache2/kr/alpha',
         'source_path': 'raw/popup.html', 'source_sha256': 'fixture'}
    (root / 'raw/popup.html').write_text('<div>fixture</div>', encoding='utf-8')
    lines = [{'variant_id': v['variant_id'], 'line_index': i, 'text': text, 'language': 'en', 'kind': kind}
             for i, (text, kind) in enumerate([('Alpha', 'itemName'), ('Supports attacks.', 'secDescrText'),
                                               ('20% more Damage', 'explicitMod'), ('10% increased Damage', 'qualityMod'),
                                               ('20% more Damage', 'secondaryQualityMod')])]
    normalized = {'rows': [{'row_id': 'support_gems:0', 'dataset': 'support_gems', 'source_row': 0,
                            'source_path': 'derived/index.json', 'slug_key': 'alpha', 'name': 'Alpha',
                            'language': 'en', 'source_record': source}], 'variants': [v], 'lines': lines,
                  'refs': [{'row_id': 'support_gems:0', 'variant_id': 'kr:0'}]}
    put(root, 'derived/gems_normalized.json', normalized)
    return normalized, row


class ComparisonTests(unittest.TestCase):
    def test_numeric_context(self):
        value = {'value': 20, 'unit': '%', 'gem_level': 20, 'range': [20, 20], 'condition': 'unconditional',
                 'operator': 'more', 'role': 'base', 'quality': 0, 'stat': 'damage'}
        self.assertEqual(compare_number(value, value), 'equal_in_compared_field')
        self.assertEqual(compare_number(value, dict(value, value=21)), 'effect_numeric_difference')
        for field, other in [('unit', 'seconds'), ('gem_level', 1), ('range', [1, 20]),
                             ('operator', 'increased'), ('role', 'added'), ('condition', 'on block'), ('quality', 20)]:
            self.assertEqual(compare_number(value, dict(value, **{field: other})), 'not_comparable')
        self.assertEqual(compare_number(value, {'value': 20}), 'not_comparable')
        self.assertEqual(compare_number(None, None), 'not_comparable')

    def test_missing_and_unparsed_text(self):
        for a, b in [('', ''), (None, None), ('Damage 20%', 'Damage ???'), ('20% more', '20% increased'), ('피해', 'Damage')]:
            self.assertEqual(compare_text(a, b)[0], 'not_comparable')
        self.assertEqual(compare_quality_text('bell hit limit [0,10]', 'bell hit limit [0,10]')[0], 'not_comparable')

    def test_isolated_normal_language_variant_quality_and_ambiguity(self):
        with tempfile.TemporaryDirectory(prefix='gem-comparison-test-') as tmp:
            root = Path(tmp)
            data, row = fixture(root)
            result, _ = produce(root)
            self.assertEqual(result['mappings'][0]['status'], 'confirmed')
            quality = {c['field']: c for c in result['comparisons'] if c['field'].startswith('quality_')}
            self.assertEqual(quality['quality_general']['right'][0]['value'], '10% increased Damage')
            self.assertEqual(quality['quality_gemling']['right'][0]['value'], '20% more Damage')
            self.assertNotEqual(quality['quality_general']['left'][0]['pointer'], quality['quality_gemling']['left'][0]['pointer'])
            # Add English representation: no new source row, slug bucket or baseline identity.
            english = dict(data['variants'][0], variant_id='en:0', source_url='https://cdn.poe2db.tw/cache2/us/alpha')
            data['variants'].append(english)
            data['refs'].append({'row_id': 'support_gems:0', 'variant_id': 'en:0'})
            data['lines'] += [dict(x, variant_id='en:0') for x in list(data['lines'])]
            put(root, 'derived/gems_normalized.json', data)
            bilingual, _ = produce(root)
            self.assertEqual(len(bilingual['mappings']), 1)
            self.assertEqual(len(bilingual['baseline_ledger']), 1)
            self.assertEqual(bilingual['mappings'][0]['status'], 'confirmed')
            # Same name but different ID cannot be merged; 2:1 stays uncertain.
            put(root, 'raw/gemling_table/support_gems.json', [row, dict(row, id='External/AlphaVariant')])
            ambiguous, _ = produce(root)
            self.assertEqual(ambiguous['mappings'][0]['status'], 'uncertain')
            self.assertEqual(ambiguous['mappings'][0]['relation_baseline_to_source_rows'], '2:1')
            # A second Korean variant also prevents confirmation.
            put(root, 'raw/gemling_table/support_gems.json', [row])
            data['variants'].append(dict(data['variants'][0], variant_id='kr:1'))
            data['refs'].append({'row_id': 'support_gems:0', 'variant_id': 'kr:1'})
            put(root, 'derived/gems_normalized.json', data)
            variants, _ = produce(root)
            self.assertEqual(variants['mappings'][0]['status'], 'uncertain')
            self.assertEqual(variants['mappings'][0]['variant_warning'], 'different_skill_variants')

    def test_isolated_missing_counterpart_and_lines(self):
        with tempfile.TemporaryDirectory(prefix='gem-comparison-missing-') as tmp:
            root = Path(tmp)
            data, _ = fixture(root)
            data['lines'][1]['text'] = 'Supports spells instead of attacks.'
            data['lines'][2]['text'] = '21% more Damage'
            put(root, 'derived/gems_normalized.json', data)
            changed, _ = produce(root)
            self.assertTrue(all(c['verdict'] == 'not_comparable' for c in changed['comparisons']
                                if c['field'] in ('description', 'explicit_effects')))
            data['lines'] = []
            put(root, 'derived/gems_normalized.json', data)
            result, _ = produce(root)
            self.assertTrue(all(c['verdict'] == 'not_comparable' for c in result['comparisons']))
            put(root, 'raw/gemling_table/support_gems.json', [])
            result, _ = produce(root)
            self.assertEqual(result['mappings'][0]['status'], 'unmatched')
            self.assertTrue(all(c['verdict'] == 'not_comparable' for c in result['comparisons']))

    def test_real_coverage_provenance_and_determinism(self):
        first, issues = produce(ROOT)
        second, issues2 = produce(ROOT)
        self.assertEqual(first, second)
        self.assertEqual(issues, issues2)
        n = json.loads((ROOT / 'derived/gems_normalized.json').read_text(encoding='utf-8'))
        accounted = [r['row_id'] for g in first['live_groups'] for r in g['rows']]
        self.assertEqual(Counter(accounted), Counter(r['row_id'] for r in n['rows']))
        expected = [f'{d}:{i}' for d in PRIMARY for i, _ in enumerate(json.loads((ROOT / f'raw/gemling_table/{d}.json').read_text(encoding='utf-8')))]
        self.assertEqual(Counter(expected), Counter(r['row_id'] for b in first['baseline_ledger'] for r in b['occurrences']))
        self.assertEqual({v['variant_id'] for g in first['live_groups'] for v in g['popups']}, {v['variant_id'] for v in n['variants']})
        self.assertEqual({c['field'] for c in first['comparisons']}, set(FIELDS))
        expected_aux = []
        for dataset, wrapper in list(AUX.items()) + [('skill_dps', 'excluded'), ('poe2db_supportedby', 'errors'),
                                                    ('support_compatibility', 'by_support'), ('support_compatibility_pob', 'by_support')]:
            data = json.loads((ROOT / f'raw/gemling_table/{dataset}.json').read_text(encoding='utf-8'))[wrapper]
            expected_aux.extend((dataset, wrapper, str(i)) for i in (range(len(data)) if isinstance(data, list) else data))
        actual_aux = [(a['dataset'], a['pointer'].split('/')[1], a['pointer'].split('/')[2].replace('~1', '/').replace('~0', '~'))
                      for a in first['auxiliary_ledger']]
        self.assertEqual(Counter(expected_aux), Counter(actual_aux))
        self.assertTrue(all(b['status'] in ('confirmed', 'uncertain', 'unmatched') for b in first['baseline_ledger']))
        cache = {}
        for c in first['comparisons']:
            for ev in c['left'] + c['right']:
                if ev['path'] not in cache:
                    cache[ev['path']] = json.loads((ROOT / ev['path']).read_text(encoding='utf-8'))
                value = cache[ev['path']]
                for part in ev['pointer'].split('/')[1:]:
                    part = part.replace('~1', '/').replace('~0', '~')
                    value = value[int(part)] if isinstance(value, list) else value[part]
                self.assertEqual(value, ev['value'], (ev['path'], ev['pointer']))


if __name__ == '__main__':
    unittest.main(verbosity=2)
