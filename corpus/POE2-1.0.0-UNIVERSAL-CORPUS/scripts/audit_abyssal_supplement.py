"""보강 페이지만의 원문·관계·조회 검사와 기존 집중 회귀. 전수 ID 감사 없음."""
import copy
import hashlib
import json
import os
import subprocess
import sys
from collections import Counter
import abyssal_supplement as a
import character_lookup as lookup
import normalize_ascendancy_details as norm

def main():
    c=a.c;doc=a.DOC;extra=c.load(a.DERIVED/'normalized.json');old=c.load(lookup.KO)
    manifest=c.load(a.OUT/'manifest.json');candidates=c.load(a.OUT/'candidates.json')
    assert {r['request_url'] for r in manifest}==set(candidates['urls'])
    source_checks=[]
    for m in manifest:
        for response in m['attempts']:
            if not response.get('path'):continue
            path=a.OUT/response['path'];assert path.stat().st_size==response['bytes'] and c.sha(path)==response['sha256']
        source_checks.append(dict(url=m['request_url'],status=m['status'],redirected=m.get('redirected'),duplicates=m['same_final_url_candidates']))
    s=lookup.Store(ko=extra);queries=[];page_checks=[]
    for page in extra['pages']:
        pid=page['record_id'];raw=(lookup.ROOT/page['provenance']['local_path']).read_bytes()
        rebuilt=''.join(part['literal'] if 'literal' in part else s.parts[part['record_ref']]['raw']['html'] for part in page['html_parts'])
        assert rebuilt.encode('utf-8')==raw
        assert not s.validate_page(pid),(pid,s.validate_page(pid))
        page_checks.append(dict(page_id=pid,reconstruction=True,effect_completeness=True,official_links_verified=True))
        print('원문/연결 검증:',page['source']['request_url'],flush=True)
        row=next(r for r in extra['source_rows'] if r['detail_url']==page['source']['request_url'])
        local=next(r['record_id'] for r in extra['effects']+extra['popups']+extra['expressions'] if r['page_id']==pid)
        link=next((r for r in extra['official_links'] if r['page_id']==pid and r['candidates']),None)
        terms=[row['korean_title'],row['detail_url'],row['source_row_id'],local]
        if link:terms+=[link['ids'][0],link['candidates'][0]['pointer']]
        for q in terms:
            result=s.search(q,extra=0,limit=len(s.records))
            assert result['results'] and not result['diagnostics'],(q,result['diagnostics'])
            details=[d for r in result['results'] for d in r['poe2db']]
            assert any(d['page_id']==pid for d in details),q
            assert all(d['provenance']['version_status']=='version_unconfirmed' for d in details)
            for d in details:
                if d['expression_popup_binding']=='page_candidates_unconfirmed':assert not d['main_effects']
            text=lookup.markdown(result)
            assert 'version_unconfirmed' in text and page['source']['request_url'] in text and page['source']['collected_at'] in text
            queries.append(dict(query=q,status=result['status'],total=result['total'],expected_page=pid))
    # 원문 식별자는 있으나 공식에 없는 표는 다른 동명 표의 공식 후보로 바뀌지 않는다.
    for link in extra['official_links']:
        if not link['candidates']:
            result=s.search(link['ids'][0],extra=0)
            assert result['results'] and all(r['official'] is None for r in result['results'])
    # 보강 원문 누락·ID 연결 손상은 정상 상세로 반환하지 않는다.
    original=s.ko['effects'];victim=next(r for r in original if r['context']=='main_ascendancy_popup')
    s.search(victim['record_id']);s.ko['effects']=[r for r in original if r['record_id']!=victim['record_id']]
    result=s.search(victim['record_id'],extra=0);assert result['diagnostics'] and all(not r['poe2db'] for r in result['results'])
    s.ko['effects']=original;assert not s.search(victim['record_id'])['diagnostics']
    link=next(l for l in extra['official_links'] if l['candidates']);before=copy.deepcopy(link)
    link['candidates'][0]['pointer']='/nodes/Fabricated'
    try:assert s.search(link['ids'][0])['diagnostics']
    finally:link.clear();link.update(before)
    oldtargets={m['pointer'] for l in old['official_links'] for m in l['candidates']}
    targets={m['pointer'] for l in extra['official_links'] for m in l['candidates']}
    summary=dict(status='PASS',collection=source_checks,pages=page_checks,queries=queries,
        counts={k:len(extra[k]) for k in ('source_rows','pages','expressions','popups','effects','other_effect_blocks','official_links')},
        popup_roles=dict(Counter(r['role'] for r in extra['popups'])),effect_contexts=dict(Counter(r['context'] for r in extra['effects'])),
        other_effect_contexts=dict(Counter(r['context'] for r in extra['other_effect_blocks'])),
        link_statuses=dict(Counter(r['status'] for r in extra['official_links'])),candidate_spaces=dict(Counter(m['area'] for l in extra['official_links'] for m in l['candidates'])),
        distinct_official_targets=len(targets),newly_covered_official_targets=sorted(targets-oldtargets),new_official_records=0)
    c.save(doc/'validation.json',summary)
    executions=[];env=dict(os.environ,CHARACTER_TEST_OUTPUT=str(doc/'regression_cli'))
    (doc/'regression_cli').mkdir(exist_ok=True)
    def run(args,output=None):
        cmd=[sys.executable,'-X','utf8','-B',*args]
        p=subprocess.run(cmd,cwd=lookup.ROOT,env=env,capture_output=True,text=True,encoding='utf-8')
        entry=dict(command=cmd,exit_code=p.returncode,stderr=p.stderr)
        if output:(doc/output).write_text(p.stdout,encoding='utf-8');entry['stdout_file']=output
        else:entry['stdout']=p.stdout
        executions.append(entry);c.save(doc/'execution.json',executions)
        assert p.returncode==0,p.stderr
        return p.stdout
    for q,name in [('네크로맨서','necromancer'),('https://poe2db.tw/kr/Curse_Area','curse_area'),('/skillOverrides/41162','umbral_well')]:
        args=['scripts/search_corpus.py',q,'--character','--character-extra-limit','1']
        md=run(args,name+'.md');result=json.loads(run(args+['--json'],name+'.json'))
        assert result['results'] and not result['diagnostics'] and 'version_unconfirmed' in md
        assert any(d['source'].get('collection_id')=='abyssal_supplement' for r in result['results'] for d in r['poe2db'])
    for script in ('test_character_lookup.py','test_character_effect_integrity.py','test_character_store_refresh.py'):
        run(['scripts/'+script])
    protect=c.load(doc/'preservation_before.json')
    changed=[p for p,h in protect.items() if not (lookup.ROOT/p).exists() or c.sha(lookup.ROOT/p)!=h]
    c.save(doc/'preservation.json',dict(files=len(protect),changed=changed,status='FAIL' if changed else 'PASS'))
    assert not changed,changed
    print('PASS: 보강 원문·조회·집중 회귀·보호 해시')

if __name__=='__main__':main()
