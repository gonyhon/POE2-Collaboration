"""한국어 패시브 공개 원문 수집/최소 정리. 수집 시점별 디렉터리를 유지한다."""
import argparse,datetime,hashlib,json,time,urllib.request,urllib.error
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SNAPSHOT='20260918'
def folder(snapshot):return ROOT/'collections/poe2db_korean_passives'/snapshot
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def digest(b):return hashlib.sha256(b).hexdigest()
def fetch(url,reason,snapshot=SNAPSHOT):
    out=folder(snapshot);mf=out/'manifest.json';rows=load(mf) if mf.exists() else []
    old=next((r for r in rows if r['request_url']==url),None)
    if old:
        if old.get('path'):assert digest((ROOT/old['path']).read_bytes())==old['sha256']
        print(json.dumps(old,ensure_ascii=False));return old
    time.sleep(1.2);r=dict(request_url=url,discovery_reason=reason,collected_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),version_status='version_unconfirmed',snapshot=snapshot)
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; local research archive)','Accept-Language':'ko,en;q=0.8'})
        with urllib.request.urlopen(req,timeout=50) as response:
            body=response.read();r.update(final_url=response.url,http_status=response.status,content_type=response.headers.get('Content-Type'),response_headers=dict(response.headers))
        r['status']='http_success_content_unchecked'
    except urllib.error.HTTPError as e:
        body=e.read();r.update(final_url=e.url,http_status=e.code,status='access_denied' if e.code in (401,403,429) else 'http_failure',error=str(e))
    except (urllib.error.URLError,TimeoutError) as e:
        body=None;r.update(status='request_failure',error=str(e),http_status=None)
    if body is not None:
        path=out/'responses'/(digest(url.encode())[:20]+'.bin');path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(body)
        r.update(path=path.relative_to(ROOT).as_posix(),bytes=len(body),sha256=digest(body))
    rows.append(r);save(mf,rows);print(json.dumps(r,ensure_ascii=False));return r
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('url');ap.add_argument('--reason',required=True);ap.add_argument('--snapshot',default=SNAPSHOT);a=ap.parse_args();fetch(a.url,a.reason,a.snapshot)
