"""공식 공개 응답 별도 보존. 실제 페이지가 참조한 URL만 명시 입력한다."""
import argparse,datetime,hashlib,json,re,urllib.request,urllib.error
from pathlib import Path
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'research/release_1_0_followup/20261208/sources'
def main():
 p=argparse.ArgumentParser();p.add_argument('url');a=p.parse_args()
 if urlsplit(a.url).hostname not in {'pathofexile2.com','www.pathofexile2.com','web.poecdn.com','api.pathofexile.com','api.github.com','raw.githubusercontent.com'}:p.error('공식 출처만 허용')
 OUT.mkdir(parents=True,exist_ok=True)
 manifest=OUT/'manifest.json';rows=json.loads(manifest.read_text(encoding='utf8')) if manifest.exists() else []
 if any(r['request_url']==a.url for r in rows):print('이미 기록됨; 재요청하지 않음');return
 row={'request_url':a.url,'collected_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  with urllib.request.urlopen(urllib.request.Request(a.url,headers={'User-Agent':'Mozilla/5.0'}),timeout=45) as response:
   body=response.read();row.update(final_url=response.url,http_status=response.status,content_type=response.headers.get('Content-Type'))
 except urllib.error.HTTPError as e:
  body=e.read();row.update(final_url=e.url,http_status=e.code,error=str(e))
 except Exception as e:body=b'';row.update(http_status=None,error=str(e))
 key=hashlib.sha256(a.url.encode()).hexdigest()[:16];file=OUT/(key+'.bin');file.write_bytes(body)
 row.update(path=file.relative_to(ROOT).as_posix(),bytes=len(body),sha256=hashlib.sha256(body).hexdigest())
 rows.append(row);manifest.write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')
 print(json.dumps(row,ensure_ascii=False));text=body.decode('utf8','replace')
 print('SCRIPTS',re.findall(r'<script[^>]+src="([^"]+)',text));print('TAIL',text[-3500:] if len(body)<15000 else text[:400])
if __name__=='__main__':main()
