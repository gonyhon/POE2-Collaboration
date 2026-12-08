"""저장 Abyssal Lich 링크에 한정한 별도 보강 수집·정규화. 기존 snapshot 쓰기 없음."""
import argparse
import hashlib
import shutil
import time
import urllib.request
import urllib.error
from collections import Counter
from pathlib import Path
from urllib.parse import urljoin
import collect_ascendancy_details as c
from ascendancy_html_audit import AuditHTML

ROOT=c.ROOT
OUT=ROOT/'collections/poe2db_abyssal_supplement'
DOC=ROOT/'docs/abyssal_supplement'
DERIVED=ROOT/'derived/abyssal_supplement'
REVIEW=Path('C:/Users/gonyh/AppData/Local/Temp/store_refresh_review_zfv7rms1')
EVIDENCE=ROOT/'research/character_lookup_review/store_refresh_review_zfv7rms1'

def prepare():
    OUT.mkdir(parents=True,exist_ok=True);DOC.mkdir(parents=True,exist_ok=True)
    protected=DOC/'preservation_before.json'
    allowed={'STATUS.md','docs/character_lookup/REPORT.md','docs/character_lookup/README.md','scripts/character_lookup.py','scripts/normalize_ascendancy_details.py'}
    if not protected.exists():
        c.save(protected,{p.relative_to(ROOT).as_posix():c.sha(p) for p in ROOT.rglob('*') if p.is_file() and not any(x in p.parts for x in ('.git','__pycache__')) and p.relative_to(ROOT).as_posix() not in allowed and DOC not in p.parents and OUT not in p.parents and DERIVED not in p.parents and EVIDENCE not in p.parents and p.name!='abyssal_supplement.py'})
    evidence=[]
    if REVIEW.is_dir():
        for p in REVIEW.rglob('*'):
            if not p.is_file():continue
            target=EVIDENCE/p.relative_to(REVIEW);target.parent.mkdir(parents=True,exist_ok=True)
            if target.exists() and c.sha(target)!=c.sha(p):raise ValueError('검토 증거 충돌')
            if not target.exists():shutil.copy2(p,target)
            assert target.read_bytes()==p.read_bytes()
            evidence.append(dict(source=str(p),saved=target.relative_to(ROOT).as_posix(),bytes=p.stat().st_size,sha256=c.sha(p)))
    c.save(DOC/'review_provenance.json',dict(source=str(REVIEW),accessible=REVIEW.is_dir(),copied_at=c.now(),files=evidence,
        user_report='동일 Store 결함 해소·이번 재검토 범위 새 필수 결함 없음',scope='저장 자료 조회 단계'))
    manifest=c.load(c.OUT/'manifest.json');source=next(r for r in manifest if r['request_url']=='https://poe2db.tw/kr/Abyssal_Lich')
    path=c.OUT/source['path'];assert c.sha(path)==source['sha256']
    html=path.read_bytes().decode('utf-8');dom=AuditHTML(html)
    known={url for r in manifest if r.get('path') and r.get('http_status')==200 for url in (r['request_url'],r.get('final_url',r['request_url']))}
    rows=[]
    for node in dom.select('PassiveSkills'):
        if node['tag']!='a' or not node['attrs'].get('href'):continue
        href=node['attrs']['href'];url=urljoin(source['request_url'],href)
        rows.append(dict(source_row_id=source['sha256'][:16]+':abyssal-link:'+str(node['start']),card_order=len(rows),
            korean_title=node['text'],detail_url=url,hover_url=node['attrs'].get('data-hover'),href=href,
            character_start=node['start'],character_end=node['end'],html=html[node['start']:node['end']],existing_collected=url in known))
    missing=list(dict.fromkeys(r['detail_url'] for r in rows if not r['existing_collected']))
    old=c.load(ROOT/'docs/character_lookup/abyssal_followup.json')
    candidate=dict(source=dict(source,local_path=path.relative_to(ROOT).as_posix()),all_links=rows,rows=[r for r in rows if r['detail_url'] in missing],
        urls=missing,counts=dict(links=len(rows),distinct_urls=len({r['detail_url'] for r in rows}),missing_urls=len(missing)),
        previous_missing_urls_equal=set(missing)=={r['url'] for r in old['items']})
    c.save(OUT/'candidates.json',candidate);print(candidate['counts'])

