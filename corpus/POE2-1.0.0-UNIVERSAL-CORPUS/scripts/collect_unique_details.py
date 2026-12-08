"""고유 상세 별도 수집: 정확한 후보 URL만 순차 요청하고 원문을 보존한다."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import json
import re
import sys
import time
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from collect_supported_by import DOM, ROOT, sha, load, save

OUT = ROOT / 'collections/poe2db_unique_details'
PROBE = ROOT / 'research/unique_detail_probe'
def now(): return datetime.now(timezone.utc).isoformat()
def guard():
    return {p.relative_to(ROOT).as_posix():sha(p.read_bytes()) for d in ['raw','baseline','db','derived','human_corpus','docs','research','collections'] for p in (ROOT/d).rglob('*') if p.is_file() and OUT not in p.parents and not p.name.endswith(('-wal','-shm'))}
def ancestors(n):
    while n.parent:
        n=n.parent
        yield n

def parse(html, url):
    root=DOM(html).root
    nodes=list(root.walk())
    def evidence(n):
        return {'line':n.line,'class':n.a.get('class',''),'text':n.text(), 'links':[dict(a.a) for a in n.walk() if a.tag=='a'],
                'numeric_tokens':re.findall(r'[+-]?\d+(?:\.\d+)?',n.text()),'numeric_interpretation':'원문 수치 토큰. 범위·단위·조건은 원문 전체와 함께 해석해야 함.'}
    def fields(n):
        out=[]
        for x in n.walk():
            classes=x.a.get('class','').split()
            kind=next((c for c in ['typeLine','itemName','requirements','property','implicitMod','explicitMod','mutatedMod'] if c in classes),None)
            if kind:
                markers=sorted({c for z in x.walk() for c in z.a.get('class','').split() if c.startswith('colour')})
                out.append(dict(evidence(x),field=kind,colour_markers=markers,
                    calculation_context='사이트 colourAugmented 표시: 증강 표시값. 품질/계산 적용 범위 미확정' if kind=='property' and 'colourAugmented' in markers else '원문 표시값. 기본값/최종값 계산 맥락 미확정',
                    conditions='옵션·요구사항·property 원문 전체에 보존. 별도 수치로 조건을 제거하지 않음.'))
        return out
    popups=[]
    for n in nodes:
        if not n.cls('newItemPopup'):continue
        role='unique_display' if n.cls('UniquePopup') else ('base_display' if n.cls('NormalPopup') else 'context_unconfirmed')
        if n.cls('craftPopup'):role='crafting_example'
        if n.cls('notablePopup'):role='related_notable_popup'
        popups.append(dict(evidence(n),source_representation_id=f'{sha(url.encode())[:16]}:popup:{len(popups)}',role=role,
            unlabelled_footer_text=[evidence(x) for x in n.walk() if x.tag=='div' and not x.a.get('class') and x.parent and x.parent.cls('content') and x.text()],
            fields=fields(n),container_path=[{'tag':a.tag,'id':a.a.get('id'),'class':a.a.get('class')} for a in ancestors(n)][:5],
            game_identity_status='연결 미확정',calculation_status='기본값/옵션 반영 범위 미확정. colourAugmented는 사이트 표시 근거이며 전체 계산 검증이 아님.',
            quality_context='표기된 원문/개별 예시 외 미확정'))
    cultivated=[];mutation_comparisons=[]
    for n in nodes:
        if n.tag=='tr' and any(x.cls('mutatedMod') for x in n.walk()):
            is_item=any(x.tag=='a' and 'Poe_Data_UniqueItems_hover' in x.a.get('data-hover','') for x in n.walk())
            target=cultivated if is_item else mutation_comparisons
            target.append(dict(evidence(n),fields=fields(n),role='cultivated_source_row' if is_item else 'mutation_comparison_row',game_identity_status='연결 미확정'))
    pairs=[]
    for n in nodes:
        cells=[c for c in n.children if hasattr(c,'tag') and c.tag in {'td','th'}]
        if n.tag=='tr' and len(cells)==2:pairs.append(dict(evidence(n),key=cells[0].text(),value=cells[1].text()))
    examples=[];errors=[]
    for n in nodes:
        if n.tag=='pre' or 'white-space-collapse' in n.a.get('style',''):
            if not n.text().startswith('{'):continue
            try:
                value=json.loads(n.text())
                if isinstance(value,dict) and 'properties' in value:examples.append({'line':n.line,'value':value,'role':'embedded_item_example','limit':'개별 품질/ilvl/roll 예시. 일반 고유 또는 베이스 수치에 합치지 않음.'})
            except ValueError:errors.append(dict(evidence(n),error='embedded_json_parse_failure'))
    metadata=[p for p in pairs if p['key']=='Type' and p['value'].startswith('Metadata/')]
    ids=[p for p in pairs if p['key'] in ['Id','UniqueId','ItemType']]
    return {'status':'parse_failure' if errors or not popups else 'success','popups':popups,'cultivated_rows':cultivated,
        'embedded_item_examples':examples,'table_rows':pairs,'mutation_comparison_rows':mutation_comparisons,'base_metadata':metadata,'identity_rows_unscoped':ids,
        'unique_internal_id':{'status':'연결 미확정' if ids else '정상 페이지에 명시 ID 행 없음','value':None},
        'base_links':[p for p in pairs if p['key'] in ['BaseType','베이스 유형']],
        'version_mentions':[p for p in pairs if p['key']=='Release Version'],
        'english_name':{'status':'PoE2DB 영문 페이지 원문' if '/us/' in url else 'PoE2DB 팝업 하단 영문 후보: 무표제 원문, 공식 대조 별도',
            'values':[{'representation_id':p['source_representation_id'],'evidence':p['unlabelled_footer_text']} for p in popups if p['unlabelled_footer_text']],
            'official_status':'공식 출처 대조 미완료'},
        'errors':errors,'version':'version_unconfirmed',
        'unclassified_mutated_blocks':[evidence(n) for n in nodes if n.cls('mutatedMod') and not any(a.tag=='tr' for a in ancestors(n))]}

def collect(args):
    OUT.mkdir(parents=True,exist_ok=True)
    (OUT/'html').mkdir(exist_ok=True)
    if not (OUT/'protected_before.json').exists():save(OUT/'protected_before.json',guard())
    candidates=load(PROBE/'collection_candidates.json')
    save(OUT/'candidates.json',candidates)
    path=OUT/'manifest.json'
    manifest=load(path) if path.exists() else {'status':'AUDITED_PARTIAL','version':'version_unconfirmed','records':[], 'runs':[]}
    known={r['requested_url']:r for r in manifest['records']}
    # Copy successful pilot bytes, keeping the actual original collection timestamp.
    for original in load(PROBE/'manifest.json')['records']:
        if original['response_status']!=200 or original['requested_url'] in known:continue
        body=(ROOT/original['path']).read_bytes()
        assert sha(body)==original['sha256']
        dest=OUT/'html'/(sha(original['requested_url'].encode())+'.html');dest.parent.mkdir(exist_ok=True);dest.write_bytes(body)
        known[original['requested_url']]=dict(original,path=dest.relative_to(ROOT).as_posix(),reused_from=original['path'],role='representative_reused')
    run={'started_at':now(),'command':sys.argv,'python':sys.executable,'delay':args.delay,'retry_limit':args.retries,'stop_after_consecutive_failures':3}
    manifest['runs'].append(run)
    def checkpoint():
        manifest['records']=list(known.values());save(path,manifest)
    checkpoint();failures=0;requested=0
    for candidate in candidates['pages']:
        url=candidate['page_url'];previous=known.get(url)
        if previous and previous.get('response_status')==200:
            if sha((ROOT/previous['path']).read_bytes())!=previous['sha256']:raise ValueError('캐시 해시 불일치')
            continue
        if previous and not args.retry_failed:continue
        if args.limit and requested>=args.limit:break
        attempts=list(previous.get('attempts',[])) if previous else []
        for attempt in range(args.retries+1):
            time.sleep(args.delay*(attempt+1));body=b''
            record={'requested_url':url,'final_url':None,'response_status':None,'collected_at':now(),'version':'version_unconfirmed','role':'candidate'}
            try:
                with urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=40) as response:
                    body=response.read();record.update(final_url=response.url,response_status=response.status,content_type=response.headers.get('Content-Type'))
            except HTTPError as e:body=e.read();record.update(final_url=e.url,response_status=e.code,error=str(e))
            except (URLError,TimeoutError,OSError) as e:record['error']=str(e)
            dest=OUT/'html'/(sha(url.encode())+f'-{len(attempts)}.html');dest.write_bytes(body)
            record.update(path=dest.relative_to(ROOT).as_posix(),bytes=len(body),sha256=sha(body))
            attempts.append(dict(record));record['attempts']=list(attempts);known[url]=record;checkpoint()
            # Access denial is recorded, never retried. Only transient server failures get bounded retries.
            if record['response_status'] not in [500,502,503,504]:break
        requested+=1
        failures=0 if record['response_status']==200 else failures+1
        print(f'{requested}: {url} {record["response_status"]} {record["bytes"]}',flush=True)
        if failures>=3:
            run['stop_reason']='연속 수집 실패 3개: 원인 검토 후 재개 필요';break
    run['finished_at']=now();checkpoint()
    print('수집 실행 종료',flush=True)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--collect',action='store_true');p.add_argument('--delay',type=float,default=1.0);p.add_argument('--retries',type=int,default=1);p.add_argument('--limit',type=int);p.add_argument('--retry-failed',action='store_true')
    args=p.parse_args()
    if args.delay<0.5 or not 0<=args.retries<=2:p.error('delay >= 0.5, retries 0..2')
    if args.collect:collect(args)
if __name__=='__main__':main()
