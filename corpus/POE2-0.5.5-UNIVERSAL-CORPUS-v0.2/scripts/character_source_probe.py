"""Character System 대표 조사 원문 보존. 지정 URL만 요청하며 전수 수집하지 않는다."""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import urllib.request
import urllib.error

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'research/character_source_probe'
def load(path):return json.loads(path.read_text(encoding='utf-8'))
def save(path,value):
    path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def fetch(url,kind='live',version='version_unconfirmed'):
    manifest=load(OUT/'manifest.json') if (OUT/'manifest.json').exists() else []
    old=next((r for r in manifest if r['request_url']==url),None)
    if old:
        assert sha(OUT/old['path'])==old['sha256'];return old
    request=urllib.request.Request(url,headers={'User-Agent':'PoE2-Corpus-Character-Research/1.0','Accept':'*/*'})
    stamp=dt.datetime.now(dt.timezone.utc).isoformat()
    try:
        with urllib.request.urlopen(request,timeout=60) as response:
            body=response.read();status=response.status;final=response.url;ctype=response.headers.get('Content-Type')
    except urllib.error.HTTPError as error:
        body=error.read();status=error.code;final=error.url;ctype=error.headers.get('Content-Type')
    path='sources/'+hashlib.sha256(url.encode()).hexdigest()[:20]+'.bin'
    (OUT/path).parent.mkdir(parents=True,exist_ok=True);(OUT/path).write_bytes(body)
    record=dict(request_url=url,final_url=final,collected_at=stamp,http_status=status,content_type=ctype,
                bytes=len(body),sha256=hashlib.sha256(body).hexdigest(),path=path,source_kind=kind,version_status=version)
    manifest.append(record);save(OUT/'manifest.json',manifest);return record
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('url');parser.add_argument('--kind',default='live');parser.add_argument('--version',default='version_unconfirmed')
    args=parser.parse_args();print(json.dumps(fetch(args.url,args.kind,args.version),ensure_ascii=False))
