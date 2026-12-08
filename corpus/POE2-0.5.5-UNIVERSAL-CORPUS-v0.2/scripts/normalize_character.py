"""고정 공식 export의 무손실 공통 정규화. 네트워크/DB/대체 적용 없음."""
import argparse
import copy
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROBE = ROOT / 'research/character_source_probe'
OUT = ROOT / 'derived/character_system'
COMMIT = 'bd87e6512c92b868542eddfb1ba4ea8b6dc2da36'
AREAS = ('classes', 'ascendancies', 'nodes', 'groups', 'edges', 'skillOverrides', 'jewelSlots')

def load(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))

def save(p, value):
    p = Path(p); p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def esc(k):
    return str(k).replace('~', '~0').replace('/', '~1')

def walk(value, pointer=''):
    yield pointer, value
    if isinstance(value, (dict, list)):
        for key, child in (value.items() if isinstance(value, dict) else enumerate(value)):
            yield from walk(child, pointer + '/' + esc(key))

def read_input():
    manifest = load(PROBE / 'manifest.json')
    url = f'https://raw.githubusercontent.com/grindinggear/poe2-skilltree-export/{COMMIT}/data.json'
    source = next(r for r in manifest if r['request_url'] == url)
    blob = (PROBE / source['path']).read_bytes()
    sha256 = hashlib.sha256(blob).hexdigest()
    git_blob = hashlib.sha1(b'blob ' + str(len(blob)).encode() + b'\0' + blob).hexdigest()
    if sha256 != source['sha256'] or len(blob) != source['bytes']:
        raise ValueError('입력 바이트 SHA-256/크기 불일치')
    api = 'https://api.github.com/repos/grindinggear/poe2-skilltree-export/'
    def evidence(suffix):
        record = next(r for r in manifest if r['request_url'] == api + suffix)
        path = PROBE / record['path']
        if digest(path) != record['sha256'] or path.stat().st_size != record['bytes']:
            raise ValueError('출처 증거 바이트 불일치')
        return load(path)
    entry = next(r for r in evidence('contents?ref=' + COMMIT) if r['path'] == 'data.json')
    commit = evidence('commits/' + COMMIT)
    if git_blob != entry['sha'] or commit['sha'] != COMMIT or commit['commit']['message'] != '0.5.5':
        raise ValueError('고정 커밋/버전 라벨/Git blob 증거 불일치')
    return json.loads(blob), dict(commit=COMMIT, version_status='commit_labeled_0.5.5',
        sha256=sha256, git_blob_sha1=git_blob, bytes=len(blob),
        local_path=(PROBE / source['path']).relative_to(ROOT).as_posix(), manifest=source)

def rid(pointer):
    return COMMIT + ':' + pointer

