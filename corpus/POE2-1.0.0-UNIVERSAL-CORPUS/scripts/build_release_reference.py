"""저장된 GGG 공지 JSON을 읽는다. 네트워크·과거 DB·게임 수치 추론 없음."""
import argparse
import collections
import csv
import hashlib
import json
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = Path('research/release_1_0_followup/20261208')
SOURCE = EVIDENCE/'sources/d2252d10d0afb7ce.bin'
LEGACY = EVIDENCE/'before/patches/patch_1_0_0_delta.json'
STATUS = 'OFFICIAL_NOTICE_SOURCE_LINKED_CLIENT_UNVERIFIED'


def text(node):
    if node['type'] == 'text':
        return node['text']
    if node['type'] == 'hardBreak':
        return '\n'
    return ''.join(text(c) for c in node.get('content', []))


def slug(value):
    return re.sub('-+', '-', re.sub(r'[^a-z0-9 -]', '', value.lower()).replace(' ', '-')).strip('-')


def pointer_value(obj, pointer):
    for token in pointer.lstrip('/').split('/'):
        token = token.replace('~1', '/').replace('~0', '~')
        obj = obj[int(token)] if isinstance(obj, list) else obj[token]
    return obj


def own_blocks(node, pointer):
    return [{'pointer': f'{pointer}/content/{i}', 'kind': c['type'], 'text': text(c)}
            for i, c in enumerate(node.get('content', [])) if c['type'] not in ('bulletList', 'orderedList')]


def source_rename(row, by_id):
    """제한된 명시 개명 문장만 읽는다. 이름은 공지 표기이며 게임 ID가 아니다."""
    value = row['original_text']
    renamed = re.search(r'^(.*?): Has been (?:reworked, and (?:has been )?)?renamed (?:to )?([^.,]+)', value)
    old_pointer = row['source_pointer']
    if renamed:
        old, new = renamed.groups()
    elif value.startswith('Has been renamed') and row['parent']:
        parent = by_id[row['parent']]
        parent_match = re.fullmatch(r'(?:Reworked|Rebalanced) Unique item: (.+?)\.?', parent['original_text'])
        new_match = re.match(r'Has been renamed to ([^.,]+)', value)
        if not parent_match or not new_match: return None
        old, new = parent_match[1], new_match[1]
        old_pointer = parent['source_pointer']
    else:
        return None
    return {'previous_name':old, 'announced_name':new, 'previous_name_pointer':old_pointer,
            'change_pointer':row['source_pointer'], 'status':'same_name_in_source_unresolved' if old==new else 'explicit_notice_name_change',
            'scope':'notice_names_not_confirmed_game_ids', 'apply_to_historical_records':False}


def extract(document):
    """문서 순서의 listItem을 행으로 만들되 중첩 목록을 부모 문장에 합치지 않는다."""
    rows, headings, context = [], [], []
    counts = collections.Counter()
    section = None

    def walk(node, pointer, parent=None, subsection=None):
        nonlocal section
        if node['type'] == 'listItem':
            counts[section] += 1
            ident = f'{section}:{counts[section]}'
            blocks = own_blocks(node, pointer)
            rows.append({'id': ident, 'section': section, 'ordinal': counts[section],
                         'parent': parent, 'source_pointer': pointer, 'original_blocks': blocks,
                         'original_text': '\n'.join(b['text'] for b in blocks),
                         'subsection_context': subsection})
            parent = ident
        current_subsection = subsection
        for i, child in enumerate(node.get('content', [])):
            if node['type'] == 'spoiler' and child['type'] == 'paragraph':
                current_subsection = {'pointer': f'{pointer}/content/{i}', 'text': text(child)}
            walk(child, f'{pointer}/content/{i}', parent, current_subsection)

    for i, node in enumerate(document['data']['content']['content']):
        pointer = f'/data/content/content/{i}'
        if node['type'] == 'heading':
            section = slug(text(node))
            headings.append({'id': section, 'title': text(node), 'pointer': pointer, 'raw_value': node})
        else:
            walk(node, pointer)
            if node['type'] != 'bulletList':
                # 본문 외 문단, 이미지, 정정의 소제목·빈 문단도 원문 위치와 자료형을 보존한다.
                context.append({'section': section, 'pointer': pointer, 'kind': node['type'],
                                'text': text(node) if node['type'] != 'spoiler' else None,
                                'raw_value': node})
    return rows, headings, context


