"""명시한 대표 URL만 저장. 크롤링·재시도·기존 자료 수정 없음."""
import sys,json,hashlib,time,urllib.request,urllib.error
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parent
def fetch(url):
    path=ROOT/'manifest.json'
    rows=json.loads(path.read_text(encoding='utf-8')) if path.exists() else []
    prior=next((r for r in rows if r['url']==url),None)
    if prior:return prior
    record=dict(url=url,collected_at=datetime.now(timezone.utc).isoformat(),version_status='version_unconfirmed')
    try:
        response=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; source research)'}),timeout=40)
    except urllib.error.HTTPError as e:response=e
    except Exception as e:
        record.update(status=None,error=str(e));response=None
    if response:
        body=response.read();key=hashlib.sha256(url.encode()).hexdigest()[:16]
        dest=ROOT/'sources'/f'{key}.bin';dest.parent.mkdir(exist_ok=True);dest.write_bytes(body)
        record.update(status=response.status,final_url=response.geturl(),sha256=hashlib.sha256(body).hexdigest(),bytes=len(body),path=dest.relative_to(ROOT).as_posix(),content_type=response.headers.get('Content-Type'))
    rows.append(record);path.write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(record,ensure_ascii=False),flush=True);time.sleep(1)
    return record
if __name__=='__main__':
    for url in sys.argv[1:]:fetch(url)