def normalize(data, source):
    records = {a: [] for a in AREAS}
    def add(area, pointer, key, raw):
        r = dict(record_id=rid(pointer), pointer=pointer, source_key=key, raw=copy.deepcopy(raw))
        if isinstance(raw, dict):
            r['identifiers'] = {f: raw[f] for f in ('skill', 'id', 'name') if f in raw}
        records[area].append(r)
    for area in AREAS:
        if area == 'ascendancies':
            for i, cl in enumerate(data['classes']):
                for j, asc in enumerate(cl.get('ascendancies', [])):
                    add(area, f'/classes/{i}/ascendancies/{j}', j, asc)
        else:
            value = data[area]
            for k, v in (value.items() if isinstance(value, dict) else enumerate(value)):
                add(area, '/' + area + '/' + esc(k), k, v)
    # 최상위의 미해석 필드도 위치·값·자료형 그대로 재조립한다.
    envelope = dict(top_level_order=list(data), containers={a: type(data[a]).__name__ for a in AREAS if a != 'ascendancies'},
                    other_fields={k: copy.deepcopy(v) for k, v in data.items() if k not in AREAS})
    declarations = defaultdict(list)
    for r in records['ascendancies']:
        declarations[r['raw'].get('id')].append(r['pointer'])
    relations = []
    def resolve(value, areas):
        candidates = []
        for area in areas:
            if area == 'ascendancies':
                candidates += declarations.get(value, [])
            elif area == 'classes':
                if type(value) is int and 0 <= value < len(data['classes']):
                    candidates.append('/classes/' + str(value))
            elif area == 'edges':
                if type(value) is int and 0 <= value < len(data['edges']):
                    candidates.append('/edges/' + str(value))
            elif str(value) in data[area]:
                candidates.append('/' + area + '/' + esc(value))
        return dict(reference_value=value, searched_areas=list(areas),
                    candidates=[dict(pointer=p, record_id=rid(p), area=('ascendancies' if '/ascendancies/' in p else p.split('/')[1])) for p in candidates],
                    status='resolved_reference' if len(candidates) == 1 else 'unresolved_reference' if not candidates else 'multiple_candidates')
    def relation(kind, owner, pointer, value, areas):
        relations.append(dict(relation_id=rid(pointer) + ':' + kind, kind=kind, owner_pointer=owner,
                              owner_record_id=rid(owner), pointer=pointer, target=resolve(value, areas)))
    for r in records['ascendancies']:
        relation('class_ascendancy', r['pointer'].split('/ascendancies/')[0], r['pointer'], r['raw'].get('id'), ['ascendancies'])
    for area in ('nodes', 'skillOverrides'):
        for r in records[area]:
            p, n = r['pointer'], r['raw']
            for field, target in [('group', ['groups']), ('ascendancyId', ['ascendancies'])]:
                if field in n:
                    relation(field, p, p + '/' + field, n[field], target)
            for field, targets in [('classStartIndex', ['classes']), ('out', ['nodes']), ('in', ['nodes']), ('edges', ['edges'])]:
                for i, v in enumerate(n.get(field, [])):
                    relation(field, p, f'{p}/{field}/{i}', v, targets)
    for r in records['groups']:
        for i, v in enumerate(r['raw'].get('nodes', [])):
            relation('group_member', r['pointer'], r['pointer'] + f'/nodes/{i}', v, ['nodes'])
    for r in records['edges']:
        for field in ('from', 'to'):
            relation('edge_' + field, r['pointer'], r['pointer'] + '/' + field, r['raw'][field], ['nodes'])
    for r in records['jewelSlots']:
        relation('jewel_slot', r['pointer'], r['pointer'], r['raw'], ['nodes'])
    owners = []
    for pointer, value in walk(data):
        if pointer.endswith('/overridePairs'):
            owner = pointer.rsplit('/', 1)[0]
            owners.append(dict(pointer=pointer, owner_pointer=owner, raw_type=type(value).__name__, count=len(value)))
            if not isinstance(value, dict):
                if value != []:
                    raise ValueError('지원하지 않는 overridePairs 구조: ' + pointer)
                continue
            for order, (old, new) in enumerate(value.items()):
                p = pointer + '/' + esc(old)
                relations.append(dict(relation_id=rid(p) + ':override', kind='override', owner_pointer=owner,
                    owner_record_id=rid(owner), pointer=p, order=order,
                    original=resolve(old, ['nodes', 'skillOverrides']),
                    replacement=resolve(new, ['nodes', 'skillOverrides'])))
    reverse = defaultdict(list)
    for rel in relations:
        for side in ('target', 'original', 'replacement'):
            for candidate in rel.get(side, {}).get('candidates', []):
                reverse[candidate['record_id']].append(dict(relation_id=rel['relation_id'], side=side))
    class_index = []
    for r in records['classes']:
        p = r['pointer']
        asc = []
        for a in records['ascendancies']:
            if a['pointer'].startswith(p + '/ascendancies/'):
                asc.append(dict(record_id=a['record_id'], nodes=[n['record_id'] for n in records['nodes'] if n['raw'].get('ascendancyId') == a['raw'].get('id')],
                    skillOverrides=[n['record_id'] for n in records['skillOverrides'] if n['raw'].get('ascendancyId') == a['raw'].get('id')]))
        class_index.append(dict(record_id=r['record_id'], starts=[n['record_id'] for n in records['nodes'] if r['source_key'] in n['raw'].get('classStartIndex', [])], ascendancies=asc))
    result = dict(status='AUDITED_PARTIAL', source=source, envelope=envelope, records=records,
                  override_containers=owners, relations=relations, reverse_index=dict(reverse), class_index=class_index)
    result['exceptions'] = exceptions(data, relations, records)
    return result

