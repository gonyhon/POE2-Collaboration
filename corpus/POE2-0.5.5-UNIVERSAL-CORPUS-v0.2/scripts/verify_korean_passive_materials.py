"""확보 자료의 저장·추출·실제 조회 집중 확인. 전체 Corpus 감사 아님."""
import collections, contextlib, io, json, subprocess, sys
from pathlib import Path
from korean_passive_materials import ROOT, folder, load, save, digest, fetch
from korean_passive_reference import snapshot_path, search, build

def main():
    evidence=ROOT/'docs/korean_passives/evidence';evidence.mkdir(parents=True,exist_ok=True)
    manifest=load(folder('20260918')/'manifest.json');checks=[];commands=[]
    for row in manifest:
        b=(ROOT/row['path']).read_bytes()
        assert len(b)==row['bytes'] and digest(b)==row['sha256']
    checks.append({'check':'manifest 응답 바이트·SHA-256','files':len(manifest),'pass':True})
    data=load(snapshot_path('20260918')/'records.json');src=json.loads((ROOT/data['source']['path']).read_bytes());official=json.loads((ROOT/data['official_source']['local_path']).read_bytes())
    assert {r['source_key']:r['raw'] for r in data['records']}==src['nodes']
    assert len({r['source_row_id'] for r in data['records']})==len(src['nodes'])
    assert all(r['pointer']=='/nodes/'+r['source_key'] for r in data['records'])
    checks.append({'check':'전체 출처 node 원문·행·필드·자료형·배열 순서 보존','rows':len(src['nodes']),'pass':True})
    # 원본 식별 필드를 별도로 색인해 산출 대응 전체 대조.
    idx=collections.defaultdict(set)
    for space in ('nodes','skillOverrides'):
        for key,node in official[space].items():
            for field in ('id','skill'):
                if node.get(field) is not None and node[field]!='':idx[(field,str(node[field]))].add('/'+space+'/'+key)
    for row in data['records']:
        raw=src['nodes'][row['source_key']];expected=set()
        for field in ('id','skill'):expected |= idx.get((field,str(raw.get(field))),set())
        assert expected=={c['pointer'] for c in row['official_candidates']}
        assert [e['raw'] for e in row['effects']]==raw.get('stats',[])
        for c in row['official_candidates']:
            sp,key=c['pointer'].strip('/').split('/')
            for ev in c['evidence']:assert str(raw[ev['source_field']])==str(official[sp][key][ev['official_field']])
    checks.append({'check':'명시 id/skill 별도 계산·효과 원문 전체 대조','pass':True})
    duplicate=collections.Counter(n.get('name') for n in src['nodes'].values())
    assert search('능력치',limit=10000)['total']>=duplicate['능력치']
    assert search('ko-tree:20260918:root')['results'][0]['official_match_status']=='identifier_absent'
    assert search('41311')['results'][0]['official_match_status']=='skill_only_match'
    checks.append({'check':'동명 행·효과 없는 원문·미대응 root·skill-only 보존','duplicate_name_groups':sum(n>1 for n in duplicate.values()),'pass':True})
    paths=list(snapshot_path('20260918').glob('*.json'));before={str(p):digest(p.read_bytes()) for p in paths}
    with contextlib.redirect_stdout(io.StringIO()):build()
    assert before=={str(p):digest(p.read_bytes()) for p in paths}
    checks.append({'check':'오프라인 재생성 결과 동일','pass':True})
    before_manifest=(folder('20260918')/'manifest.json').read_bytes()
    with contextlib.redirect_stdout(io.StringIO()):fetch(data['source']['request_url'],'저장 성공본 재사용 검증')
    assert before_manifest==(folder('20260918')/'manifest.json').read_bytes()
    checks.append({'check':'이미 성공한 URL은 저장본 해시 확인 후 재사용; manifest 불변','pass':True})
    cases=[('name','화염 관통'),('effect','화염 저항 8%'),('id','47753'),('duplicate','능력치'),('unmatched','ko-tree:20260918:root'),('placeholder','41311'),('not_found','존재하지않는패시브xyz')]
    for label,q in cases:
        for fmt in ('json','md'):
            cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',q,'--korean-passives','--limit','3']+(['--json'] if fmt=='json' else [])
            run=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
            (evidence/(label+'.'+fmt)).write_text(run.stdout,encoding='utf-8')
            commands.append({'command':subprocess.list2cmdline(cmd),'exit_code':run.returncode,'stderr':run.stderr,'output':f'docs/korean_passives/evidence/{label}.{fmt}'})
            assert run.returncode==0,run.stderr
            if fmt=='json':
                result=json.loads(run.stdout);assert result['source']['version_status']=='version_unconfirmed'
                assert result['total']==result['shown']+result['omitted']
                assert (result['status']=='not_found')==(label=='not_found')
                if label in ('effect','id'):assert any(r['source_key']=='47753' for r in result['results'])
            else:
                assert 'version_unconfirmed' in run.stdout and '공식 대응 원본' in run.stdout
                if label!='not_found':assert '검색 근거' in run.stdout and '효과 상태' in run.stdout
    # 동일 기존 CLI의 최소 분야별 JSON 회귀. 데이터 재생성/전수 검사 없음.
    for label,args in [('character',['/nodes/47753','--character']),('gem',['Spark','--gems']),('unique',['Brynhand','--uniques']),('modifier',['Strength1','--modifiers'])]:
        cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',*args,'--json','--limit','1']
        run=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
        commands.append({'command':subprocess.list2cmdline(cmd),'exit_code':run.returncode,'stderr':run.stderr})
        assert run.returncode==0,run.stderr
        result=json.loads(run.stdout);assert result
        save(evidence/('regression_'+label+'.json'),result)
    checks.append({'check':'실제 CLI 한국어 이름·효과·ID·동명·빈 효과·미대응·자료 없음 Markdown/JSON 및 기존 4분야 JSON','commands':len(commands),'pass':True})
    protected=load(ROOT/'docs/korean_passives/preservation_before.json')
    changed=[p for p,h in protected.items() if not (ROOT/p).is_file() or digest((ROOT/p).read_bytes())!=h]
    save(ROOT/'docs/korean_passives/preservation_after.json',{'checked':len(protected),'changed':changed,'baseline':'docs/korean_passives/preservation_before.json'})
    assert not changed,changed
    checks.append({'check':'기존 보호 파일 해시','files':len(protected),'changed':changed,'pass':True})
    save(evidence/'verification.json',{'status':'self_verified_not_independent_review','checks':checks,'commands':commands})
    print(json.dumps({'PASS':True,'checks':len(checks),'commands':len(commands),'protected_files':len(protected)},ensure_ascii=False))

if __name__=='__main__':main()
