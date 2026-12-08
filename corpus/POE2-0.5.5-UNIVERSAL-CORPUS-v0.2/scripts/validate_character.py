"""공식 원문에서 독립적으로 참조/예외를 재산출하는 오프라인 검증기."""
import argparse
import json
from collections import Counter, defaultdict
import normalize_character as n

def same(a, b):
    # bool/int, float/int, 객체 순서까지 검사한다.
    return json.dumps(a, ensure_ascii=False, separators=(',', ':')) == json.dumps(b, ensure_ascii=False, separators=(',', ':'))

def check(ok, message):
    if not ok:
        raise ValueError(message)

def validate(value, data, source):
    check(same(value['source'], source), '출처 불일치')
    check(same(n.reconstruct(value), data), '전체 원문 재조립 불일치')
    locations = dict(n.walk(data))
    records = {}
    expected_areas = {a: [] for a in n.AREAS}
    for a in n.AREAS:
        if a == 'ascendancies':
            for i, cl in enumerate(data['classes']):
                expected_areas[a] += [(f'/classes/{i}/ascendancies/{j}', j) for j in range(len(cl.get('ascendancies', [])))]
        else:
            expected_areas[a] = [(f'/{a}/' + n.esc(k), k) for k in (data[a] if isinstance(data[a], dict) else range(len(data[a])))]
        check([(r['pointer'], r['source_key']) for r in value['records'][a]] == expected_areas[a], '행 위치/순서 누락: ' + a)
        for r in value['records'][a]:
            p = r['pointer']; raw = locations[p]
            check(same(r['raw'], raw), '레코드 원문 불일치: ' + p)
            check(r['record_id'] == n.rid(p), '레코드 ID 불일치')
            if isinstance(raw, dict):
                check(same(r['identifiers'], {f: raw[f] for f in ('skill','id','name') if f in raw}), '식별 필드 불일치')
            records[p] = r
    asc = defaultdict(list)
    for p, _ in expected_areas['ascendancies']:
        asc[locations[p].get('id')].append(p)
    def target(v, areas):
        ps = []
        for a in areas:
            if a == 'ascendancies':
                ps.extend(asc.get(v, []))
            elif a in ('classes', 'edges'):
                if type(v) is int and v in range(len(data[a])):
                    ps.append('/' + a + '/' + str(v))
            elif str(v) in data[a]:
                ps.append('/' + a + '/' + n.esc(v))
        return dict(reference_value=v, searched_areas=areas,
            candidates=[dict(pointer=p, record_id=n.rid(p), area='ascendancies' if '/ascendancies/' in p else p.split('/')[1]) for p in ps],
            status=('unresolved_reference' if not ps else 'resolved_reference' if len(ps)==1 else 'multiple_candidates'))
    expected = []
    # 원본 pointer의 구조를 기준으로 검사 집합을 만든다. 생산 관계 목록을 입력으로 쓰지 않는다.
    for p, v in locations.items():
        parts = p.split('/')[1:]
        spec = None
        if len(parts)==4 and parts[0]=='classes' and parts[2]=='ascendancies':
            spec = ('class_ascendancy', '/classes/'+parts[1], v.get('id'), ['ascendancies'])
        elif len(parts)==3 and parts[0] in ('nodes','skillOverrides') and parts[2] in ('group','ascendancyId'):
            spec = (parts[2], '/'+ '/'.join(parts[:2]), v, ['groups'] if parts[2]=='group' else ['ascendancies'])
        elif len(parts)==4 and parts[0] in ('nodes','skillOverrides') and parts[2] in ('classStartIndex','out','in','edges'):
            spec = (parts[2], '/'+ '/'.join(parts[:2]), v, [{'classStartIndex':'classes','out':'nodes','in':'nodes','edges':'edges'}[parts[2]]])
        elif len(parts)==4 and parts[0]=='groups' and parts[2]=='nodes':
            spec = ('group_member', '/groups/'+parts[1], v, ['nodes'])
        elif len(parts)==3 and parts[0]=='edges' and parts[2] in ('from','to'):
            spec = ('edge_'+parts[2], '/edges/'+parts[1], v, ['nodes'])
        elif len(parts)==2 and parts[0]=='jewelSlots':
            spec = ('jewel_slot', p, v, ['nodes'])
        if spec:
            kind, owner, raw, areas = spec
            expected.append(dict(relation_id=n.rid(p)+':'+kind, kind=kind, owner_pointer=owner, owner_record_id=n.rid(owner), pointer=p, target=target(raw, areas)))
    containers=[]
    for p, raw in locations.items():
        if p.endswith('/overridePairs'):
            owner=p.rsplit('/',1)[0]
            containers.append(dict(pointer=p, owner_pointer=owner, raw_type=type(raw).__name__, count=len(raw)))
            for i,(old,new) in enumerate(raw.items() if isinstance(raw,dict) else []):
                q=p+'/'+n.esc(old)
                expected.append(dict(relation_id=n.rid(q)+':override', kind='override', owner_pointer=owner, owner_record_id=n.rid(owner), pointer=q, order=i,
                                     original=target(old,['nodes','skillOverrides']), replacement=target(new,['nodes','skillOverrides'])))
    check(same(containers,value['override_containers']), 'override 소유자/빈 컨테이너 불일치')
    byid={r['relation_id']:r for r in expected}
    actual={r['relation_id']:r for r in value['relations']}
    check(len(actual)==len(value['relations'])==len(expected), '관계 누락/중복')
    check(actual.keys()==byid.keys(), '관계 위치 누락')
    for key,r in byid.items():
        check(same(actual[key],r), '관계 소유자/대상/근거 불일치: '+key)
    reverse=defaultdict(list)
    # 실제 순서를 유지하되 모든 관계 자체는 위에서 원본과 대조 완료.
    for r in value['relations']:
        for side in ('target','original','replacement'):
            for c in r.get(side,{}).get('candidates',[]):
                reverse[c['record_id']].append(dict(relation_id=r['relation_id'],side=side))
    check(dict(reverse)==value['reverse_index'], '역색인 불일치')
    class_index=[]
    for i,cl in enumerate(data['classes']):
        cp='/classes/'+str(i); children=[]
        for j,a in enumerate(cl.get('ascendancies',[])):
            children.append(dict(record_id=n.rid(cp+'/ascendancies/'+str(j)),
                nodes=[n.rid('/nodes/'+k) for k,v in data['nodes'].items() if v.get('ascendancyId')==a.get('id')],
                skillOverrides=[n.rid('/skillOverrides/'+k) for k,v in data['skillOverrides'].items() if v.get('ascendancyId')==a.get('id')]))
        class_index.append(dict(record_id=n.rid(cp), starts=[n.rid('/nodes/'+k) for k,v in data['nodes'].items() if i in v.get('classStartIndex',[])],ascendancies=children))
    check(same(class_index,value['class_index']), '클래스 색인 불일치')
    issues=[]
    def issue(kind,p,v,reason,**extra):
        issues.append(dict(kind=kind,pointer=p,value=v,reason=reason,**extra))
    for r in expected:
        for side in ('target','original','replacement'):
            if side in r and len(r[side]['candidates'])!=1:
                t=r[side]
                issue(t['status'],r['pointer'],t['reference_value'],'원본 명시 참조의 후보 부재 또는 복수 후보; 사용 불가를 의미하지 않음',
                    relation_id=r['relation_id'],side=side,searched_areas=t['searched_areas'],candidates=t['candidates'])
    edge_pairs=defaultdict(list)
    for i,e in enumerate(data['edges']):
        p='/edges/'+str(i); a,b=str(e['from']),str(e['to']);edge_pairs[(a,b)].append(i)
        if a==b:issue('self_loop',p,e,'원본 self-loop 보존')
        for k,field,other in [(a,'out',b),(b,'in',a)]:
            if k in data['nodes'] and other not in data['nodes'][k].get(field,[]):
                issue('edge_adjacency_missing',p,dict(node=k,field=field,expected=other),'원본 간선과 인접 배열의 비대칭 보존')
        for k in sorted({a,b}):
            if k in data['nodes'] and i not in data['nodes'][k].get('edges',[]):
                issue('edge_index_missing',p,dict(node=k,index=i),'원본 노드 간선 인덱스 부재')
    for pair,ii in edge_pairs.items():
        if len(ii)>1:issue('duplicate_edge','/edges',dict(pair=list(pair),indexes=ii),'동일 방향 원본 간선 중복 보존')
    for k,v in data['nodes'].items():
        indices=v.get('edges',[])
        for i in dict.fromkeys(indices):
            if indices.count(i)>1:issue('duplicate_node_edge_index','/nodes/'+n.esc(k)+'/edges',dict(index=i,count=indices.count(i)),'원본 배열 중복 보존')
    referenced=set()
    for r in expected:
        if r['kind']=='override':
            for side in ('original','replacement'):
                referenced.update(c['pointer'] for c in r[side]['candidates'])
    for k in data['skillOverrides']:
        p='/skillOverrides/'+n.esc(k)
        if p not in referenced:issue('unreferenced_override',p,k,'overridePairs 미참조; 사용 불가 판정 아님')
    canonical=lambda rows:Counter(json.dumps(r,sort_keys=True,ensure_ascii=False) for r in rows)
    check(canonical(issues)==canonical(value['exceptions']), '예외 누락/추가/근거 불일치')
    return dict(status='PASS',records={a:len(v) for a,v in value['records'].items()},relations=len(expected),exceptions=dict(Counter(i['kind'] for i in issues)),
                input_sha256=source['sha256'],git_blob_sha1=source['git_blob_sha1'],full_json_reconstructed=True)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--input',type=n.Path,default=n.OUT/'normalized.json');args=p.parse_args()
    try:
        data,source=n.read_input(); value=n.load(args.input);result=validate(value,data,source)
        if args.input.name=='normalized.json':
            rp=args.input.parent/'relations.json';up=args.input.parent/'unresolved.json'
            check(same(n.load(rp),{k:value[k] for k in ('source','relations','reverse_index','class_index')}),'관계 파일 불일치')
            check(same(n.load(up),dict(status='AUDITED_PARTIAL',exceptions=value['exceptions'])),'미해결 파일 불일치')
        print(json.dumps(result,ensure_ascii=False))
    except (ValueError,KeyError,TypeError,IndexError) as e:
        print(json.dumps(dict(status='FAIL',error=str(e)),ensure_ascii=False));raise SystemExit(1)

if __name__=='__main__':main()
