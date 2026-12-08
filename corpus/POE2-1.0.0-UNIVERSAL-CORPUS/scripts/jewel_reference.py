"""저장 0.5 Jewels wrapper의 미제공 하위 자료 읽기층. 네트워크/DB 쓰기 없음."""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = 'raw/gemling_table/jewels.json'
OUTPUT = ROOT / 'derived/jewel_reference/index.json'
NOTICE = ('저장 baseline 0.5 하위 자료입니다. cluster 및 timeless의 현재 PoE2 적용 여부는 미확정입니다. '
          '이름·ID 문자열은 다른 snapshot의 효과·버전 동일성을 인증하지 않습니다. '
          '빈 값은 효과 없음이 아니며 timeless node_count는 노드 원문 확보 수가 아닙니다.')

def leaves(value, pointer):
    if isinstance(value, dict):
        for k, v in value.items():
            yield from leaves(v, pointer + '/' + str(k).replace('~','~0').replace('/','~1'))
    elif isinstance(value, list):
        for i, v in enumerate(value):
            yield from leaves(v, pointer + '/' + str(i))
    elif isinstance(value, str):
        yield pointer, value

def build():
    raw = (ROOT/SOURCE).read_bytes()
    original = json.loads(raw)
    manifest = json.loads((ROOT/'snapshot_manifest.json').read_text(encoding='utf8'))
    source = next(r for r in manifest['records'] if r.get('path','').replace('\\','/') == SOURCE)
    assert hashlib.sha256(raw).hexdigest() == source['sha256']
    rows = []
    for category in ('cluster', 'crafted_mods', 'timeless'):
        value = original[category]
        entries = enumerate(value) if isinstance(value,list) else [(None,value)]
        for i, v in entries:
            pointer = '/' + category + ('' if i is None else '/' + str(i))
            rows.append({'record_id':'jewels:0.5:'+pointer, 'pointer':pointer,
                         'category':category,'raw_value':v})
    data = {'status':'AUDITED_PARTIAL','notice_ko':NOTICE,'version':original['version'],
            'source':{**source,'path':SOURCE,'declared_source':original['source'],
                      'version_status':'baseline_0.5','version_certification':'unconfirmed'},
            'records':rows,
            'existing_read_paths':{'regular_bases':{'count':len(original['regular_bases']),
                'pointer':'/regular_bases','query':'--base-items --base-category Jewels',
                'relationship':'별도 출처; 이름만으로 연결하지 않음'},
                'unique_jewels':{'count':len(original['unique_jewels']), 'pointer':'/unique_jewels',
                'query':'--uniques --baseline','relationship':'uniques.json/items에 동일 원문 값 존재; 현재 snapshot 동일성 아님'}}}
    OUTPUT.parent.mkdir(parents=True,exist_ok=True)
    OUTPUT.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    return data

def pointer_tokens(pointer):
    """JSON pointer escape를 해석한다. 배열 인덱스는 실제 순회 시 검증한다."""
    if not pointer.startswith('/') or re.search(r'~(?![01])', pointer):
        raise ValueError('유효한 JSON pointer가 아님')
    return [t.replace('~1','/').replace('~0','~') for t in pointer[1:].split('/')]

def pointer_matches(text, records):
    original=json.loads((ROOT/SOURCE).read_text(encoding='utf8'))
    try:
        tokens=pointer_tokens(text)
        value=original
        for token in tokens:
            if isinstance(value,dict):
                value=value[token]
            elif isinstance(value,list) and re.fullmatch(r'0|[1-9][0-9]*',token):
                value=value[int(token)]
            else:
                return []
    except (ValueError,KeyError,IndexError):
        return []
    matches=[]
    for row in records:
        owner=pointer_tokens(row['pointer'])
        if tokens[:len(owner)]==owner:
            matches.append({**row,'match_evidence':[{
                'mode':'source_json_pointer_exact','input_pointer':text,
                'source_pointer':'/'+ '/'.join(t.replace('~','~0').replace('/','~1') for t in tokens),
                'owner_record_pointer':row['pointer'],'source_path':SOURCE,
                'source_value_type':type(value).__name__,
                'basis':'원본 JSON의 실제 위치 확인 후 소유 레코드의 pointer 토큰 대조'}]})
    return matches

def search(text, limit=30):
    data=json.loads(OUTPUT.read_text(encoding='utf8'))
    if text.startswith('/'):
        return search_result(data,text,pointer_matches(text,data['records']),limit)
    q=text.casefold()
    exact=[]; partial=[]
    for row in data['records']:
        evidence=[]
        for pointer,value in [(row['pointer'],row['record_id']), (row['pointer'],row['pointer']),
                              *leaves(row['raw_value'],row['pointer'])]:
            if not q or q in value.casefold() or text==pointer:
                evidence.append({'pointer':pointer,'original':value,
                    'mode':'exact' if text in (value,pointer) else 'casefold_substring'})
        if evidence:
            result={**row,'match_evidence':evidence}
            (exact if any(x['mode']=='exact' for x in evidence) else partial).append(result)
    matches=exact or partial
    return search_result(data,text,matches,limit)

def search_result(data,text,matches,limit):
    return {k:v for k,v in data.items() if k!='records'} | {
        'query':text,'search_status':'found' if matches else 'not_found',
        'total':len(matches),'shown':len(matches[:limit]),'omitted':max(0,len(matches)-limit),
        'records':matches[:limit]}

def markdown(data):
    out=['# Jewels 저장 하위 자료 · baseline 0.5',data['notice_ko'],
         f"상태: {data['search_status']} · 전체 {data['total']} / 표시 {data['shown']} / 생략 {data['omitted']}",
         '## 출처', '```json',json.dumps(data['source'],ensure_ascii=False,indent=2),'```']
    for row in data['records']:
        out+=['## '+row['record_id'],'분류: '+row['category'],
              '원문 및 검색 근거 (중첩 값·빈 값·배열 순서 그대로):']
        value=json.dumps(row,ensure_ascii=False,indent=2)
        fence='`'*max(3,max((len(x) for x in __import__('re').findall(r'`+',value)),default=0)+1)
        out += [fence+'json',value,fence]
    return '\n\n'.join(out)+'\n'

def query(text,limit=30,json_output=False):
    data=search(text,limit)
    return json.dumps(data,ensure_ascii=False,indent=2) if json_output else markdown(data)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--build',action='store_true',required=True)
    ap.parse_args()
    print('저장 하위 조회 레코드:',len(build()['records']))
