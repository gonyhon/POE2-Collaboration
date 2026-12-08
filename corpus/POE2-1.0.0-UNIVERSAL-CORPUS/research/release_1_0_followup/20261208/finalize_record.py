import datetime,hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
def entry(path):
 body=path.read_bytes()
 return {'path':path.relative_to(ROOT).as_posix(),'bytes':len(body),'sha256':hashlib.sha256(body).hexdigest()}
before=json.loads((HERE/'before_hashes.json').read_text(encoding='utf8'))
paths=[ROOT/p for p in before['editable']]
paths += [ROOT/p for p in [
 'scripts/build_release_reference.py','scripts/capture_release_source.py','scripts/release_query.cjs',
 'tests/test_release_reference.py','human_corpus/SOURCE_INDEX.md']]
paths += list((ROOT/'docs/release_1_0').glob('*.md'))
rows=[entry(p) for p in sorted(set(paths))]
missing=[]
for path in [ROOT/'README_1.0.0.md',ROOT/'SCHEMA.md',*list((ROOT/'docs/release_1_0').glob('*.md'))]:
 for link in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf8')):
  if '://' in link or link.startswith('#') or link.endswith('after_hashes.json'):continue
  if not (path.parent/link.split('#')[0]).resolve().exists():missing.append([str(path),link])
report={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':rows,
        'source_manifest':entry(HERE/'sources/manifest.json'),'before_hashes':entry(HERE/'before_hashes.json'),
        'preservation':entry(HERE/'preservation.json'),'cli_result':entry(HERE/'queries_134413/result.json'),
        'documentation_missing_links':missing,
        'unit_test_observation':{'origin':'Codex execution output observed; not a separately saved raw test transcript',
         'command':[before['python'],'-X','utf8','-B','tests/test_release_reference.py'],
         'exit_code':0,'tests_run':14,'result':'OK','environment':'Windows / Python 3.12.14'},
        'review_status':'self_checked_independent_review_pending',
        'not_hashed':'이 manifest 자체(자기 참조 방지). 전체 과거 코퍼스의 전후 해시 감사가 아니다.'}
(HERE/'after_hashes.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({'files':len(rows),'missing_document_links':missing,'result':'PASS' if not missing else 'FAIL'},ensure_ascii=False))
if missing:raise SystemExit(1)
