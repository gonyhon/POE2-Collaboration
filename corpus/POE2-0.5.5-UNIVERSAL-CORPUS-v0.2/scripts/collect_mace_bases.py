"""저장 한손 철퇴 후보만 순차 확보. 기존 성공본 재사용, 실패 재시도/우회 없음."""
import hashlib,json,time,urllib.request,urllib.error
from pathlib import Path
from datetime import datetime,timezone
from lxml import html
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'collections/poe2db_mace_bases/20260919'
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def structure(body):
    try:
        d=html.fromstring(body);title=d.xpath('string(//title)');pop=d.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," NormalPopup ")]')
        types=[n for n in d.xpath('//tr') if len(n.xpath('./td'))>1 and n.xpath('./td')[0].text_content().strip()=='Type' and n.xpath('./td')[1].text_content().strip().startswith('Metadata/')]
        return {'status':'base_detail_observed' if title and pop and types else 'structure_unconfirmed','title':title,'normal_popups':len(pop),'type_rows':len(types)}
    except Exception as e:return {'status':'parsing_failed','error':str(e)}
def objects(x):
    if isinstance(x,dict):
        yield x
        for v in x.values():yield from objects(v)
    elif isinstance(x,list):
        for v in x:yield from objects(v)
def inventory(urls):
    found={};scanned=[]
    manifests=[p for base in ('research','collections') for p in (ROOT/base).rglob('manifest.json') if OUT not in p.parents]
    for mf in manifests:
        scanned.append(mf.relative_to(ROOT).as_posix())
        for r in objects(read(mf)):
            url=r.get('requested_url',r.get('request_url',r.get('url')))
            if url not in urls:continue
            status=r.get('response_status',r.get('http_status',r.get('status')))
            path=r.get('local_path',r.get('path'))
            if status!=200 or not isinstance(path,str):continue
            possible=[ROOT/path,mf.parent/path]
            fp=next((x for x in possible if x.is_file()),None)
            if fp is None:continue
            body=fp.read_bytes()
            if hashlib.sha256(body).hexdigest()!=r.get('sha256') or len(body)!=r.get('bytes'):continue
            proof=structure(body)
            if proof['status']!='base_detail_observed':continue
            found.setdefault(url,{'request_url':url,'final_url':r.get('final_url',url),'http_status':200,'collected_at':r.get('collected_at',r.get('fetched_at')),'sha256':r['sha256'],'bytes':len(body),'local_path':fp.relative_to(ROOT).as_posix(),'origin':'reused','original_manifest':mf.relative_to(ROOT).as_posix(),'original_record':r,'structure':proof,'version_status':'version_unconfirmed'})
    return found,scanned

def main():
    c=read(ROOT/'research/base_source_probe/candidates.json');urls=c['distinct_urls']
    records=read(OUT/'manifest.json')['records'] if (OUT/'manifest.json').exists() else []
    found,scanned=inventory(urls);save(OUT/'reuse_inventory.json',{'manifest_paths_checked':scanned,'usable_candidate_urls':list(found)})
    for url in urls:
        if any(r['request_url']==url for r in records):continue
        if url in found:r=found[url]
        else:
            time.sleep(1.5)
            r={'request_url':url,'origin':'new','version_status':'version_unconfirmed','collected_at':datetime.now(timezone.utc).isoformat()}
            response=None
            try:response=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; source research)'}),timeout=35)
            except urllib.error.HTTPError as e:response=e
            except Exception as e:r.update(http_status=None,status='request_failed',error=str(e))
            if response is not None:
                body=response.read();fp=OUT/'html'/(hashlib.sha256(url.encode()).hexdigest()[:16]+'.html');fp.parent.mkdir(parents=True,exist_ok=True);fp.write_bytes(body)
                r.update(final_url=response.geturl(),http_status=response.status,bytes=len(body),sha256=hashlib.sha256(body).hexdigest(),local_path=fp.relative_to(ROOT).as_posix(),content_type=response.headers.get('Content-Type'))
                r['structure']=structure(body) if response.status==200 else {'status':'access_failed' if response.status in (401,403,429) else 'http_failed'}
        r['status']=r.get('structure',{}).get('status',r.get('status'))
        r['source_row_ids']=[row['source_row_id'] for row in c['cards'] if any(a['url']==url for a in row['name_links'])]
        records.append(r);save(OUT/'manifest.json',{'status':'AUDITED_PARTIAL','candidate_count':len(urls),'records':records})
        print(json.dumps({'url':url,'origin':r['origin'],'status':r['status']},ensure_ascii=False),flush=True)
if __name__=='__main__':main()
