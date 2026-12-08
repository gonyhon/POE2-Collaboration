"""Current local snapshot reference. Read-only inputs; separate JSON/Markdown outputs."""
import argparse
from collections import defaultdict, Counter
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
import unicodedata
from normalize_gems import slug_key

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'derived/gem_reference'
HUMAN = ROOT / 'human_corpus/gem_reference'
CATEGORIES = {'skill_gems': 'Active Skill', 'spirit_gems': 'Spirit', 'support_gems': 'Support', 'lineage_supports': 'Lineage'}
EXAMPLES = [('mace_strike', '일반 무기 공격: 같은 이름의 복수 팝업'),
            ('boneshatter', '공격: 타격/충격파 조건과 두 Quality 분리'),
            ('spark', '주문: 같은 이름의 복수 변형 비교'),
            ('herald_of_ash', 'Spirit: 점유와 복수 팝업'),
            ('cast_on_critical', 'Meta/Trigger: 발동 조건과 에너지'),
            ('abiding_hex', 'Support: 적용 대상/조건과 호환성 검증 상태'),
            ('styrns_mountain', 'Lineage: 한국어/영어 표현을 별도 보존'),
            ('skeletal_sniper', '공유 hover: 두 출처 행, 명령/충격/구름/폭파 하위 효과')]


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def canonical(text):
    return ''.join(c for c in unicodedata.normalize('NFC', text).casefold() if c.isalnum())


