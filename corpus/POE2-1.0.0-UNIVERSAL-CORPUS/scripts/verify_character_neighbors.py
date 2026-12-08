"""원문 1단계 조회의 대표 대조/CLI 확인. 전체 감사·합성 손상 전수 검사 아님."""
import json
import subprocess
import sys
from character_neighbors import Neighbors
from korean_passive_materials import ROOT, load, save, digest

def main():
    out=ROOT/'docs/character_neighbors/evidence';out.mkdir(parents=True,exist_ok=True)
    normal=load(ROOT/'derived/character_system/normalized.json')
    original=load(ROOT/normal['source']['local_path'])
    store=Neighbors();checks=[];commands=[]
    for key in ('47753','35653','root','50459'):
        raw=original['nodes'][key]
        expected=[]
        for field in ('out','in'):
            for i,value in enumerate(raw.get(field,[])):expected.append((f'/nodes/{key}/{field}/{i}',str(value),field))
        for i,index in enumerate(raw.get('edges',[])):
            edge=original['edges'][index]
            a,b=str(edge['from']),str(edge['to'])
            assert key in (a,b)
            expected.append((f'/nodes/{key}/edges/{i}',b if a==key else a,'edges'))
        result=store.query('/nodes/'+key,1000)
        actual=[(x['pointer'],x['target_key'],x['kind']) for x in result['relations']]
        assert actual==expected
        assert {x['target_key'] for x in result['neighbors']}=={x[1] for x in expected}
        assert result['node']['official']['raw']==raw
        for n in result['neighbors']:
            assert n['record']['official']['raw']==original['nodes'][n['target_key']]
        checks.append({'check':'대표 원문 발생 위치·순서·대상·이름·stats 대조','node':key,'relations':len(expected),'targets':result['counts']['total_targets'],'pass':True})
    selfloop=store.query('/nodes/35653')
    assert sum(r['self_loop'] for r in selfloop['relations'])==4
    duplicates=[r for r in selfloop['relations'] if r.get('edge_pointer')=='/edges/3440']
    assert len(duplicates)==2 and duplicates[0]['pointer']!=duplicates[1]['pointer']
    assert all(len(r['duplicate_index_positions'])==2 for r in duplicates)
    root=store.query('/nodes/root',1)
    assert len([r for r in root['relations'] if r['kind']=='out' and r['reciprocity']=='absent'])==len(original['nodes']['root']['out'])
    assert root['counts']['omitted_targets']>0 and root['diagnostics']
    assert root['node']['korean']['status']=='no_identifier_candidate'
    assert root['node']['official']['stats_state']=='absent'
    assert any(e['pointer']=='/nodes/root/group' for e in root['node']['context_exceptions'])
    ranger=store.query('/nodes/50459')
    assert any(t['target_key']=='root' for t in ranger['neighbors'])
    assert ranger['node']['official']['stats_state']=='empty_array'
    assert any(d['kind']=='edge_out_in_representation_gap' for d in ranger['diagnostics'])
    assert store.query('/skillOverrides/390')['status']=='invalid_selector'
    assert store.query('47753')['status']=='invalid_selector'
    assert store.query('/nodes/not_in_source')['status']=='not_found'
    checks.append({'check':'self-loop·중복 인덱스·root 비대칭·미해결 group 맥락·한국어 미대응·빈 stats·공간 구분·표시 제한','pass':True})
    cases=[('general','/nodes/47753',30),('self_loop','/nodes/35653',30),('root','/nodes/root',30),('asymmetry','/nodes/50459',30),('limited','/nodes/root',1),('invalid_space','/skillOverrides/390',30),('not_found','/nodes/not_in_source',30)]
    for label,selector,limit in cases:
        expected=store.query(selector,limit)
        for fmt in ('json','md'):
            cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',selector,'--character','--character-neighbors','--limit',str(limit)]+(['--json'] if fmt=='json' else [])
            run=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
            path=out/(label+'.'+fmt);path.write_text(run.stdout,encoding='utf-8')
            commands.append({'command':subprocess.list2cmdline(cmd),'exit_code':run.returncode,'stderr':run.stderr,'output':path.relative_to(ROOT).as_posix()})
            assert run.returncode==0,run.stderr
            if fmt=='json':assert json.loads(run.stdout)==expected
            else:
                assert expected['status'] in run.stdout and 'version_unconfirmed' in run.stdout and 'commit_labeled_0.5.5' in run.stdout
                if expected['node']:
                    assert expected['node']['official']['pointer'] in run.stdout
                    for relation in expected['relations']:assert relation['pointer'] in run.stdout
                    for target in expected['neighbors']:
                        record=target['record']
                        if record and record['official']['raw'].get('name'):assert record['official']['raw']['name'] in run.stdout
                if label=='general':assert '화염 관통' in run.stdout and '효과 없음이 아닙니다' in run.stdout
    # 변경된 CLI 분기의 기존 이름/정확 pointer/한국어 효과 경로만 확인.
    for label,args in [('name',['Fire Penetration','--character']),('pointer',['/nodes/47753','--character']),('korean',['화염 저항 8%','--korean-passives'])]:
        cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',*args,'--json','--limit','3']
        run=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
        path=out/('existing_'+label+'.json');path.write_text(run.stdout,encoding='utf-8')
        commands.append({'command':subprocess.list2cmdline(cmd),'exit_code':run.returncode,'stderr':run.stderr,'output':path.relative_to(ROOT).as_posix()})
        assert run.returncode==0,run.stderr
        result=json.loads(run.stdout);assert result['results']
        if label=='pointer':assert result['results'][0]['official']['record']['pointer']=='/nodes/47753'
        if label=='korean':assert result['total']==2
    checks.append({'check':'실제 CLI Markdown/JSON 상태·대상·원문 관계 및 기존 이름/pointer/한국어 효과 검색','commands':len(commands),'pass':True})
    protected=load(ROOT/'docs/character_neighbors/preservation_before.json')
    changed=[p for p,h in protected.items() if digest((ROOT/p).read_bytes())!=h]
    assert not changed
    save(ROOT/'docs/character_neighbors/preservation_after.json',{'checked':len(protected),'changed':changed})
    save(out/'verification.json',{'status':'self_verified_independent_review_pending','checks':checks,'commands':commands,'protected_inputs':len(protected),'changed':changed})
    print(json.dumps({'PASS':True,'checks':len(checks),'CLI_commands':len(commands),'protected':len(protected)},ensure_ascii=False))

if __name__=='__main__':main()
