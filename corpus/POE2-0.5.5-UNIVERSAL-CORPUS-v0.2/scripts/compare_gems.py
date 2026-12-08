"""Conservative offline snapshot comparison; writes only a separate result directory.

No name-only identity confirmation, no translation inference, no patch attribution.
Run with Python 3 (standard library only).
"""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import unicodedata
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
PRIMARY = ('skill_gems', 'spirit_gems', 'meta_gems', 'support_gems')
AUX = {'skill_dps': 'skills', 'support_dps': 'supports', 'gemling_quality': 'skills',
       'poe2db_supportedby': 'skills', 'support_compatibility': 'by_skill',
       'support_compatibility_pob': 'by_skill', 'weapon_skills': 'skills'}
FIELDS = ('description', 'tags', 'skill_types', 'damage', 'cost', 'reservation',
          'required_level', 'attribute_requirements', 'cast_speed', 'attack_speed',
          'cooldown', 'duration', 'quality_general', 'quality_gemling',
          'internal_stats', 'compatibility', 'explicit_effects')


def read(root, path):
    return json.loads((root / path).read_text(encoding='utf-8'))


def pointer(*parts):
    return '/' + '/'.join(str(p).replace('~', '~0').replace('/', '~1') for p in parts)


def key(s):
    # Candidate search only. Never an identity assertion.
    return re.sub(r'[^\w]+', '', unicodedata.normalize('NFC', unquote(s)).casefold())


def url_slug(url):
    return unquote(urlparse(url).path.rstrip('/').split('/')[-1]).casefold()


def text_form(value):
    return re.sub(r'\s+([%.,])', r'\1', ' '.join(value.split()))


def lang(text):
    return 'ko' if re.search('[가-힣]', text) else 'en' if re.search('[A-Za-z]', text) else 'und'


def compare_text(left, right):
    if not left or not right:
        return 'not_comparable', 'missing text; empty is not equal'
    if left == right:
        return 'equal_in_compared_field', 'verbatim text only; not whole-entity equality'
    if text_form(left) == text_form(right):
        return 'presentation_difference', 'whitespace/punctuation spacing only'
    if lang(left) != lang(right):
        return 'not_comparable', 'translation review required; differing language is not an effect change'
    return 'not_comparable', 'different wording; effect semantics and numeric context not established'


def compare_number(left, right):
    """Only accept fully specified context, including operator and value role."""
    context = ('unit', 'gem_level', 'range', 'condition', 'operator', 'role', 'quality', 'stat')
    if not left or not right or left.get('value') is None or right.get('value') is None:
        return 'not_comparable'
    if any(left.get(k) is None or right.get(k) is None for k in context):
        return 'not_comparable'
    if any(left[k] != right[k] for k in context):
        return 'not_comparable'
    return 'equal_in_compared_field' if left['value'] == right['value'] else 'effect_numeric_difference'


def compare_quality_text(left, right):
    # PoE2DB can expose untranslated stat fallbacks, not a parsed quality effect.
    if any(re.search(r'\[-?\d+(?:\.\d+)?,\s*-?\d+(?:\.\d+)?\]', s or '') for s in (left, right)):
        return 'not_comparable', 'untranslated internal-stat fallback; semantic quality parser unsupported'
    return compare_text(left, right)


def decide(candidates, group, baseline):
    if not candidates:
        return 'unmatched', ['no exact URL/name candidate in selected inputs']
    if len(candidates) != 1:
        return 'uncertain', ['multiple baseline identities; authoritative shared ID needed']
    b = baseline[candidates[0]]
    kr = [v for v in group['popups'] if '/kr/' in v['source_url']]
    if len(kr) != 1:
        return 'uncertain', ['zero or multiple Korean popup variants; effect/variant ID needed']
    names = set(group['english_names'])
    explicit = any(url_slug(r['value'].get('poe2db_url', '')) == group['slug']
                   for r in b['occurrences'] if r['value'].get('poe2db_url'))
    name_ok = any(r['value']['name'] in names for r in b['occurrences'])
    support_scope = all(r['dataset'] == 'support_gems' for r in b['occurrences']) and all(
        r['dataset'] in ('support_gems', 'lineage_supports') for r in group['rows'])
    if explicit and name_ok and support_scope:
        return 'confirmed', ['explicit baseline poe2db_url path + exact tooltip English name',
                             'unique baseline ID and Korean popup; compatible Support/Lineage scope',
                             'confirmation is page-level, not all internal effects or translations']
    return 'uncertain', ['name/slug is only a candidate; no shared live internal ID',
                         'need explicit canonical URL bridge and resolved variant/category identity']


