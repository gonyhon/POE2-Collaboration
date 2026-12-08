"""저장 Character 조회 전수 ID·대표 CLI·최소 타 분야 회귀·보존 검증."""
import hashlib
import json
import subprocess
import sys
from collections import Counter
import character_lookup as lookup
import collect_ascendancy_details as c

DOC=c.ROOT/'docs/character_lookup'

def main():
    executions=[]
    def run(args,out=None):
        cmd=[sys.executable,'-X','utf8','-B',*args];p=subprocess.run(cmd,cwd=c.ROOT,capture_output=True,text=True,encoding='utf-8')
        entry=dict(command=cmd,exit_code=p.returncode,stderr=p.stderr)
        if out:
            (DOC/out).write_text(p.stdout,encoding='utf-8');entry['stdout_file']=out;entry['stdout_sha256']=hashlib.sha256(p.stdout.encode()).hexdigest()
        else:entry['stdout']=p.stdout
        executions.append(entry);c.save(DOC/'execution.json',executions)
        if p.returncode:raise ValueError(p.stderr or p.stdout)
        return p.stdout
    run(['scripts/test_character_lookup.py'])
    s=lookup.Store();counts=Counter();errors=[]
    # 공식 레코드 ID 전체: JSON 원문 및 직접 소속 관계 확인.
    for rid,r in s.records.items():
        result=s.search(rid,limit=100,extra=0);match=next((x for x in result['results'] if x['record_id']==rid),None)
        assert match and match['official']['record']==r and not result['diagnostics'],rid
        raw=r['raw'];area=s.area[rid]
        if area=='classes':assert [x['raw'] for x in match['official']['nested_ascendancies']]==raw['ascendancies']
        if area=='ascendancies':
            expected={x['record_id'] for x in s.off['records']['nodes'] if x['raw'].get('ascendancyId')==raw['id']}
            assert expected<={x['record_id'] for x in match['official']['members']}
        counts[area]+=1
    # 한국어의 모든 출력 가능 로컬 ID: 정확한 원문 레코드와 소유 맥락이 다시 나와야 한다.
    for rid,raw in s.parts.items():
        result=s.search(rid,limit=100,extra=0)
        assert not result['diagnostics'] and result['results'],rid
        matches=[x for row in result['results'] for x in row['matched_local_records'] if x['record_id']==rid]
        assert matches and all(x==raw for x in matches),rid
        counts['korean_local_records']+=1
    for rowid,row in s.rowmap.items():
        result=s.search(rowid,limit=100,extra=0);assert any(row in r['matched_source_rows'] for r in result['results']) and not result['diagnostics']
        counts['source_rows']+=1
    for pid,page in s.pages.items():
        result=s.search(pid,limit=100,extra=0);assert result['results'] and not result['diagnostics']
        assert any(p['page_id']==pid for r in result['results'] for p in r['poe2db']);counts['pages']+=1
    for pid,links in s.links.items():
        for link in links:
            result=s.search(link['record_id'],limit=100,extra=0);assert result['results'] and not result['diagnostics']
            assert any(link in p['official_links'] for row in result['results'] for p in row['poe2db']);counts['official_link_ids']+=1
    for rel in s.off['relations']:
        if rel['kind']=='override':
            result=s.search(rel['relation_id'],limit=100,extra=0);assert result['results'] and not result['diagnostics'];counts['override_pair_ids']+=1
    c.save(DOC/'all_id_queries.json',dict(status='PASS',units=dict(counts),total=sum(counts.values()),diagnostics=errors))
    print('전수 ID 검색 PASS',dict(counts),flush=True)
    examples=[('class','Warrior',['--character-kind','classes']),('titan','Titan',[]),('colossal','엄청난 역량',[]),
              ('kitava','키타바의 각인',[]),('rupture','/skillOverrides/390',[]),('devotion','38813',[]),
              ('abyssal_context','https://poe2db.tw/kr/Abyssal_Lich',[]),('heat','Heat of the Forge',[]),
              ('official_only','/nodes/58058',[]),('filtered','Colossal Capacity',['--character-class','Monk']),
              ('invalid','Titan',['--character-class','Fabricated']),('missing','Fabricated query',[])]
    example_results=[]
    for name,q,opts in examples:
        base=['scripts/search_corpus.py',q,'--character','--character-extra-limit','1',*opts]
        md=run(base,name+'.md');text=run([*base,'--json'],name+'.json');value=json.loads(text)
        assert lookup.LABELS[value['status']] in md and 'AUDITED_PARTIAL' in md
        assert value==s.search(q,kind='classes' if name=='class' else 'all',class_filter='Monk' if name=='filtered' else 'Fabricated' if name=='invalid' else None,extra=1)
        for row in value['results']:
            if row['official']:assert 'commit_labeled_0.5.5' in md
            for page in row['poe2db']:assert page['structure_status'] in md and page['source']['collected_at'] in md
        example_results.append(dict(name=name,status=value['status'],total=value['total']))
    # 실제 저장 href만 이용해 미수집 목록 재계산.
    manifest=c.load(c.OUT/'manifest.json');src=next(r for r in manifest if r['request_url'].endswith('/Abyssal_Lich'));path=c.OUT/src['path'];doc=c.Document(path.read_bytes().decode('utf-8'))
    anchors=[c.anchor(doc,a,src['request_url']) for a in doc.nodes('a') if 'PassiveSkills' in a.classes()];stored={r['request_url'] for r in manifest}
    missing=sorted({a['url'] for a in anchors}-stored)
    c.save(DOC/'abyssal_followup.json',dict(source=src,source_path=path.relative_to(c.ROOT).as_posix(),observed_links=len(anchors),distinct_urls=len({a['url'] for a in anchors}),
        missing_count=len(missing),items=[dict(url=url,status='not_collected',evidence=[a for a in anchors if a['url']==url]) for url in missing],meaning='저장 페이지 URL 부재; 게임 항목 부재·적용 불가를 의미하지 않음'))
    regression=[]
    for before in c.load(DOC/'regression_before.json'):
        p=subprocess.run(before['command'],cwd=c.ROOT,capture_output=True,text=True,encoding='utf-8');json.loads(p.stdout)
        row=dict(command=before['command'],exit_code=p.returncode,stdout_sha256=hashlib.sha256(p.stdout.encode()).hexdigest())
        assert row==before;regression.append(row)
    c.save(DOC/'regression_after.json',regression)
    protected=c.load(DOC/'preservation_before.json');bad=[p for p,h in protected.items() if not (c.ROOT/p).is_file() or c.sha(c.ROOT/p)!=h]
    assert not bad,bad
    report=dict(status='PASS',protected_files=len(protected),changed=bad,all_id_units=dict(counts),all_id_total=sum(counts.values()),
                cli_cases=example_results,cli_commands=len(examples)*2,regression_json=len(regression),missing_abyssal_urls=len(missing),state='AUDITED_PARTIAL')
    c.save(DOC/'validation.json',report);print(json.dumps(report,ensure_ascii=False))

if __name__=='__main__':main()