def build(root=ROOT):
    body = (root/SOURCE).read_bytes()
    manifest = json.loads((root/EVIDENCE/'sources/manifest.json').read_text(encoding='utf8'))
    capture = next(r for r in manifest if r['path'] == SOURCE.as_posix())
    if len(body) != capture['bytes'] or hashlib.sha256(body).hexdigest() != capture['sha256']:
        raise ValueError('공식 원본 바이트·해시가 수집 manifest와 다름')
    original = json.loads(body)
    old = json.loads((root/LEGACY).read_text(encoding='utf8'))
    rows, headings, contexts = extract(original)
    source = {**capture, 'page_url': old['source'], 'title': original['data']['title'],
              'source_locale': original['data']['locale'], 'publication_time': original['data']['createTime'],
              'post_id': original['data']['id'], 'version_status': 'official_notice_labeled_1.0.0',
              'client_status': 'UNVERIFIED', 'version_effect_identity': 'not_certified'}
    old_by_id = {r['id']: r for r in old['entries']}
    crosswalk_path = 'docs/0.5.5-to-1.0.0-crosswalk.csv'
    historical = collections.defaultdict(list)
    with (root/crosswalk_path).open(encoding='utf-8-sig', newline='') as f:
        for line, candidate in enumerate(csv.DictReader(f), 2):
            historical[candidate['1.0 공지 ID']].append({
                'dataset':candidate['이전 데이터셋'], 'entity_id':candidate['이전 ID'],
                'name':candidate['이전 이름'], 'source_layer':candidate['이전 수집층'],
                'status':candidate['대조 판정'], 'source_path':crosswalk_path, 'source_csv_line':line,
                'scope':'prior_same_name_candidate_not_1_0_identity_or_value_inheritance'})
    old_ids = {r['id'] for r in old['entries'] if r['ordinal'] is not None}
    if old_ids != {r['id'] for r in rows}:
        raise ValueError('저장 색인과 새 원문의 절/순서 집합이 다름: 자동 재연결 금지')
    diagnostics = []
    for row in rows:
        row['historical_candidates'] = historical[row['id']]
        prior = old_by_id[row['id']]
        if row['parent'] != prior.get('parent'):
            diagnostics.append({'kind': 'legacy_parent_difference', 'id': row['id'],
                                'previous': prior.get('parent'), 'source_parent': row['parent']})
        row.update({k: prior.get(k) for k in ('category', 'entity', 'aliases', 'operation', 'target')})
        row['legacy_index'] = prior
        row['classification_status'] = 'legacy_search_labels_not_game_identity'
        row['source'] = source
        # API의 heading.attrs.id는 null이다. 이전 자동 생성 #slug를 실제 앵커로 보장하지 않는다.
        row['source_url'] = source['page_url']
        row['source_text_sha256'] = hashlib.sha256(row['original_text'].encode()).hexdigest()
        row['details_ko'] = prior.get('details_ko')
        row['interpretation_status'] = 'source_text_available_prior_summary_retained_not_reverified'
        row['client_status'] = 'UNVERIFIED'
        row['metrics'] = []
        row['legacy_metrics_status'] = 'unverified_candidates_not_current_values'

    by_id = {r['id']: r for r in rows}
    for prior in old['entries']:
        if prior['ordinal'] is not None:
            continue
        positions = [1] if prior['id'] == 'context:1' else [26, 28]
        blocks = [{'pointer': f'/data/content/content/{i}', 'kind': 'paragraph',
                   'text': text(original['data']['content']['content'][i])} for i in positions]
        row = {**{k: prior.get(k) for k in ('id', 'section', 'ordinal', 'category', 'entity', 'aliases', 'operation', 'target')},
               'parent': None, 'source_pointer': blocks[0]['pointer'], 'original_blocks': blocks,
               'original_text': '\n'.join(b['text'] for b in blocks), 'subsection_context': None,
               'source': source, 'source_url': source['page_url'], 'legacy_index': prior,
               'classification_status': 'legacy_search_labels_not_game_identity',
               'interpretation_status': 'source_text_available_numeric_model_not_verified',
               'client_status': 'UNVERIFIED', 'details_ko': prior.get('details_ko'), 'metrics': [],
               'legacy_metrics_status': 'unverified_candidates_not_current_values'}
        row['source_text_sha256'] = hashlib.sha256(row['original_text'].encode()).hexdigest()
        rows.append(row); by_id[row['id']] = row

    # 직접 확인한 대표 해석만 추가한다. 나머지 과거 한국어·수치 후보는 legacy_index에 남긴다.
    reviewed = {
        'tactician:1': 'Whoever Pays Best: 스킬이 최대 Glory의 두 배까지 저장할 수 있다는 공지다. 배너 설치 수 무제한은 기본 동작이 되어 이 전직의 별도 효과에서 제거된다고 기재됐다.',
        'gemling-legionnaire:2': 'Advanced Thaumaturgy의 추가 Quality, 20 Quality 기준: 토템 생명력 50% 증가에서 활성 토템당 공격 속도 6% 증가로 효과 종류가 바뀐다고 기재됐다. 같은 공격 속도 수치의 50→6 변화가 아니다.',
        'updated-patch-notes:6': '정정문은 Vow of Noama를 Vow of Noama로 개명했다고 동일 이름을 반복한다. 연결된 본문은 The Dancing Mirage 아래 Vow of Noama로의 개명을 적고 있어 두 근거를 분리한다. 정정문을 임의로 고치지 않는다.',
    }
    for key, summary in reviewed.items():
        by_id[key]['details_ko'] = summary
        by_id[key]['interpretation_status'] = 'representative_source_read_not_game_verified'

    for row in rows:
        row['source_name_change'] = source_rename(row, by_id)
        row['historical_candidates'] = historical[row['id']]
        row['source_wording_flags'] = [m.group(0) for m in re.finditer(r'(?i)previously|no longer|renamed|now|added|removed|existing (?:items|versions)', row['original_text'])]
        ancestors = []
        p = row['parent']
        while p:
            if p in ancestors:
                raise ValueError('원문 부모 순환')
            ancestors.append(p); p = by_id[p]['parent']
        row['ancestor_ids'] = list(reversed(ancestors))
        row['child_ids'] = [r['id'] for r in rows if r['parent'] == row['id']]
        row['context_pointers'] = [c['pointer'] for c in contexts if c['section'] == row['section'] and c['kind'] == 'paragraph']
        parent_text = ' '.join(by_id[p]['original_text'] for p in row['ancestor_ids'])
        section_text = ' '.join(c['text'] or '' for c in contexts if c['pointer'] in row['context_pointers'])
        row['search_terms'] = ' '.join(str(s) for s in [row['id'], row['source_pointer'], row['section'],
                            row['entity'] or '', ' '.join(row['aliases'] or []), row['details_ko'] or '',
                            row['original_text'], parent_text, section_text,
                            row['legacy_index'].get('search_terms', ''),
                            ' '.join(c['entity_id'] for c in row['historical_candidates'])]).casefold()
        # 과거 정정 대상은 검색 참고 관계다. 원문은 숫자 행 ID를 제공하지 않는다.
        row['correction_link'] = None
        if row.get('target'):
            target = by_id.get(row['target'])
            row['correction_link'] = {'target_id': row['target'],
                                     'status': 'source_wording_candidate_not_game_identity',
                                     'origin': 'prior_index_target',
                                     'source_text': row['original_text'],
                                     'target_text': target['original_text'] if target else None}
            if not target:
                diagnostics.append({'kind': 'missing_correction_target', 'id': row['id'], 'target': row['target']})

    # 문구가 충돌하는 실제 대표 사례. 공지 자체의 상충을 게임 규칙으로 해결하지 않는다.
    source_issues = [
        {'kind':'source_name_revision_conflict', 'ids':['unique-items:213','unique-items:214','updated-patch-notes:6'],
         'meaning_ko':'본문은 The Dancing Mirage 아래 Vow of Noama로 개명, 정정문은 Vow of Noama 이름을 반복한다. 원문별로 보존하고 기존 항목을 병합하지 않는다.'},
        {'kind':'source_cross_section_name_conflict', 'ids':['crossbow-skill-changes:10','microtransaction-changes:4'],
         'meaning_ko':'스킬과 꾸미기 절의 Galvanic Shards/Shockburst Shards 개명 방향이 반대로 기재돼 있다. 서로 다른 맥락을 자동 통합하지 않는다.'},
        {'kind':'source_cross_section_name_conflict', 'ids':['crossbow-skill-changes:19','microtransaction-changes:5'],
         'meaning_ko':'스킬과 꾸미기 절의 Shockburst Rounds/Galvanic Rounds 개명 방향이 반대로 기재돼 있다. 후속 공식 정정 확인이 필요하다.'},
    ]
    for issue in source_issues:
        issue['evidence'] = [{'id':i,'pointer':by_id[i]['source_pointer'],'text':by_id[i]['original_text']} for i in issue['ids']]
    for row in rows:
        row['source_issues'] = [issue for issue in source_issues if row['id'] in issue['ids']]

    categories = collections.Counter(r['category'] for r in rows if r['ordinal'] is not None)
    return {**{k: v for k, v in old.items() if k not in ('entries', 'section_metadata')},
            'schema_version': 2, 'status': STATUS, 'corpus_status': 'AUDITED_PARTIAL',
            'notice_rows': len(old_ids), 'context_rows': len(rows)-len(old_ids),
            'coverage_kind': 'official_notice_list_items_not_unique_game_records',
            'source': source, 'source_sections': headings, 'source_context': contexts,
            'section_metadata': {h['id']: {**old['section_metadata'].get(h['id'], {}),
                                          'title': h['title'], 'pointer': h['pointer'],
                                          'source_rows': sum(r['section'] == h['id'] and r['ordinal'] is not None for r in rows)} for h in headings},
            'category_counts': dict(categories), 'diagnostics': diagnostics, 'source_issues': source_issues, 'entries': rows}