class Blocks(HTMLParser):
    """Reassemble full source blocks, including BR/inline fragments and conditions."""
    targets = {'itemName', 'property', 'hybridProperty', 'requirements', 'secDescrText',
               'explicitMod', 'qualityMod', 'secondaryQualityMod', 'TitleBar', 'FlavourText', 'default'}
    void = {'br', 'img', 'hr', 'input', 'meta', 'link', 'source', 'wbr'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.blocks = []
        self.popup = -1
        self.popup_depth = None

    def handle_starttag(self, tag, attrs):
        classes = dict(attrs).get('class', '').split()
        if 'GemTags' in classes:
            for parent in self.stack:
                if parent.get('capture'):
                    parent['has_gem_tags'] = True
        if 'GemPopup' in classes:
            self.popup += 1
            self.popup_depth = len(self.stack)
        if tag == 'br':
            for node in self.stack:
                if node.get('capture'):
                    node['parts'].append('\n')
        if tag in self.void:
            return
        active = self.popup_depth is not None
        capture = active and bool(set(classes) & self.targets) and not any(n.get('capture') for n in self.stack)
        node = {'tag': tag, 'capture': capture, 'parts': [], 'classes': classes, 'popup': self.popup}
        if capture:
            node['block_index'] = len(self.blocks)
            self.blocks.append(node)
        self.stack.append(node)

    def handle_data(self, data):
        for node in self.stack:
            if node.get('capture'):
                node['parts'].append(data)

    def handle_endtag(self, tag):
        indices = [i for i, n in enumerate(self.stack) if n['tag'] == tag]
        if indices:
            del self.stack[indices[-1]:]
        if self.popup_depth is not None and len(self.stack) <= self.popup_depth:
            self.popup_depth = None

    def output(self):
        return [{'text': ' '.join(''.join(n['parts']).split()), 'classes': n['classes'],
                 'has_gem_tags': n.get('has_gem_tags', False),
                 'popup': n['popup'], 'block_index': n['block_index']} for n in self.blocks
                if ''.join(n['parts']).strip()]


def field_of(block):
    classes = set(block['classes'])
    text = block['text']
    if '동일한 유형의 보조 젬' in text or 'multiple Support Gems of the same Category' in text:
        return 'application_restrictions'
    if '이 스킬은 스킬이 장착되어 있는 젬의 레벨을 따릅니다' in text or 'This Skill will copy the Level of the Gem it is Socketed in' in text:
        return 'level_conditions'
    if re.match(r'^(?:소모 배율|Cost Multiplier)\s*:', text, re.I):
        return 'cost_multiplier'
    if 'typeLine' in classes:
        return 'tags'
    if 'secondaryQualityMod' in classes:
        return 'quality_gemling'
    if 'qualityMod' in classes:
        return 'quality_general'
    if classes & {'secDescrText', 'explicitMod'}:
        return 'effects_conditions'
    if 'requirements' in classes:
        return 'requirements'
    if 'hybridProperty' in classes:
        return 'properties' if ':' in text else 'unclassified'
    if 'property' in classes:
        if ':' in text:
            return 'properties'
        return 'tags' if block.get('has_gem_tags') else 'unclassified'
    if 'default' in classes:
        return 'instructions'
    if classes & {'itemName', 'TitleBar', 'FlavourText'}:
        return 'other'
    return 'unclassified'


def multiplier_value(text):
    value = text.split(':', 1)[-1].strip()
    scalar = re.fullmatch(r'(\d+(?:\.\d+)?)\s*%', value)
    interval = re.fullmatch(r'\((\d+(?:\.\d+)?)[—–-](\d+(?:\.\d+)?)\)\s*%', value)
    if scalar:
        return {'unit': 'percent', 'role': 'cost_multiplier', 'value_percent': float(scalar[1]), 'status': 'display_scalar_parsed'}
    if interval:
        return {'unit': 'percent', 'role': 'cost_multiplier', 'range_percent': [float(interval[1]), float(interval[2])],
                'status': 'display_range_parsed_level_mapping_unsupported'}
    return {'role': 'cost_multiplier', 'status': 'extraction_interpretation_unsupported'}


ATTRIBUTE = r'(?<![A-Za-z가-힣])(?:힘|민첩|지능|Strength|Dexterity|Intelligence|Str|Dex|Int)(?![A-Za-z가-힣])'


def requirement_types(block):
    text = block['text']
    if 'requirements' not in block.get('classes', []) and not re.match(r'^(?:보조\s*)?요구\s*사항\s*:|^(?:Support )?Require(?:s|ments?)\s*:', text, re.I):
        return []
    kinds = []
    if re.search(r'레벨|\bLevel\b', text, re.I):
        kinds.append('level')
    if re.search(ATTRIBUTE, text, re.I):
        kinds.append('attribute')
    if re.search(r'무기|비무장|도끼|철퇴|도리깨|검|클로|단검|창|쇠뇌|육척봉|활|방패|버클러|부적|마법봉|\b(?:Unarmed|Weapons?|Maces?|Axes?|Swords?|Claws?|Daggers?|Spears?|Crossbows?|Quarterstaves?|Bows?|Shields?|Bucklers?|Talismans?|Wands?|Flails?)\b', text, re.I):
        kinds.append('weapon')
    return kinds or ['unclassified']


def attribute_status(blocks):
    explicit = [b['text'] for b in blocks if 'attribute' in requirement_types(b)]
    if not explicit:
        return 'absent_in_snapshot_numeric_text'
    # A level number elsewhere in the sentence is not an attribute value.
    number = r'[+-]?(?:\(\d+(?:[—–-]\d+)?\)|\d+(?:\.\d+)?)'
    if all(re.search(number + r'\s*' + ATTRIBUTE + '|' + ATTRIBUTE + r'\s*:?\s*' + number, t, re.I) for t in explicit):
        return 'text_available_numeric_extraction_unsupported'
    return 'extraction_interpretation_unsupported'


def property_availability(blocks):
    patterns = {'피해': r'피해|[Dd]amage', '비용': r'^(?:소모|Cost):', '비용 배율': r'^(?:소모 배율|Cost Multiplier):',
                '점유': r'점유:|Reservation:', '요구 레벨': r'요구 사항:.*레벨|Requires:.*Level',
                '속성 요구': r'(?:요구\s*사항|Requirements?|Requires):.*(?:힘|민첩|지능|Str|Dex|Int)',
                '속도': r'속도|시전 시간|[Ss]peed|Cast Time', '쿨다운': r'재사용 대기시간|Cooldown',
                '지속시간': r'지속시간|[Dd]uration'}
    hints = {'비용': r'소모|\bcost\b', '비용 배율': r'소모.*배율|cost.*multiplier',
             '속성 요구': r'요구|require|힘|민첩|지능|strength|dexterity|intelligence'}
    result = {}
    for label, pattern in patterns.items():
        if label == '속성 요구':
            result[label] = attribute_status(blocks)
            continue
        candidates = [b for b in blocks if not (label == '비용' and field_of(b) == 'cost_multiplier')]
        if any(re.search(pattern, b['text'], re.I) and re.search(r'\d', b['text']) for b in candidates):
            result[label] = 'text_available_numeric_extraction_unsupported'
        elif any(re.search(hints.get(label, pattern), b['text'], re.I) for b in candidates):
            result[label] = 'extraction_interpretation_unsupported'
        else:
            result[label] = 'absent_in_snapshot_numeric_text'
    return result


def build_reference(root=ROOT):
    n = load(root / 'derived/gems_normalized.json')
    dm = load(root / 'detail_snapshot_manifest.json')
    manifest = {r['url']: r for r in dm['records']}
    rows = defaultdict(list)
    links = defaultdict(set)
    lines = defaultdict(list)
    for i, r in enumerate(n['rows']):
        rows[r['slug_key']].append({**r, 'normalized_pointer': f'/rows/{i}'})
    for r in n['refs']:
        links[r['row_id']].add(r['variant_id'])
    for i, line in enumerate(n['lines']):
        lines[line['variant_id']].append({**line, 'pointer': f'/lines/{i}/text'})
    popups = {}
    for v in n['variants']:
        raw = (root / v['source_path']).read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if digest != v['source_sha256'] or digest != manifest[v['source_url']]['sha256']:
            raise ValueError('Source integrity failed: ' + v['source_path'])
        parser = Blocks()
        parser.feed(raw.decode('utf-8'))
        blocks = [b for b in parser.output() if b['popup'] == v['position']]
        section = '기본 / Main'
        fields = {k: [] for k in ('effects_conditions', 'properties', 'requirements', 'quality_general', 'quality_gemling', 'tags', 'other',
                                'application_restrictions', 'cost_multiplier', 'level_conditions', 'unclassified', 'instructions')}
        for b in blocks:
            if 'TitleBar' in b['classes']:
                section = b['text']
            b['section'] = section
            b['raw_path'] = v['source_path']
            b['raw_locator'] = f'GemPopup[{v["position"]}]/block[{b["block_index"]}] class={" ".join(b["classes"])}'
            b['normalized_pointers'] = [line['pointer'] for line in lines[v['variant_id']]
                                        if line['text'] in b['text'] and any(k in b['classes'] for k in line['kind'].split())]
            field = field_of(b)
            if field == 'requirements':
                b['requirement_types'] = requirement_types(b)
            b['classification_status'] = 'unclassified_interpretation_unsupported' if field == 'unclassified' else 'classified'
            if field == 'cost_multiplier':
                b['parsed_value'] = multiplier_value(b['text'])
            fields[field].append(b)
        if not blocks:
            raise ValueError('No raw popup blocks: ' + v['source_path'])
        english = sorted({x['text'] for x in lines[v['variant_id']] if x['language'] == 'en' and x['kind'] in ('', 'itemName')})
        availability = property_availability(blocks)
        popups[v['variant_id']] = {**v, 'locale': 'en' if '/us/' in v['source_url'] else 'ko',
                                   'property_availability': availability,
                                   'english_names': english, 'fields': fields, 'all_blocks': blocks,
                                   'verification': 'raw_sha256_matches_normalized_and_manifest',
                                   'numeric_status': 'text_available_numeric_extraction_unsupported',
                                   'field_status': {k: 'text_available' if val else 'absent_in_snapshot_popup' for k, val in fields.items()},
                                   'snapshot_target': dm.get('target'), 'snapshot_generated_at': dm.get('generated_at')}
    groups = []
    for slug, rr in sorted(rows.items()):
        ids = sorted(set.union(*(links[r['row_id']] for r in rr)))
        english = sorted({name for vid in ids for name in popups[vid]['english_names']})
        tags = []
        for r in rr:
            for t in r['source_record'].get('tags', []):
                if t not in tags:
                    tags.append(t)
        categories = sorted({CATEGORIES[r['dataset']] for r in rr})
        if any(t.get('ko') == '메타' or t.get('keyword') in ('Meta', 'MetaSkill') for t in tags):
            categories.append('Meta (명시적 snapshot 태그)')
        if any(t.get('ko') == '발동' or t.get('keyword') in ('Trigger', 'TriggerSkill', 'Triggered') for t in tags):
            categories.append('Trigger 관련 (snapshot 태그)')
        groups.append({'slug': slug, 'names_ko': sorted({r['name'] for r in rr if r['language'] in ('ko', 'mixed')}),
                       'names_en': english, 'name_status_en': 'present_in_tooltip' if english else 'absent_not_inferred_from_slug',
                       'categories': categories, 'tags': tags, 'source_rows': rr, 'variant_ids': ids,
                       'row_variant_links': {r['row_id']: sorted(links[r['row_id']]) for r in rr},
                       'compatibility': {'current_verified': False, 'status': 'current_snapshot_pair_matrix_absent',
                                         'note': 'baseline pairs are not verified current-version compatibility'}})
    return {'schema_version': 1, 'state': 'AUDITED_PARTIAL', 'source': 'local snapshot, not a live-game verification',
            'groups': groups, 'popups': popups,
            'counts': {'source_rows': len(n['rows']), 'slug_groups': len(groups), 'popups': len(popups),
                       'normalized_lines': len(n['lines']), 'links': len(n['refs']),
                       'raw_blocks': sum(len(v['all_blocks']) for v in popups.values())}}


def find(reference, query, dataset=None):
    q = canonical(query)
    exact, partial = [], []
    for g in reference['groups']:
        if dataset and not any(r['dataset'] == dataset for r in g['source_rows']):
            continue
        labels = [g['slug'], *g['names_ko'], *g['names_en'], *(r['row_id'] for r in g['source_rows'])]
        names = [canonical(x) for x in labels]
        if q and q in names:
            exact.append(g)
        elif q and any(q in name for name in names):
            partial.append(g)
    return exact or partial


def supplement(slug, root=ROOT):
    """Optional baseline context, never a prerequisite for current snapshot lookup."""
    path = root / 'derived/gem_comparison/results.json'
    if not path.exists():
        return {'version': '0.5', 'status': 'comparison_supplement_absent', 'records': []}
    d = load(path)
    mapping = next((m for m in d['mappings'] if m['live_group'] == slug), None)
    ids = set(mapping['baseline_ids']) if mapping else set()
    return {'version': '0.5', 'status': mapping['status'] if mapping else 'unmatched',
            'warning': '과거 보충 자료. 현재 값이나 최신 호환성으로 사용할 수 없음. 후보 연결은 미확정일 수 있음.',
            'records': [b for b in d['baseline_ledger'] if b['baseline_id'] in ids],
            'auxiliary': [a for a in d['auxiliary_ledger'] if ids.intersection(a['baseline_ids'])]}


def filename(g):
    return hashlib.sha256(g['slug'].encode()).hexdigest()[:16] + '.md'


def render(g, reference, root=ROOT, baseline=None):
    title = ' / '.join(g['names_ko'] + g['names_en']) or g['slug']
    md = [f'# {title}', '', f'분류: {", ".join(g["categories"])} · slug: `{g["slug"]}`', '',
          '태그(출처 행 표시): ' + ', '.join((t.get('ko') or '표시명 없음') + ' [' + (t.get('keyword') or 'keyword 자료 없음') + ']' for t in g['tags']), '',
          '**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**', '',
          '범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.', '',
          '**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**', '',
          '## 출처 행과 변형 연결', '',
          '아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.', '']
    if not g['names_en']:
        md += ['영문명 자료 부재: tooltip에서 확인되지 않아 slug로 추정하지 않았습니다.', '']
    for r in g['source_rows']:
        md.append(f'- `{r["row_id"]}` ({CATEGORIES[r["dataset"]]}) → ' + ', '.join('`' + x + '`' for x in g['row_variant_links'][r['row_id']]))
        md.append(f'  [인덱스 원문]({(root / r["source_path"]).as_posix()}) `/{r["source_row"]}` · [페이지](https://poe2db.tw{r["source_record"]["href"]})')
    labels = {'effects_conditions': '효과·적용 조건', 'properties': '피해·비용·점유·속도·쿨다운 등 원문 속성',
              'requirements': '요구사항', 'cost_multiplier': '비용 배율 (고정 비용과 별도)',
              'application_restrictions': '적용·중복 장착 제한', 'level_conditions': '레벨 적용 조건',
              'quality_general': '일반 Quality', 'quality_gemling': 'Gemling 추가 Quality', 'tags': '팝업 태그',
              'unclassified': '미분류 원문 (추출·해석 미지원)', 'instructions': '기타 사용 안내 원문', 'other': '이름·제목·배경 원문'}
    for vid in g['variant_ids']:
        v = reference['popups'][vid]
        md += ['', f'## 팝업 {vid[:12]} · {v["locale"]}', '',
               f'전체 변형 ID: `{vid}`', '',
               f'[출처 URL]({v["source_url"]}) · [로컬 HTML]({(root / v["source_path"]).as_posix()})', '',
               f'검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: {v["snapshot_generated_at"]}', '',
               '같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.']
        present = [k for k, status in v['property_availability'].items() if status.startswith('text_available')]
        missing = [k for k, status in v['property_availability'].items() if status.startswith('absent')]
        unsupported = [k for k, status in v['property_availability'].items() if status == 'extraction_interpretation_unsupported']
        md += ['', '수치 원문 확보: ' + (', '.join(present) or '없음') + '.', '',
               '수치 원문 자료 부재: ' + (', '.join(missing) or '없음') + '. 없는 값은 0으로 해석하지 않습니다.', '',
               '관련 원문은 있으나 추출·해석 미지원: ' + (', '.join(unsupported) or '없음') + '.', '',
               '추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.']
        if '속성 요구' in missing:
            md += ['', '원문에 속성 요구 표기 없음. 게임상 힘·민첩·지능 요구치가 0이라는 뜻은 아닙니다.']
        for field, label in labels.items():
            md += ['', '### ' + label, '']
            if not v['fields'][field]:
                md += ['자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.']
            for b in v['fields'][field]:
                md.append(f'- **{b["section"]}** — {b["text"]}')
                md.append(f'  근거: `block[{b["block_index"]}]`, `{" ".join(b["classes"])}`')
                if field == 'requirements':
                    names = {'level': '레벨 요구', 'weapon': '무기 요구', 'attribute': '속성 요구', 'unclassified': '미분류 요구사항 (종류 해석 미지원)'}
                    md.append('  요구사항 종류: ' + ', '.join(names[k] for k in b['requirement_types']))
                if field == 'unclassified':
                    md.append('  미분류: 원문은 보존했으나 의미 분류는 미확정입니다.')
                if re.search(r'\[-?\d+(?:\.\d+)?,\s*-?\d+(?:\.\d+)?\]', b['text']):
                    md.append('  추출 미지원: 미번역 내부 stat 표기입니다. 의미·수치를 추정하지 않습니다.')
    if baseline is not None:
        md += ['', '## 0.5 baseline 보충 — 현재 snapshot과 별도', '', baseline.get('warning', baseline['status']), '',
               f'대응 상태: `{baseline["status"]}`. 전체 보충 값은 `--json --baseline`으로 조회합니다.', '']
        for b in baseline['records']:
            md += [f'- baseline ID: `{b["baseline_id"]}`']
            for r in b['occurrences']:
                md += [f'  [원문]({(root / r["path"]).as_posix()}) `{r["pointer"]}`',
                       '  효과 원문: ' + (r['value'].get('description') or '자료 부재')]
        for a in baseline.get('auxiliary', []):
            md += [f'- 보충 `{a["dataset"]}` · 연결 `{a["attachment_status"]}` · [원문]({(root / a["path"]).as_posix()}) `{a["pointer"]}`']
            if a['dataset'] == 'gemling_quality':
                md += ['  일반 Quality: ' + (a['value'].get('generic_quality_mod') or '자료 부재'),
                       '  Gemling 추가 Quality: ' + (a['value'].get('gemling_effect') or '자료 부재')]
            if 'compatibility' in a['dataset'] or a['dataset'] == 'poe2db_supportedby':
                md += ['  과거 관계만 확보: 현재 버전 호환성은 검증되지 않았습니다.']
    return '\n'.join(md) + '\n'


def protected(root=ROOT):
    paths = [p for d in ('raw', 'db', 'derived') for p in (root / d).rglob('*') if p.is_file()
             and root / 'derived/gem_reference' not in p.parents and not p.name.endswith(('.sqlite-shm', '.sqlite-wal'))]
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(paths)}


