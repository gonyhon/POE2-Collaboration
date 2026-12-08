"""고유 상세 대표 출처 조사만 수행한다. 후보 전수 수집 기능은 없다."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys
import time
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from collect_supported_by import DOM

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'research/unique_detail_probe'
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
def protected():
    return {p.relative_to(ROOT).as_posix():sha(p.read_bytes()) for d in ['raw','db','derived','human_corpus','collections'] for p in (ROOT/d).rglob('*') if p.is_file() and not p.name.endswith(('-shm','-wal'))}
def inspect(html):
    dom=DOM(html).root
    headings=[{'tag':n.tag,'text':n.text(),'line':n.line} for n in dom.walk() if n.tag in {'h3','h4','h5'}]
    pairs=[]
    for tr in dom.walk():
        cells=[c for c in tr.children if hasattr(c,'tag') and c.tag in {'td','th'}]
        if tr.tag=='tr' and len(cells)==2:
            pairs.append({'key':cells[0].text(),'value':cells[1].text(),'line':tr.line,
                'links':[a.a for a in cells[1].walk() if a.tag=='a']})
    popups=[{'id':n.a.get('id'),'class':n.a.get('class'),'line':n.line,'text':n.text(),
        'blocks':[{'class':x.a.get('class'),'text':x.text(),'line':x.line} for x in n.walk() if x.tag in {'div','span'} and any(x.cls(c) for c in ['property','requirements','implicitMod','explicitMod','uniqueName','uniqueTypeLine','itemName','typeLine'])]}
        for n in dom.walk() if n.cls('newItemPopup') or n.cls('itemPopup') or n.cls('ItemPopup') or n.cls('UniquePopup')]
    ids=[{'tag':n.tag,**n.a,'line':n.line} for n in dom.walk() if n.a.get('id')]
    return {'headings':headings,'table_pairs':pairs,'popups':popups,'ids':ids}
def main(urls):
    before=protected();guard=OUT/'protected_before.json'
    if guard.exists() and load(guard)!=before:raise ValueError('기존 보호 자료 해시 변경')
    save(guard,before)
    reference=load(ROOT/'derived/unique_reference/reference.json')
    candidates=[{'page_url':g['page_url'],'slug':g['slug'],'group_id':g['group_id'],'source_rows':g['source_row_ids'],
        'hover_urls':sorted({reference['variants'][v]['hover_url'] for v in g['variant_ids']}),
        'representations':[{'row_id':v,'representation':reference['variants'][v]['representation']} for v in g['variant_ids']],
        'status':'candidate_not_collected_by_this_probe'} for g in reference['groups']]
    save(OUT/'collection_candidates.json',{'pages':candidates,'page_count':len(candidates),'row_count':len(reference['rows']),
        'dedup_ko':'요청 URL 중복만 제거. hover/원문 행/일반·Cultivated 표현은 보존. 동일 게임 항목 판정 아님.'})
    records=load(OUT/'manifest.json')['records'] if (OUT/'manifest.json').exists() else []
    known={r['requested_url']:r for r in records}
    for url in urls:
        if url in known and known[url]['response_status']==200 and sha((ROOT/known[url]['path']).read_bytes())==known[url]['sha256']:continue
        time.sleep(.8);body=b'';meta={'requested_url':url,'final_url':None,'collected_at':datetime.now(timezone.utc).isoformat(),'response_status':None,'version':'version_unconfirmed'}
        try:
            with urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=40) as response:
                body=response.read();meta.update(response_status=response.status,final_url=response.url,headers=dict(response.headers))
        except HTTPError as e:body=e.read();meta.update(response_status=e.code,final_url=e.url,error=str(e))
        key=sha(url.encode());path=OUT/'html'/f'{key}.html';path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(body)
        meta.update(path=path.relative_to(ROOT).as_posix(),sha256=sha(body),bytes=len(body));known[url]=meta
        save(OUT/'manifest.json',{'status':'AUDITED_PARTIAL','records':list(known.values())})
        if meta['response_status']==200:save(OUT/'inspection'/f'{key}.json',inspect(body.decode('utf-8',errors='replace')))
        print(url,meta['response_status'],len(body),flush=True)
    after=protected();save(OUT/'protected_after.json',after)
    save(OUT/'integrity.json',{'protected_files':len(before),'protected_unchanged':before==after,
        'response_hashes_match':all(sha((ROOT/r['path']).read_bytes())==r['sha256'] for r in known.values()),'candidate_pages':len(candidates),'fetched_pages':len(known)})
    if before!=after:raise ValueError('보호 파일 변경')
if __name__=='__main__':main(sys.argv[1:])