def write_database(file, data):
    file.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(file) as db:
        db.executescript('''DROP TABLE IF EXISTS notice_changes; DROP TABLE IF EXISTS sections;
        DROP TABLE IF EXISTS meta; DROP TABLE IF EXISTS source_context;
        CREATE TABLE meta(key TEXT PRIMARY KEY,value TEXT NOT NULL);
        CREATE TABLE sections(section TEXT PRIMARY KEY,display_name TEXT,expected_rows INTEGER,official_fingerprint TEXT);
        CREATE TABLE notice_changes(id TEXT PRIMARY KEY,section TEXT,ordinal INTEGER,category TEXT,entity TEXT,
        operation TEXT,source_url TEXT,source_basis TEXT,details_ko TEXT,interpretation_status TEXT,client_status TEXT,
        search_terms TEXT,payload_json TEXT,UNIQUE(section,ordinal));
        CREATE TABLE source_context(pointer TEXT PRIMARY KEY,payload_json TEXT NOT NULL);''')
        for key, value in data.items():
            if key not in ('entries', 'source_context'):
                db.execute('INSERT INTO meta VALUES (?,?)', (key, json.dumps(value, ensure_ascii=False)))
        for key, value in data['section_metadata'].items():
            db.execute('INSERT INTO sections VALUES (?,?,?,?)', (key, value['title'], value['source_rows'], value.get('official_fingerprint')))
        for row in data['entries']:
            db.execute('INSERT INTO notice_changes VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)',
                       tuple(row.get(k) for k in ('id','section','ordinal','category','entity','operation','source_url'))+
                       ('stored_official_json_pointer',)+tuple(row.get(k) for k in ('details_ko','interpretation_status','client_status','search_terms'))+
                       (json.dumps(row, ensure_ascii=False),))
        for row in data['source_context']:
            db.execute('INSERT INTO source_context VALUES (?,?)', (row['pointer'], json.dumps(row, ensure_ascii=False)))


