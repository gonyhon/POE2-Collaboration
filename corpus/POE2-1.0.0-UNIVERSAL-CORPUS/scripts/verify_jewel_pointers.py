"""저장 원본 위치를 독립 순회해 pointer CLI를 집중 검사. 기존 전체 검증은 실행하지 않는다."""
import json
import re
import subprocess
import sys
from pathlib import Path
from datetime import datetime, timezone

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/jewel_reference/pointer_fix'/datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
OUT.mkdir(parents=True,exist_ok=False)
raw=json.loads((ROOT/'raw/gemling_table/jewels.json').read_text(encoding='utf8'))
# 기대 위치는 원본의 모든 종류(컨테이너/잎)를 독립 순회해 만든다.
locations={}
def walk(value,path=()):
    locations['/'+ '/'.join(str(t).replace('~','~0').replace('/','~1') for t in path)]=(path,value)
    entries=value.items() if isinstance(value,dict) else enumerate(value) if isinstance(value,list) else []
    for key,child in entries:walk(child,(*path,key))
walk(raw)
queries=['/cluster/0/skills/0','/cluster/0/skills','/cluster/0/skills/0/stats',
         '/cluster/0/skills/0/name','/cluster/0/skills/0/stats/0','/cluster/0/minNodes',
         '/timeless/node_count','/timeless/source_files','/crafted_mods/0/level',
         '/cluster/0/skills/999','/cluster/0/skills/0/missing','/cluster/00',
         '/cluster/0/skills/0/name/0','/regular_bases/0','/unique_jewels/0',
         '/cluster/0','Large Cluster Jewel','CraftedJewelAdditionalPrefixAllowed',
         'jewels:0.5:/crafted_mods/0','Prefix','prefix']
owners=[(f'/{c}/{i}',v) for c in ('cluster','crafted_mods') for i,v in enumerate(raw[c])]+[('/timeless',raw['timeless'])]
def expected(query):
    if query.startswith('/'):
        if query not in locations:return []
        path=locations[query][0]
        owner='/timeless' if path[0]=='timeless' else '/'+str(path[0])+'/'+str(path[1]) if len(path)>1 else None
        return [(p,v) for p,v in owners if p==owner]
    # 기존 문자열 정책은 원본 순회 문자열과 정확 일치/부분 일치로 독립 산출.
    exact=[];partial=[]
    for p,v in owners:
        path=locations[p][0]
        strings=[s for parts,s in locations.values() if parts[:len(path)]==path and isinstance(s,str)]
        strings += [p,'jewels:0.5:'+p]
        if query in strings:exact.append((p,v))
        elif any(query.casefold() in s.casefold() for s in strings):partial.append((p,v))
    return exact or partial
commands=[]
for i,q in enumerate(queries):
    want=expected(q)
    for fmt in ('json','md'):
        argv=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',q,'--jewel-baseline','--limit','1']+(['--json'] if fmt=='json' else [])
        proc=subprocess.run(argv,cwd=ROOT,capture_output=True,text=True,encoding='utf8')
        output=OUT/f'{i}.{fmt}';output.write_text(proc.stdout,encoding='utf8')
        assert proc.returncode==0,proc.stderr
        if fmt=='json':
            result=json.loads(proc.stdout); rows=result['records']
            assert result['search_status']==('found' if want else 'not_found')
            assert (result['total'],result['shown'],result['omitted'])==(len(want),min(1,len(want)),max(0,len(want)-1))
        else:
            blocks=[json.loads(s) for s in re.findall(r'```json\s*(.*?)\s*```',proc.stdout,re.S)]
            rows=[r for r in blocks if 'record_id' in r]
            assert '상태: '+('found' if want else 'not_found') in proc.stdout
        assert [(r['pointer'],r['raw_value']) for r in rows]==want[:1]
        if q.startswith('/') and want:
            evidence=rows[0]['match_evidence']
            assert any(e.get('input_pointer')==q and e.get('source_pointer')==q and
                       e.get('owner_record_pointer')==want[0][0] and e.get('mode')=='source_json_pointer_exact' for e in evidence)
        if q=='/cluster/0/skills/0':
            assert want[0][0]=='/cluster/0' and len(rows[0]['raw_value']['skills'])==17
        commands.append({'argv':argv,'exit':proc.returncode,'expected_pointers':[p for p,v in want],
                         'stdout':str(output.relative_to(ROOT)),'stderr':proc.stderr,'body_check':'PASS'})
(OUT/'results.json').write_text(json.dumps({'status':'PASS','commands':commands,
    'expectation':'원본 JSON 독립 순회; 생산 검색/해석 함수 미사용','queries':len(queries)},ensure_ascii=False,indent=2),encoding='utf8')
print('PASS',len(queries),'대표 검색,',len(commands),'CLI JSON/Markdown;',OUT)
