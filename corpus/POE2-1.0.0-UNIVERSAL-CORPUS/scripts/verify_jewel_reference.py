"""실제 저장 Jewels 하위 원문 보존 및 최소 CLI 대조만 수행."""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from jewel_reference import ROOT, search, OUTPUT

OUT=ROOT/'docs/jewel_reference'/('verification_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ'))
OUT.mkdir(parents=True,exist_ok=False)
def load(path):return json.loads((ROOT/path).read_text(encoding='utf8'))
original=load('raw/gemling_table/jewels.json')
data=json.loads(OUTPUT.read_text(encoding='utf8'))
expected={}
for category in ('cluster','crafted_mods'):
    for i,row in enumerate(original[category]):expected[f'/{category}/{i}']=row
expected['/timeless']=original['timeless']
assert {r['pointer']:r['raw_value'] for r in data['records']}==expected
assert len(data['records'])==len(expected)
for row in data['records']:
    got=search(row['record_id'])
    assert len(got['records'])==1 and got['records'][0]['raw_value']==row['raw_value']
bases=load('raw/gemling_table/bases.json')['items']
uniques=load('raw/gemling_table/uniques.json')['items']
regular_matches=[[i for i,b in enumerate(bases) if all(b.get(k)==v for k,v in r.items())] for r in original['regular_bases']]
unique_matches=[[i for i,u in enumerate(uniques) if u==r] for r in original['unique_jewels']]
assert all(regular_matches) and all(unique_matches)
commands=[]
cases=[['Large Cluster Jewel','--jewel-baseline'],
       ['affliction_attack_damage_','--jewel-baseline'],
       ['CraftedJewelAdditionalPrefixAllowed','--jewel-baseline'],
       ['jewels:0.5:/crafted_mods/0','--jewel-baseline'],
       ['/cluster/0/skills/0','--jewel-baseline'],
       ['timeless','--jewel-baseline'],['absent_jewel_xyz','--jewel-baseline'],
       ['','--jewel-baseline','--limit','1']]
for i,args in enumerate(cases):
    for json_mode in (False,True):
        argv=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',*args]+(['--json'] if json_mode else [])
        run=subprocess.run(argv,cwd=ROOT,capture_output=True,text=True,encoding='utf8')
        path=OUT/f'cli_{i}.{ "json" if json_mode else "md"}'
        path.write_text(run.stdout,encoding='utf8')
        commands.append({'argv':argv,'exit':run.returncode,'stdout':str(path.relative_to(ROOT)),'stderr':run.stderr})
        assert run.returncode==0 and 'baseline' in run.stdout
        if json_mode:
            result=json.loads(run.stdout)
            if args[0]=='/cluster/0/skills/0':
                # 생산 search 결과가 아닌 실제 원문 객체/소유 묶음으로 판정.
                assert isinstance(original['cluster'][0]['skills'][0],dict)
                assert result['search_status']=='found' and result['total']==1
                child=result['records'][0]
                assert child['pointer']=='/cluster/0'
                assert child['raw_value']==original['cluster'][0]
                assert any(e.get('source_pointer')==args[0] and e.get('owner_record_pointer')=='/cluster/0'
                           for e in child['match_evidence'])
            assert result==search(args[0],1 if '--limit' in args else 30)
        else:
            if args[0]=='/cluster/0/skills/0':
                import re
                blocks=[json.loads(s) for s in re.findall(r'```json\s*(.*?)\s*```',run.stdout,re.S)]
                children=[b for b in blocks if b.get('pointer')=='/cluster/0']
                assert '상태: found' in run.stdout and len(children)==1
                assert children[0]['raw_value']==original['cluster'][0]
                assert any(e.get('source_pointer')==args[0] for e in children[0]['match_evidence'])
            result=search(args[0],1 if '--limit' in args else 30)
            assert result['search_status'] in run.stdout
            for row in result['records']:
                assert json.dumps(row,ensure_ascii=False,indent=2) in run.stdout
for i,args in enumerate([
    ['Ruby','--base-items','--base-category','Jewels','--json','--limit','1'],
    ['Grand Spectrum','--uniques','--baseline','--json','--limit','1'],
    ['CraftedJewelAdditionalPrefixAllowed','--modifiers','--json','--limit','1'],
    ['Ruby','--dataset','bases','--limit','1']]):
    argv=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',*args]
    r=subprocess.run(argv,cwd=ROOT,capture_output=True,text=True,encoding='utf8')
    path=OUT/f'existing_{i}.txt';path.write_text(r.stdout,encoding='utf8')
    commands.append({'argv':argv,'exit':r.returncode,'stdout':str(path.relative_to(ROOT)),'stderr':r.stderr})
    assert r.returncode==0 and args[0] in r.stdout
    if '--json' in args:assert isinstance(json.loads(r.stdout),dict)
before=load('docs/jewel_reference/preservation_before.json')
changed=[p for p,h in before.items() if hashlib.sha256((ROOT/p).read_bytes()).hexdigest()!=h]
assert not changed
result={'status':'PASS','source_sections':{k:len(v) for k,v in original.items() if isinstance(v,(list,dict))},
        'query_records':len(expected),'cluster_skills':sum(len(r['skills']) for r in original['cluster']),
        'all_record_id_checks':len(expected),'regular_projection_matches':regular_matches,
        'unique_full_value_matches':unique_matches,'protected_files':len(before),'changed':changed,
        'commands':commands}
(OUT/'results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print('PASS:',len(expected),'하위 레코드, CLI',len(commands),'회; 보호',len(before),'파일 변경 없음')