def write_html(file, data):
    embedded = json.dumps({'rows':data['entries'], 'meta':{'source':data['source'],'status':data['status']},
                          'contexts':{r['pointer']:r for r in data['source_context']}},ensure_ascii=False).replace('<','\\u003c')
    common = (ROOT/'scripts/release_query.cjs').read_text(encoding='utf8').replace('module.exports={search,markdown};','const reference={search,markdown};')
    page = '''<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>PoE2 1.0.0 공식 공지 변경층</title><style>
body{max-width:1100px;margin:auto;padding:24px;font:16px/1.6 system-ui;color:#e7e5e1;background:#191e24}
input,select,button{font:inherit;padding:8px;background:#252d38;color:inherit;border:1px solid #697480;margin:4px}
input{width:45%}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit}article{border-top:1px solid #697480;padding:10px 0}a{color:#9cdbf4}
</style><h1>PoE2 1.0.0 공식 공지 변경층</h1>
<p>기존 코퍼스는 보존합니다. 공지 미언급은 1.0 동일 확인이 아닙니다. AUDITED_PARTIAL · 출시 클라이언트 미검증.</p>
<p>원문 문구·공지 행 ID·확보된 이름/별칭으로 검색합니다. 영문 원문 전체와 부모 조건을 제공합니다. 한국어 전체 번역은 없습니다.</p>
<input id="query" aria-label="검색어" placeholder="Glory / tactician:1 / 포대 쇠뇌"><select id="category" aria-label="분야"></select><select id="operation" aria-label="유형"></select>
<p id="counts" aria-live="polite"></p><button id="prev">이전 40개</button><button id="next">다음 40개</button><main id="rows"></main>
<script type="application/json" id="data">__DATA__</script><script>__COMMON__
const $=id=>document.getElementById(id), data=JSON.parse($('data').textContent);
function option(id,value,label){const o=document.createElement('option');o.value=value;o.textContent=label;$(id).append(o);}
for(const k of ['category','operation']){option(k,'','전체 '+(k==='category'?'분야':'변경 유형'));for(const v of [...new Set(data.rows.map(r=>r[k]))].sort())option(k,v,v);}
let offset=0;
function render(){
 const result=reference.search(data.rows,data.meta,data.contexts,$('query').value,{category:$('category').value||null,operation:$('operation').value||null,offset,limit:40});
 $('counts').textContent=`상태 ${result.search_status} · 전체 ${result.total} · 표시 ${result.shown} · 생략 ${result.omitted} (고유 게임 항목 수 아님)`;
 $('prev').disabled=offset===0;$('next').disabled=offset+40>=result.total;
 $('rows').replaceChildren(...result.rows.map(r=>{const article=document.createElement('article'),pre=document.createElement('pre');
 pre.textContent=reference.markdown({...result,rows:[r]}).split('\\n').slice(7).join('\\n');article.append(pre);
 const a=document.createElement('a');a.href=r.source.path;a.textContent='저장 공식 원본 JSON 열기 · pointer '+r.source_pointer;article.append(a);return article;}));
}
for(const id of ['query','category','operation'])$(id).addEventListener(id==='query'?'input':'change',()=>{offset=0;render();});
$('prev').addEventListener('click',()=>{offset=Math.max(0,offset-40);render();});$('next').addEventListener('click',()=>{offset+=40;render();});render();
</script></html>'''
    file.write_text(page.replace('__DATA__',embedded).replace('__COMMON__',common),encoding='utf8')