def exceptions(data, relations, records):
    issues = []
    def add(kind, pointer, value, reason, **extra):
        issues.append(dict(kind=kind, pointer=pointer, value=value, reason=reason, **extra))
    for r in relations:
        for side in ('target', 'original', 'replacement'):
            if side in r and r[side]['status'] != 'resolved_reference':
                add(r[side]['status'], r['pointer'], r[side]['reference_value'],
                    '원본 명시 참조의 후보 부재 또는 복수 후보; 사용 불가를 의미하지 않음',
                    relation_id=r['relation_id'], side=side, searched_areas=r[side]['searched_areas'], candidates=r[side]['candidates'])
    for i, e in enumerate(data['edges']):
        a, b = str(e['from']), str(e['to']); p = '/edges/' + str(i)
        if a == b:
            add('self_loop', p, e, '원본 self-loop 보존')
        for k, field, expected in ((a, 'out', b), (b, 'in', a)):
            if k in data['nodes'] and expected not in data['nodes'][k].get(field, []):
                add('edge_adjacency_missing', p, dict(node=k, field=field, expected=expected), '원본 간선과 인접 배열의 비대칭 보존')
        for k in dict.fromkeys((a, b)):
            if k in data['nodes'] and i not in data['nodes'][k].get('edges', []):
                add('edge_index_missing', p, dict(node=k, index=i), '원본 노드 간선 인덱스 부재')
    pairs = defaultdict(list)
    for i, e in enumerate(data['edges']):
        pairs[(str(e['from']), str(e['to']))].append(i)
    for pair, indexes in pairs.items():
        if len(indexes) > 1:
            add('duplicate_edge', '/edges', dict(pair=list(pair), indexes=indexes), '동일 방향 원본 간선 중복 보존')
    for k, n in data['nodes'].items():
        for index, count in Counter(n.get('edges', [])).items():
            if count > 1:
                add('duplicate_node_edge_index', '/nodes/' + esc(k) + '/edges', dict(index=index, count=count), '원본 배열 중복 보존')
    used = {c['pointer'] for r in relations if r['kind'] == 'override' for side in ('original', 'replacement') for c in r[side]['candidates']}
    for r in records['skillOverrides']:
        if r['pointer'] not in used:
            add('unreferenced_override', r['pointer'], r['source_key'], 'overridePairs 미참조; 사용 불가 판정 아님')
    return issues

def reconstruct(n):
    r, env = n['records'], n['envelope']; values = copy.deepcopy(env['other_fields'])
    for area, kind in env['containers'].items():
        values[area] = {x['source_key']: copy.deepcopy(x['raw']) for x in r[area]} if kind == 'dict' else [copy.deepcopy(x['raw']) for x in r[area]]
    return {key: values[key] for key in env['top_level_order']}

def write_outputs(n, out):
    save(out / 'normalized.json', n)
    save(out / 'relations.json', dict(source=n['source'], relations=n['relations'], reverse_index=n['reverse_index'], class_index=n['class_index']))
    save(out / 'unresolved.json', dict(status='AUDITED_PARTIAL', exceptions=n['exceptions']))
    lines = ['# 공식 Character System 공통 정규화', '', 'AUDITED_PARTIAL · commit_labeled_0.5.5', '',
             '공식 원본의 출처 레코드 수이며 게임 내 사용 가능 수가 아니다. 대체 레이어는 적용하지 않았다.', '']
    lines += [f'- {a}: {len(rows):,} 출처 레코드' for a, rows in n['records'].items()]
    lines += ['', '## 클래스·전직 색인', '']
    for cl in n['records']['classes']:
        raw = cl['raw']; lines.append(f"- `{cl['pointer']}` {raw.get('name')}: " + ', '.join(str(a.get('name')) + ' (`' + str(a.get('id')) + '`)' for a in raw.get('ascendancies', [])))
    for title, rows in [('일반 노드', [r for r in n['records']['nodes'] if r['source_key'] != 'root' and not r['raw'].get('ascendancyId')]),
                        ('전직 노드', [r for r in n['records']['nodes'] if r['raw'].get('ascendancyId')]), ('대체 레코드', n['records']['skillOverrides'])]:
        lines += ['', '## ' + title, '', f'{len(rows):,}개. 이름 중복·빈 이름·null id를 제거하지 않았다. 전체 위치는 normalized.json의 records에 있다.', '']
        for r in rows[:3]:
            lines.append(f"- `{r['pointer']}` · 내부 ID `{r['raw'].get('id')}` · 이름 {r['raw'].get('name')}")
    lines += ['', '## override 소유 범위', ''] + [f"- `{r['pointer']}`: {r['count']}쌍, 원문 {r['raw_type']}" for r in n['override_containers']]
    lines += ['', '미해결 참조·root 예외·self-loop·미참조 대체 레코드는 unresolved.json에 정확한 위치로 보존한다.',
              'stats는 표시 문자열이다. 한국어 전수 대응·조회 연결·대체 적용·게임 규칙 검증은 후속 작업이다.']
    (out / 'INDEX.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')

def main():
    p = argparse.ArgumentParser(description=__doc__); p.add_argument('--output', type=Path, default=OUT); args = p.parse_args()
    data, source = read_input(); n = normalize(data, source); write_outputs(n, args.output)
    print(json.dumps(dict(status='PASS', records={k: len(v) for k,v in n['records'].items()}, relations=len(n['relations']),
        override_pairs=sum(r['kind']=='override' for r in n['relations']), exceptions=dict(Counter(e['kind'] for e in n['exceptions']))), ensure_ascii=False))

if __name__ == '__main__':
    main()