def collect(delay=1.2):
    candidates=c.load(OUT/'candidates.json')
    manifest=c.load(OUT/'manifest.json') if (OUT/'manifest.json').exists() else [dict(request_url=url,status='not_processed',
        source_row_ids=[r['source_row_id'] for r in candidates['rows'] if r['detail_url']==url],role='abyssal_supplement',
        version_status='version_unconfirmed',collection_id='abyssal_supplement',attempts=[]) for url in candidates['urls']]
    assert {r['request_url'] for r in manifest}==set(candidates['urls'])
    c.save(OUT/'manifest.json',manifest);requests=0;cached=0;consecutive=0
    for r in manifest:
        if r['status']!='not_processed':
            if r.get('path'):assert c.sha(OUT/r['path'])==r['sha256'] and (OUT/r['path']).stat().st_size==r['bytes']
            cached+=1;continue
        url=r['request_url'];body=None
        for retry in range(2):
            time.sleep(delay*(retry+1));stamp=c.now();requests+=1
            try:
                request=urllib.request.Request(url,headers={'User-Agent':'PoE2-Corpus-Ascendancy-Research/1.0','Accept':'text/html'})
                try:
                    with urllib.request.urlopen(request,timeout=40) as response:body=response.read();status=response.status;final=response.url;ctype=response.headers.get('Content-Type')
                except urllib.error.HTTPError as e:body=e.read();status=e.code;final=e.url;ctype=e.headers.get('Content-Type')
                path='responses/'+hashlib.sha256(url.encode()).hexdigest()[:20]+f'.{len(r["attempts"])+1}.html'
                (OUT/path).parent.mkdir(parents=True,exist_ok=True);(OUT/path).write_bytes(body)
                attempt=dict(request_url=url,final_url=final,collected_at=stamp,http_status=status,content_type=ctype,path=path,bytes=len(body),sha256=hashlib.sha256(body).hexdigest())
                r['attempts'].append(attempt);r.update(attempt)
                if status<500:break
            except (urllib.error.URLError,OSError,TimeoutError) as e:r['attempts'].append(dict(collected_at=stamp,http_status=None,error=str(e)))
            c.save(OUT/'manifest.json',manifest)
        if body is None:r.update(status='request_failed',http_status=None)
        else:
            inspected=c.inspect_html(body,url);r['structure_status']=inspected['structure_status'];r['redirected']=r['final_url']!=url
            r['status']='access_failed' if r['http_status'] in (401,403,429) else 'http_failed' if r['http_status']!=200 else 'stored' if r['structure_status']=='detail_structure_observed' else r['structure_status']
        c.save(OUT/'manifest.json',manifest)
        print(r['request_url'],r['status'],flush=True)
        consecutive=consecutive+1 if r['status'] in ('request_failed','access_failed','http_failed','http_success_error_page') else 0
        if consecutive>=3:break
    for r in manifest:r['same_final_url_candidates']=[x['request_url'] for x in manifest if x is not r and r.get('final_url') and x.get('final_url')==r['final_url']]
    c.save(OUT/'manifest.json',manifest)
    run=dict(at=c.now(),network_requests=requests,cached=cached,statuses=dict(Counter(r['status'] for r in manifest)))
    history=c.load(OUT/'runs.json') if (OUT/'runs.json').exists() else [];history.append(run);c.save(OUT/'runs.json',history);print(run)

def normalize():
    import normalize_ascendancy_details as n
    manifest=c.load(OUT/'manifest.json');accepted=[dict(r,original_manifest_index=i) for i,r in enumerate(manifest) if r['status'] in ('stored','structure_unconfirmed') and r.get('http_status')==200]
    data=n.normalize(candidate=c.load(OUT/'candidates.json'),manifest=accepted,collection=OUT)
    for p in data['pages']:
        p['provenance']['normalized_path']='derived/abyssal_supplement/normalized.json'
        expr=[e for e in data['expressions'] if e['page_id']==p['record_id']]
        pops=[r for r in data['popups'] if r['page_id']==p['record_id']]
        p['expression_popup_binding']='same_page_unique_ascendancy_class' if len(expr)==1 and sum(r['role']=='main_ascendancy_popup' for r in pops)==1 else 'page_candidates_unconfirmed'
        for r in pops:
            r['interpretation_status']='document_css_role_only'
            r['interpretation_note']='ascendancyPassivePopup 외 팝업은 별도 원문; passivePopup의 개별 Attr 대응은 이름/순번으로 확정하지 않음'
        if p['expression_popup_binding']=='page_candidates_unconfirmed':data['followups'].append(dict(page_id=p['record_id'],kind='expression_popup_binding_unconfirmed',reason='복수 표/본 팝업 또는 passivePopup 구조: 페이지 후보 보존, 효과 자동 할당 안 함'))
    data['collection_id']='abyssal_supplement'
    data['collection_outcomes']=manifest
    DERIVED.mkdir(parents=True,exist_ok=True);n.write(data,DERIVED)
    (DERIVED/'INDEX.md').write_text('# Abyssal Lich 별도 보강 원문 색인\n\nAUDITED_PARTIAL · version_unconfirmed\n\n페이지 수는 신규 게임 노드 수가 아니다. 복수 표현 페이지의 표와 팝업 귀속은 미확정 후보를 유지한다.\n\n'+
        '\n'.join('- '+r['korean_title']+' · '+r['detail_url']+' · `'+r['source_row_id']+'`' for r in data['source_rows'])+'\n',encoding='utf-8')
    print({a:len(data[a]) for a in ('pages','expressions','popups','effects','other_effect_blocks','official_links')})

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('action',choices=['prepare','collect','normalize']);a=p.parse_args()
    globals()[a.action]()