def produce(root):
    manifest = read(root, 'snapshot_manifest.json')
    source = {r['path'].replace('\\', '/'): r for r in manifest['records']}
    normalized = read(root, 'derived/gems_normalized.json')
    catalog = read(root, 'raw/gemling_table/gem_catalog.json')

    def evidence(path, ptr, value, version='0.5', url=None):
        s = source.get(path, {})
        return {'path': path, 'pointer': ptr, 'value': value, 'version': version,
                'source_url': url or s.get('url'), 'fetched_at': s.get('fetched_at')}

    baseline = {}
    primary_counts = {}
    for dataset in PRIMARY:
        path = f'raw/gemling_table/{dataset}.json'
        data = read(root, path)
        primary_counts[dataset] = len(data)
        for i, row in enumerate(data):
            # Keep internal item IDs separate even when names/granted effects coincide.
            ident = row['id']
            obj = baseline.setdefault(ident, {'baseline_id': ident, 'occurrences': []})
            obj['occurrences'].append({'row_id': f'{dataset}:{i}', 'dataset': dataset,
                                       **evidence(path, pointer(i), row)})
    aux = {name: read(root, f'raw/gemling_table/{name}.json') for name in AUX}
    name_ids, effect_ids = defaultdict(set), defaultdict(set)
    for ident, b in baseline.items():
        for r in b['occurrences']:
            name_ids[r['value']['name']].add(ident)
            if r['value'].get('grantedEffectId'):
                effect_ids[r['value']['grantedEffectId']].add(ident)
    auxiliaries = []
    by_baseline_aux = defaultdict(list)
    for dataset, wrapper in AUX.items():
        data = aux[dataset][wrapper]
        items = enumerate(data) if isinstance(data, list) else data.items()
        for index, value in items:
            name = value['name'] if isinstance(data, list) else index
            internal = value.get('id') if isinstance(value, dict) else None
            owners = sorted(effect_ids.get(internal, set()) if internal else name_ids.get(name, set()))
            a = {'aux_id': f'{dataset}:{index}', 'dataset': dataset,
                 'attachment_status': 'internal_id' if internal and owners else 'name_candidate' if owners else 'unmatched',
                 'baseline_ids': owners,
                 **evidence(f'raw/gemling_table/{dataset}.json', pointer(wrapper, index), value,
                            aux[dataset].get('version', '0.5'))}
            auxiliaries.append(a)
            for ident in owners:
                by_baseline_aux[ident].append(a)
    # Also account for exclusions, failures, and the reverse compatibility projections.
    for dataset, wrapper in (('skill_dps', 'excluded'), ('poe2db_supportedby', 'errors'),
                             ('support_compatibility', 'by_support'), ('support_compatibility_pob', 'by_support')):
        data = aux[dataset][wrapper]
        for index, value in (enumerate(data) if isinstance(data, list) else data.items()):
            auxiliaries.append({'aux_id': f'{dataset}:{wrapper}:{index}', 'dataset': dataset,
                                'attachment_status': 'source_gap' if wrapper in ('excluded', 'errors') else 'reverse_projection',
                                'baseline_ids': [], **evidence(f'raw/gemling_table/{dataset}.json', pointer(wrapper, index), value)})

    lines = defaultdict(list)
    for i, line in enumerate(normalized['lines']):
        lines[line['variant_id']].append({'normalized_pointer': pointer('lines', i), **line})
    variants = {v['variant_id']: {**v, 'normalized_pointer': pointer('variants', i),
                                'lines': lines[v['variant_id']]} for i, v in enumerate(normalized['variants'])}
    refs = defaultdict(set)
    for r in normalized['refs']:
        refs[r['row_id']].add(r['variant_id'])
    groups = {}
    for i, row in enumerate(normalized['rows']):
        g = groups.setdefault(row['slug_key'], {'slug': row['slug_key'], 'rows': [], 'popup_ids': set()})
        g['rows'].append({**row, 'normalized_pointer': pointer('rows', i)})
        g['popup_ids'].update(refs[row['row_id']])
    # A group is a retrieval bucket, NOT a collapsed game identity.
    for g in groups.values():
        g['popups'] = [variants[v] for v in sorted(g.pop('popup_ids'))]
        g['english_names'] = sorted({line['text'] for v in g['popups'] for line in v['lines']
                                     if line['language'] == 'en' and line['kind'] in ('', 'itemName')})
        g['language_variants_not_counted_as_gems'] = sum('/us/' in v['source_url'] for v in g['popups'])
    search = defaultdict(set)
    for ident, b in baseline.items():
        for r in b['occurrences']:
            search[key(r['value']['name'])].add(ident)
            if r['value'].get('poe2db_url'):
                search[key(url_slug(r['value']['poe2db_url']))].add(ident)
    candidate_map = {}
    for slug, g in groups.items():
        candidate_map[slug] = sorted(set().union(*(search[key(n)] for n in [slug] + g['english_names'])))
    reverse = defaultdict(list)
    for slug, candidates in candidate_map.items():
        for ident in candidates:
            reverse[ident].append(slug)

    def baseline_values(ident, field):
        out = []
        field_keys = {'description': ['description'], 'tags': ['tags', 'tagString'],
                      'skill_types': ['skillTypes', 'skillTypeNames', 'requireSkillTypes', 'excludeSkillTypes', 'addSkillTypes'],
                      'attribute_requirements': ['reqStr', 'reqDex', 'reqInt'], 'explicit_effects': ['explicits']}
        for r in baseline[ident]['occurrences']:
            for k in field_keys.get(field, []):
                if k in r['value']:
                    out.append({**r, 'pointer': r['pointer'] + pointer(k), 'value': r['value'][k]})
        for a in by_baseline_aux[ident]:
            dataset, val = a['dataset'], a['value']
            keys = []
            if dataset == 'gemling_quality':
                keys = ['generic_quality_mod'] if field == 'quality_general' else ['gemling_effect'] if field == 'quality_gemling' else []
            elif dataset == 'skill_dps':
                keys = {'quality_general': ['quality'], 'damage': ['levels'], 'attack_speed': ['levels', 'attackTimeMs'],
                        'cast_speed': ['castTime'], 'internal_stats': ['levels', 'primaryStatSet']}.get(field, [])
            elif dataset == 'support_dps' and field == 'internal_stats':
                keys = ['rawConstantStats', 'more', 'increased', 'moreSpeed', 'flags']
            elif dataset in ('support_compatibility', 'support_compatibility_pob', 'poe2db_supportedby') and field == 'compatibility':
                out.append(a)
            for k in keys:
                if k in val:
                    out.append({**a, 'pointer': a['pointer'] + pointer(k), 'value': val[k]})
        return out

    def live_values(g, v, field):
        kinds = {'description': {'secDescrText'}, 'tags': {'itemName typeLine'},
                 'quality_general': {'qualityMod'}, 'quality_gemling': {'secondaryQualityMod'},
                 'explicit_effects': {'explicitMod'}, 'internal_stats': {'explicitMod'}}
        prefixes = {'damage': ('공격 피해:', 'Attack Damage:', '피해:', 'Damage:'),
                    'cost': ('소모:', 'Cost:'), 'reservation': ('점유:', 'Reservation:'),
                    'required_level': ('요구 사항:', 'Requires:'), 'attribute_requirements': ('요구 사항:', 'Requires:'),
                    'cast_speed': ('시전 속도:', '시전 시간:', 'Cast Time:', 'Cast Speed:'),
                    'attack_speed': ('공격 속도:', 'Attack Speed:'), 'cooldown': ('재사용 대기시간:', 'Cooldown Time:'),
                    'duration': ('지속시간:', 'Duration:')}
        out = []
        for line in v['lines']:
            selected = line['kind'] in kinds.get(field, set()) or line['text'].startswith(prefixes.get(field, ('\0',)))
            if field == 'tags' and line['kind'] == 'property' and ':' not in line['text']:
                selected = True
            if selected:
                out.append({'path': 'derived/gems_normalized.json', 'pointer': line['normalized_pointer'] + '/text',
                            'value': line['text'], 'kind': line['kind'], 'line_index': line['line_index'],
                            'raw_path': v['source_path'], 'raw_locator': f'GemPopup[{v["position"]}]/text-line[{line["line_index"]}]',
                            'source_url': v['source_url'], 'version': 'snapshot_target_0.5.5',
                            'language': line['language'], 'variant_id': v['variant_id']})
        if field == 'tags':
            for row in g['rows']:
                out.append({'path': row['source_path'], 'pointer': pointer(row['source_row'], 'tags'),
                            'value': row['source_record'].get('tags'), 'version': 'snapshot_target_0.5.5',
                            'source_url': 'https://poe2db.tw' + row['source_record']['href']})
        return out

    comparisons, mappings = [], []
    for slug, g in sorted(groups.items()):
        candidates = candidate_map[slug]
        status, reasons = decide(candidates, g, baseline)
        if status == 'confirmed' and len(reverse[candidates[0]]) != 1:
            status, reasons = 'uncertain', reasons + ['baseline identity has candidates in multiple live groups']
        kr_count = sum('/kr/' in v['source_url'] for v in g['popups'])
        mappings.append({'live_group': slug, 'baseline_ids': candidates, 'status': status, 'basis': reasons,
                         'baseline_identity_count': len(candidates), 'source_row_count': len(g['rows']),
                         'korean_popup_count': kr_count,
                         'relation_baseline_to_source_rows': f'{len(candidates)}:{len(g["rows"])}',
                         'relation_baseline_to_korean_popups': f'{len(candidates)}:{kr_count}',
                         'variant_warning': 'different_skill_variants' if kr_count > 1 else None})
        # Missing baseline still gets a full field inventory with live evidence.
        for ident in candidates or [None]:
            for v in g['popups'] or [None]:
                for field in FIELDS:
                    left = baseline_values(ident, field) if ident else []
                    right = live_values(g, v, field) if v else []
                    evaluated_left = []
                    evaluated_right = []
                    verdict, limitation = 'not_comparable', 'schema/units/level/conditions not aligned; no numeric inference'
                    if not left or not right:
                        limitation = 'missing counterpart or unsupported extraction; absent is not zero'
                    elif field == 'description':
                        texts = list(dict.fromkeys(x['value'] for x in left if isinstance(x['value'], str)))
                        if len(texts) == 1 and len(right) == 1:
                            verdict, limitation = compare_text(texts[0], right[0]['value'])
                            evaluated_left = [x['pointer'] for x in left if isinstance(x['value'], str)]
                            evaluated_right = [x['pointer'] for x in right]
                        else:
                            limitation = 'multiple effect descriptions/sections; variant-level correspondence required'
                    elif field == 'explicit_effects':
                        lists = [x['value'] for x in left if isinstance(x['value'], list)]
                        if lists and all(x == lists[0] for x in lists):
                            verdict, limitation = compare_text('\n'.join(lists[0]), '\n'.join(x['value'] for x in right))
                            evaluated_left = [x['pointer'] for x in left if isinstance(x['value'], list)]
                            evaluated_right = [x['pointer'] for x in right]
                    elif field in ('quality_general', 'quality_gemling'):
                        texts = list(dict.fromkeys(x['value'] for x in left if isinstance(x['value'], str) and x['value']))
                        if len(texts) == 1 and len(right) == 1:
                            verdict, limitation = compare_quality_text(texts[0], right[0]['value'])
                            evaluated_left = [x['pointer'] for x in left if isinstance(x['value'], str)]
                            evaluated_right = [x['pointer'] for x in right]
                            limitation += '; auxiliary attachment may be name-only; quality range endpoint not assumed'
                    elif field == 'tags':
                        limitation = 'baseline internal tags/tagString and live display/keyword vocabularies differ; no equivalence map'
                    elif field == 'compatibility':
                        limitation = 'baseline supported-by and PoB projections exist; current hover has no pair matrix'
                    comparisons.append({'comparison_id': len(comparisons), 'live_group': slug,
                                        'source_row_ids': [r['row_id'] for r in g['rows']],
                                        'baseline_id': ident, 'variant_id': v['variant_id'] if v else None,
                                        'mapping_status': status, 'mapping_basis': reasons,
                                        'field': field, 'left': left, 'right': right, 'verdict': verdict,
                                        'comparison_scope': 'display_text_only' if evaluated_left else 'inventory_only',
                                        'evaluated_pointers': {'left': evaluated_left, 'right': evaluated_right},
                                        'applicability': 'page-level' if status == 'confirmed' else 'conditional_on_mapping',
                                        'limitation': limitation})
    baseline_ledger = []
    for ident, b in sorted(baseline.items()):
        linked = [m for m in mappings if ident in m['baseline_ids']]
        state = 'confirmed' if any(m['status'] == 'confirmed' for m in linked) else 'uncertain' if linked else 'unmatched'
        baseline_ledger.append({**b, 'status': state, 'candidate_live_groups': reverse[ident],
                                'limitation': 'no candidate does not prove deletion' if not linked else 'see mappings'})
        if not linked:
            for field in FIELDS:
                comparisons.append({'comparison_id': len(comparisons), 'live_group': None,
                                    'source_row_ids': [], 'baseline_id': ident, 'variant_id': None,
                                    'mapping_status': 'unmatched', 'mapping_basis': ['no live candidate'],
                                    'field': field, 'left': baseline_values(ident, field), 'right': [],
                                    'verdict': 'not_comparable', 'applicability': 'no_counterpart',
                                    'limitation': 'baseline-only candidate coverage; not a deletion claim'})
    issues = []
    for m in mappings:
        if m['status'] != 'confirmed' or m['variant_warning']:
            issues.append({'kind': 'snapshot_one_side_only' if m['status'] == 'unmatched' else 'mapping_uncertain',
                           'live_group': m['live_group'], 'baseline_ids': m['baseline_ids'], 'evidence': m,
                           'needed': 'shared internal effect ID, canonical page link, and per-section variant mapping'})
    for b in baseline_ledger:
        if b['status'] == 'unmatched':
            issues.append({'kind': 'snapshot_one_side_only', 'baseline_id': b['baseline_id'],
                           'evidence': b['occurrences'], 'needed': 'live source identity; not a deletion claim'})
    # Every unsupported field and unresolved auxiliary row stays individually addressable.
    for c in comparisons:
        if c['verdict'] == 'not_comparable':
            issues.append({'kind': 'not_comparable', 'comparison_id': c['comparison_id'],
                           'needed': c['limitation']})
    for a in auxiliaries:
        if a['attachment_status'] != 'internal_id':
            issues.append({'kind': 'auxiliary_followup', 'aux_id': a['aux_id'],
                           'needed': 'live counterpart/shared ID or source gap resolution; reverse projections are not extra gems'})
    summary = {'state': 'AUDITED_PARTIAL', 'completion': 'comparison_and_unresolved_inventory_generated',
               'baseline_primary_rows': primary_counts, 'baseline_primary_total': sum(primary_counts.values()),
               'baseline_unique_internal_ids': len(baseline),
               'baseline_lineage_subset_rows': sum(r['value'].get('source') == 'lineage' for b in baseline.values() for r in b['occurrences']),
               'live_source_rows': dict(Counter(r['dataset'] for r in normalized['rows'])),
               'live_counts': {k: len(normalized[k]) for k in ('rows', 'variants', 'lines', 'refs')},
               'live_slug_buckets_not_entity_count': len(groups),
               'live_mapping_buckets': dict(Counter(m['status'] for m in mappings)),
               'baseline_identity_status': dict(Counter(b['status'] for b in baseline_ledger)),
               'field_verdicts': dict(Counter(c['verdict'] for c in comparisons)),
               'field_matrix': {f: dict(Counter(c['verdict'] for c in comparisons if c['field'] == f)) for f in FIELDS},
               'confirmed_field_verdicts': dict(Counter(c['verdict'] for c in comparisons if c['mapping_status'] == 'confirmed')),
               'auxiliary_rows': dict(Counter(a['dataset'] for a in auxiliaries)),
               'compatibility_pairs': {n: sum(len(v) for v in aux[n]['by_support'].values())
                                       for n in ('support_compatibility', 'support_compatibility_pob')},
               'supportedby_pairs': sum(len(v['supports']) for v in aux['poe2db_supportedby']['skills'].values()),
               'different_popup_variants_pending': sum(m['variant_warning'] is not None for m in mappings),
               'meta_trigger_live_rows': [r['row_id'] for r in normalized['rows'] if any(
                   t.get('keyword') in ('Meta', 'MetaSkill', 'Trigger', 'TriggerSkill', 'Triggered') or t.get('ko') in ('메타', '발동')
                   for t in r['source_record'].get('tags', []))],
               'numeric_semantic_comparisons': 0,
               'limits': ['No live shared internal IDs; names and slugs only generate candidates.',
                          'No damage/cost/unit/level semantic equality or patch-change claim.',
                          'English popups are evidence variants, never additional gem entities.',
                          'Meta/Trigger checked through baseline meta list and live tags, no separate live meta index.',
                          'Only text description, explicit wording and separately scoped quality text equality are attempted.']}
    input_paths = ['derived/gems_normalized.json', 'raw/gemling_table/gem_catalog.json', 'snapshot_manifest.json',
                   'detail_snapshot_manifest.json'] + [f'raw/gemling_table/{n}.json' for n in (*PRIMARY, *AUX)]
    input_paths += sorted({v['source_path'] for v in normalized['variants']} | {r['source_path'] for r in normalized['rows']})
    provenance = {p: hashlib.sha256((root / p).read_bytes()).hexdigest() for p in input_paths}
    metadata = {n: {k: v for k, v in data.items() if not isinstance(v, (list, dict))} for n, data in aux.items()}
    return {'schema_version': 1, 'summary': summary, 'catalog': catalog, 'input_metadata': metadata,
            'classification_definitions': {
                'equal_in_compared_field': 'only the identified field/text is equal; not whole entity',
                'presentation_difference': 'supported whitespace/punctuation change; translation equivalence not inferred',
                'different_skill_variants': 'multiple Korean popup representations; actual effect identity still pending',
                'effect_numeric_difference': 'requires identical level/unit/range/condition/operator/role/quality/stat context',
                'snapshot_one_side_only': 'no candidate in selected snapshots; not added/deleted by patch',
                'mapping_uncertain': 'candidate only; shared identity/variant evidence needed',
                'not_comparable': 'missing data, translation semantics or parser/context unsupported'},
            'input_sha256': provenance,
            'baseline_ledger': baseline_ledger, 'live_groups': list(groups.values()),
            'auxiliary_ledger': auxiliaries, 'mappings': mappings, 'comparisons': comparisons}, issues


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', type=Path, default=ROOT)
    ap.add_argument('--output', type=Path, default=ROOT / 'derived/gem_comparison')
    args = ap.parse_args()
    result, issues = produce(args.root)
    args.output.mkdir(parents=True, exist_ok=True)
    for name, value in (('results.json', result), ('followups.json', issues)):
        (args.output / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    s = result['summary']
    md = '# Gem snapshot comparison\n\nState: AUDITED_PARTIAL. Local inputs only.\n\n'
    md += 'Completion means comparison results and unresolved inventory generated, not gem/corpus completeness.\n\n'
    md += '```json\n' + json.dumps(s, ensure_ascii=False, indent=2) + '\n```\n\n'
    md += ('See results.json for source values, JSON pointers, versions, mappings and conditional field judgments; '
           'followups.json references every unsupported comparison by comparison_id. '
           'Source rows, internal IDs, slug buckets and tooltip variants are different counting units.\n\n'
           'Confirmed means explicit baseline URL + exact tooltip name + unique Korean popup + unique baseline ID '
           '+ Support/Lineage scope, at page level only. One-to-many variants remain unresolved. '
           'No live internal-ID bridge exists for ordinary catalog rows. '
           'No numerical semantics are inferred from translated or level-range text.\n')
    (args.output / 'SUMMARY.md').write_text(md, encoding='utf-8')
    print(json.dumps({k: v for k, v in s.items() if k != 'meta_trigger_live_rows'}, ensure_ascii=True, indent=2))


if __name__ == '__main__':
    main()