def build_outputs():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    before = protected()
    guard = OUTPUT / 'protected_before.json'
    if not guard.exists():
        guard.write_text(json.dumps(before, indent=2), encoding='utf-8')
    elif load(guard) != before:
        raise ValueError('Protected files differ from reference-build starting snapshot')
    reference = build_reference()
    (OUTPUT / 'reference.json').write_text(json.dumps(reference, ensure_ascii=False, indent=2), encoding='utf-8')
    HUMAN.mkdir(parents=True, exist_ok=True)
    cards = HUMAN / 'gems'
    cards.mkdir(exist_ok=True)
    index = ['# 현재 snapshot 젬 색인', '', 'AUDITED_PARTIAL · 이름을 클릭하면 원문 기반 상세를 볼 수 있습니다.', '',
             '범위/조건/변형을 보존합니다. baseline 대응 확정은 조회 조건이 아닙니다. 호환성은 현재 버전 미검증입니다.', '',
             '| 한국어 / English | 분류 | 팝업 수 |', '|---|---|---:|']
    for g in reference['groups']:
        file = cards / filename(g)
        file.write_text(render(g, reference), encoding='utf-8')
        title = ' / '.join(g['names_ko'] + g['names_en']) or g['slug']
        index.append(f'| [{title}]({file.as_posix()}) | {", ".join(g["categories"])} | {len(g["variant_ids"])} |')
    (HUMAN / 'INDEX.md').write_text('\n'.join(index) + '\n', encoding='utf-8')
    examples = ['# 실제 젬 조회 예시', '', '현재 snapshot 조회 결과. 모든 사례는 같은 검색/렌더링 코드를 사용합니다.', '']
    for slug, reason in EXAMPLES:
        g = find(reference, slug)[0]
        examples += [f'선정: **{slug}** — {reason}', '', f'명령: `python scripts/search_corpus.py "{slug}" --gems`', '', render(g, reference), '---', '']
    (HUMAN / 'EXAMPLES.md').write_text('\n'.join(examples), encoding='utf-8')
    after = protected()
    report = {'counts': reference['counts'], 'before_sha256': before, 'after_sha256': after,
              'protected_unchanged': before == after, 'changes': 'new reference projection/cards only; no DB or normalization edits',
              'examples': EXAMPLES}
    (OUTPUT / 'build_report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    if before != after:
        raise ValueError('Protected files changed')
    print(json.dumps(reference['counts']))


def query(query, dataset=None, limit=30, json_output=False, baseline=False, supported_by=None, relation_limit=20, skill_id=None, support=None):
    ref = load(OUTPUT / 'reference.json') if (OUTPUT / 'reference.json').exists() else build_reference()
    if supported_by:
        from supported_by_lookup import lookup, render as render_supported_by
        observation=lookup(ref,query,supported_by,dataset,limit,relation_limit,skill_id,support)
        result={'query':query,'supported_by_snapshot':observation}
        if baseline:
            result['baseline_0_5']=[supplement(g['slug']) for g in find(ref,query,dataset)[:limit]]
        if json_output: return json.dumps(result,ensure_ascii=False,indent=2)
        text=render_supported_by(observation)
        if baseline:
            text+='\n## 0.5 baseline 보충 — 위 지원 목록과 별도\n\n과거 관계는 최신 호환성이 아닙니다. 원본 보충 정보는 --json --baseline으로 확인하세요.\n'
        return text
    all_matches = find(ref, query, dataset)
    matches = all_matches[:limit]
    if json_output:
        return json.dumps({'query': query, 'total_matches': len(all_matches), 'returned': len(matches),
                           'results': [{'current_snapshot': g, 'popups': [ref['popups'][v] for v in g['variant_ids']],
                                        **({'baseline_0_5': supplement(g['slug'])} if baseline else {})} for g in matches]}, ensure_ascii=False, indent=2)
    return (f'검색: {query} · {len(all_matches)}개 그룹 중 {len(matches)}개 표시\n\n' +
            '\n---\n'.join(render(g, ref, baseline=supplement(g['slug']) if baseline else None) for g in matches))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('query', nargs='?')
    ap.add_argument('--build', action='store_true')
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--baseline', action='store_true')
    ap.add_argument('--output', type=Path)
    from supported_by_lookup import add_arguments, validate_arguments
    add_arguments(ap)
    args = ap.parse_args()
    direction=validate_arguments(ap,args)
    if args.build:
        build_outputs()
        return
    if not args.query:
        ap.error('query or --build required')
    value = query(args.query, json_output=args.json, baseline=args.baseline, supported_by=direction,
                  relation_limit=args.relation_limit,skill_id=args.skill_id,support=args.support)
    if args.output:
        args.output.write_text(value, encoding='utf-8')
    else:
        if hasattr(sys.stdout, 'reconfigure'):
            sys.stdout.reconfigure(errors='backslashreplace')
        print(value)


if __name__ == '__main__':
    main()