def main():
    p = argparse.ArgumentParser(); p.add_argument('--output-root', type=Path, default=ROOT); a = p.parse_args()
    data = build()
    out = a.output_root
    (out/'patches').mkdir(parents=True, exist_ok=True)
    (out/'patches/patch_1_0_0_delta.json').write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf8')
    write_database(out/'db/poe2_1_0_0_reference.sqlite', data)
    write_html(out/'1.0.0 변경 목록.html', data)
    (out/'docs').mkdir(parents=True, exist_ok=True)
    with (out/'docs/1.0.0-변경목록.csv').open('w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f); w.writerow(['공지 행 ID','분야(색인)','절','부모 행','대상(색인)','영문 원문','확인한 한국어 요약','원본 파일','JSON pointer','수집 UTC','버전 상태','해석 상태'])
        for r in data['entries']:
            w.writerow([r['id'],r['category'],r['section'],r['parent'],r['entity'],r['original_text'],r['details_ko'],
                        data['source']['path'],r['source_pointer'],data['source']['collected_at_utc'],data['source']['version_status'],r['interpretation_status']])
    print(json.dumps({'notice_rows': data['notice_rows'], 'context_rows': data['context_rows'], 'headings':len(data['source_sections']),
                      'context_blocks':len(data['source_context']), 'diagnostics': data['diagnostics']}, ensure_ascii=False))


if __name__ == '__main__':
    main()
