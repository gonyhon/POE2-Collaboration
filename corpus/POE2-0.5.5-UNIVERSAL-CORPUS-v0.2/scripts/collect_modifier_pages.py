"""승인된 저장 후보 URL만 순차 수집. 정규화·CDN·후속 링크 요청 없음."""
import argparse
import hashlib
import json
import time
import urllib.request
import urllib.error
from datetime import datetime,timezone
from pathlib import Path
from urllib.parse import urldefrag,urljoin,urlsplit
from collections import Counter
import normalize_modifier_pilot as pilot

ROOT=pilot.ROOT
OUT=ROOT/'collections/poe2db_modifier_pages'
CANDIDATES=pilot.INPUT/'candidates.json'

def digest(data):return hashlib.sha256(data).hexdigest()
def save(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');tmp.replace(path)

class RestrictedRedirect(urllib.request.HTTPRedirectHandler):
    def __init__(self,allowed):self.allowed=set(allowed)
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        if urldefrag(newurl)[0] not in self.allowed:return None
        return super().redirect_request(req,fp,code,msg,headers,newurl)

def inspect_page(body,status,url):
    if status in (401,403):return dict(candidate_status='access_failure',data_status='http_access_failure',language_links=[])
    if status!=200:return dict(candidate_status='response_anomaly',data_status='http_not_success',language_links=[])
    try:
        text=body.decode('utf-8');doc=pilot.Document(text)
        path=urlsplit(url).path.split('/',2)[-1]
        links=[a for a in doc.anchors(url) if urlsplit(a['url']).path.split('/',2)[-1]==path
               and urlsplit(a['url']).path.split('/')[1:2] in [[lang] for lang in ['tw','cn','us','kr','ru','jp','fr','de','th','pt','sp']]]
        title=' '.join(n.text() for n in doc.nodes('title'))
        views=pilot.extract_views(text)
        valid=bool('PoE2DB' in title and all(isinstance(v['value'].get('baseitem'),dict) and any(isinstance(x,list) for x in v['value'].values()) for v in views))
        return dict(candidate_status='success' if valid else 'response_anomaly',data_status='embedded_data_validated' if valid else 'page_structure_unconfirmed',
                    title=title,language_links=links,modsview_calls=len(views),page_contexts=[v['value'].get('baseitem') for v in views])
    except (ValueError,UnicodeDecodeError) as e:
        return dict(candidate_status='response_anomaly',data_status='parsing_unsupported' if isinstance(e,pilot.ParsingUnsupported) else 'data_not_validated',
                    parsing_error=str(e),language_links=locals().get('links',[]),title=locals().get('title',''))

def candidate_input():
    data=pilot.read(CANDIDATES);urls=data['unique_page_urls']
    source_url='https://poe2db.tw/kr/Modifiers'
    source=next(r for r in pilot.read(pilot.INPUT/'manifest.json') if r['url']==source_url)
    body=(pilot.INPUT/source['path']).read_bytes();assert digest(body)==source['sha256']
    links=[a for a in pilot.Document(body.decode('utf-8')).anchors(source_url) if '#ModifiersCalc' in a['url']]
    assert sorted({urldefrag(a['url'])[0] for a in links})==sorted(urls)
    assert len(urls)==len(set(urls))
    return data,urls,source

def verify(out=OUT):
    m=pilot.read(out/'manifest.json');_,urls,_=candidate_input()
    assert {r['request_url'] for r in m['records']}==set(urls)
    assert len(m['records'])==len(urls)
    for r in m['records']:
        assert r['candidate_status'] in ('success','access_failure','response_anomaly','unprocessed')
        assert r['version_status']=='version_unconfirmed'
        if r.get('http_success'):assert r['final_url'] in urls
        if r['candidate_status']=='success':assert r['http_status']==200 and r['data_status']=='embedded_data_validated'
        if r.get('path'):
            body=(out/r['path']).read_bytes();assert digest(body)==r['sha256'];assert len(body)==r['bytes']
            if r['acquisition']=='reused':
                origin=r['reused_source'];assert origin['sha256']==r['sha256'];assert origin['collected_at']==r['collected_at']
    summary=dict(status='PASS',corpus_status='AUDITED_PARTIAL',candidates=len(urls),
        outcomes={status:sum(r['candidate_status']==status for r in m['records']) for status in ('success','access_failure','response_anomaly','unprocessed')},
        acquisitions=dict(Counter(r.get('acquisition','unprocessed') for r in m['records'])),
        http_statuses=dict(Counter(str(r.get('http_status')) for r in m['records'])),
        data_statuses=dict(Counter(r.get('data_status','unprocessed') for r in m['records'])),
        stored_responses=sum(bool(r.get('path')) for r in m['records']),unprocessed=sum(r['candidate_status']=='unprocessed' for r in m['records']))
    save(out/'validation.json',summary);return summary

def collect(out=OUT,delay=1.5,max_pages=None):
    data,urls,source=candidate_input();out.mkdir(parents=True,exist_ok=True);mf=out/'manifest.json'
    if mf.exists():
        m=pilot.read(mf);assert m['candidate_sha256']==digest(CANDIDATES.read_bytes());verify(out)
    else:
        m=dict(status='AUDITED_PARTIAL',version_status='version_unconfirmed',candidate_path=CANDIDATES.relative_to(ROOT).as_posix(),
               candidate_sha256=digest(CANDIDATES.read_bytes()),discovery_source=source,
               policy='저장 후보 URL만. 순차 요청. 후보 밖 리디렉션·언어 페이지·CDN 요청 안 함. 파서 미지원은 수집 중단 사유 아님.',
               records=[dict(request_url=u,candidate_status='unprocessed',version_status='version_unconfirmed',
                             source_links=[a for a in data['class_links'] if urldefrag(a['url'])[0]==u]) for u in urls])
        save(mf,m)
    reuse={r['url']:r for r in pilot.read(pilot.INPUT/'manifest.json') if r['status']==200}
    opener=urllib.request.build_opener(RestrictedRedirect(urls));processed=0;last_request=None
    for row in m['records']:
        if row['candidate_status']!='unprocessed':continue
        if max_pages is not None and processed>=max_pages:break
        url=row['request_url'];origin=reuse.get(url);body=None
        if origin:
            body=(pilot.INPUT/origin['path']).read_bytes();assert digest(body)==origin['sha256']
            row.update(acquisition='reused',reused_source=origin,collected_at=origin['collected_at'],http_status=origin['status'],
                       final_url=origin['final_url'],content_type=origin.get('content_type'))
        else:
            if last_request is not None:time.sleep(max(0,delay-(time.monotonic()-last_request)))
            started=datetime.now(timezone.utc).isoformat();last_request=time.monotonic()
            row.update(acquisition='new',collected_at=started)
            try:
                req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; corpus source collection)'})
                try:response=opener.open(req,timeout=40)
                except urllib.error.HTTPError as e:response=e
                with response:
                    body=response.read();row.update(http_status=response.status,final_url=response.geturl(),content_type=response.headers.get('Content-Type'))
                    if response.headers.get('Location'):row['redirect_target']=urljoin(url,response.headers['Location'])
            except (OSError,urllib.error.URLError) as e:
                row.update(http_status=None,final_url=None,candidate_status='response_anomaly',data_status='request_failed',error=str(e))
        if body is not None:
            name='html/'+digest(url.encode())[:16]+'.html';dest=out/name;dest.parent.mkdir(exist_ok=True);dest.write_bytes(body)
            row.update(path=name,sha256=digest(body),bytes=len(body),http_success=row['http_status']==200)
            row.update(inspect_page(body,row['http_status'],row['final_url']))
        save(mf,m);processed+=1
        print(f"{sum(r['candidate_status']!='unprocessed' for r in m['records'])}/{len(urls)} {row['candidate_status']} {row.get('http_status')} {url}",flush=True)
    return verify(out)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description='Modifiers 승인 후보 원문 수집')
    parser.add_argument('--output-dir',type=Path,default=OUT);parser.add_argument('--delay',type=float,default=1.5)
    parser.add_argument('--max-pages',type=int);parser.add_argument('--verify-only',action='store_true');args=parser.parse_args()
    if args.delay<1:parser.error('요청 간격은 1초 이상이어야 합니다.')
    print(json.dumps(verify(args.output_dir) if args.verify_only else collect(args.output_dir,args.delay,args.max_pages),ensure_ascii=False))
