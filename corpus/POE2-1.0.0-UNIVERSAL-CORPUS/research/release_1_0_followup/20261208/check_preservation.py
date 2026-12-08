import datetime,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
def digest(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  while chunk:=f.read(1024*1024):h.update(chunk)
 return h.hexdigest()
before=json.loads((HERE/'before_hashes.json').read_text(encoding='utf8'))
protected=[]
for name,expected in before['protected'].items():
 path=Path(name);actual=digest(path)
 protected.append({'path':name,'bytes':path.stat().st_size,'before_sha256':expected,'after_sha256':actual,'same':expected==actual})
existing=[]
for name,expected in before['editable'].items():
 path=ROOT/name;backup=HERE/'before'/name
 existing.append({'path':name,'bytes':path.stat().st_size,'before_sha256':expected,'after_sha256':digest(path),
                  'backup_sha256':digest(backup),'backup_matches_before':expected==digest(backup)})
source=[]
for row in json.loads((HERE/'sources/manifest.json').read_text(encoding='utf8')):
 path=ROOT/row['path'];actual=digest(path)
 source.append({'path':row['path'],'bytes':path.stat().st_size,'sha256':actual,
                'same':path.stat().st_size==row['bytes'] and actual==row['sha256']})
result={'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'scope':'사전 기록한 보호5파일·변경 대상 사본·신규 저장 응답7파일의 해시 대조. 원본 폴더 전체 재감사 아님.',
        'protected':protected,'tracked_existing_files':existing,'source_responses':source,
        'pass':all(r['same'] for r in protected+source) and all(r['backup_matches_before'] for r in existing)}
(HERE/'preservation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({'pass':result['pass'],'protected_files':len(protected),'protected_same':sum(r['same'] for r in protected),
                  'original_backups':len(existing),'source_responses':len(source),
                  'unchanged_existing':[r['path'] for r in existing if r['before_sha256']==r['after_sha256']]},ensure_ascii=False))
if not result['pass']:raise SystemExit(1)
