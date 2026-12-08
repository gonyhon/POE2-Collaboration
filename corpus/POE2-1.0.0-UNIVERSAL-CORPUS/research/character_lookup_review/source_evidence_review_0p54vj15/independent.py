import pathlib,sys,json,copy,hashlib,io,runpy,contextlib
from lxml import html as LH
R=pathlib.Path.cwd();O=pathlib.Path(r'C:\Users\gonyh\AppData\Local\Temp\source_evidence_review_0p54vj15');sys.path.insert(0,str(R/'scripts'));import character_lookup as m
E='1d53c9402972e0b5:table:25291';PID='1d53c9402972e0b5:page';s=m.Store();m.store=lambda:s;p=next(p for p in s.ko['pages'] if p['record_id']==PID);original=copy.deepcopy(p);h=(R/p['provenance']['local_path']).read_bytes().decode('utf8');start=25291;end=h.index('</table>',start)+8
root=LH.fromstring(h[start:end]);rows={cells[0].text_content():cells[1].text_content() for tr in root.xpath('.//tr') if len(cells:=tr.xpath('./td|./th'))>=2};ids=[rows['ID'],rows['PassiveSkillsHash']];raw=json.loads((R/'research/character_source_probe/sources/cb2bea1941d74198815c.bin').read_text(encoding='utf8'));assert raw['nodes']['23710']['id']==ids[0] and str(raw['nodes']['23710']['skill'])==ids[1]
logs=[]
def snapshot(r):return json.loads(json.dumps(r,ensure_ascii=False))
def digest():return hashlib.sha256(json.dumps(s.ko,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
def cli(phase,mode):
 objects=[]
 for fmt in ('json','md'):
  sys.argv=['scripts/search_corpus.py',E,'--character','--limit','1','--character-extra-limit','0']+(['--json'] if fmt=='json' else []);buf=io.StringIO();code=0
  with contextlib.redirect_stdout(buf):
   try:runpy.run_path(str(R/'scripts/search_corpus.py'),run_name='__main__')
   except SystemExit as ex:code=ex.code or 0
  assert code==0;body=buf.getvalue();filename=f'{mode}_{phase}.{fmt}';(O/filename).write_text(body,encoding='utf8');logs.append({'phase':phase,'mode':mode,'format':fmt,'exit_code':code,'file':filename})
  if fmt=='json':obj=json.loads(body);objects.append(obj)
  if phase=='damaged':
   if fmt=='json':assert obj['status']=='link_validation_failed' and obj['results']==[] and any(d['record_id']==PID and E in d['search_expression_ids'] and d['filter_scope']=='unconfirmed' for d in obj['diagnostics'])
   else:assert '저장 자료는 발견했지만 연결 검증 실패' in body and PID in body and E in body and '### 공식 원문' not in body and '### PoE2DB 한국어 상세' not in body
 return objects[0]
for mode in ('labels','table'):
 normal=cli('normal',mode);table=h[start:end]
 if mode=='labels':table=table.replace('>ID<','>XX<').replace('>PassiveSkillsHash<','>XXXXXXXXXXXXXXXXX<');assert not any(x.text_content() in ('ID','PassiveSkillsHash') for x in LH.fromstring(table).xpath('.//tr/td[1]'))
 else:table=table.replace('<table','<xxxxx',1).replace('</table>','</xxxxx>')
 body=(h[:start]+table+h[end:]).encode();f=O/(mode+'.html');f.write_bytes(body);p['provenance']['local_path']=str(f);p['source']['sha256']=hashlib.sha256(body).hexdigest();p['source']['bytes']=len(body);before=digest();bad=cli('damaged',mode)
 assert any(('라벨 부재' if mode=='labels' else '위치 확인 불가') in d['reason'] for d in bad['diagnostics'])
 for cf in (None,'Witch','Warrior'):
  for limit in (0,1):
   r=snapshot(s.search(E,class_filter=cf,limit=limit,extra=0));assert r['status']=='link_validation_failed' and not r['results'];assert all(d['filter_scope']=='unconfirmed' and d['filter_reason'] for d in r['diagnostics'])
 for q in ids:
  r=snapshot(s.search(q,extra=0));assert r['status']=='linked_with_errors' and r['diagnostics']
  for x in r['results']:
   assert x['official']['record']['pointer']=='/nodes/23710' and x['official']['record']['raw']==raw['nodes']['23710'] and x['matched_local_records']==[] and not x['poe2db'];assert any(e['matched_owner']==x['record_id'] and e['match']=='exact' for e in x['match_evidence']);assert not any(e['matched_owner']==PID for e in x['match_evidence'])
  (O/(mode+'_official_'+q+'.json')).write_text(json.dumps(r,ensure_ascii=False,indent=2),encoding='utf8')
 r=snapshot(s.search('/nodes/23710',extra=0));assert r['results'][0]['official']['record']['raw']==raw['nodes']['23710'];assert any(e['field']=='pointer' and e['match']=='exact' for e in r['results'][0]['match_evidence'])
 assert digest()==before,'query changed ko';p.clear();p.update(copy.deepcopy(original));restored=cli('restored',mode);assert restored==normal
 print(mode,'same Store CLI/filter/independent official matches/input preservation/restoration PASS',flush=True)
# Established outside-filter policy when source membership IS known.
l=next(l for l in s.ko['official_links'] if l['expression_id']==E);old=copy.deepcopy(l);l['candidates'][0]['record_id']=s.pointer['/nodes/60634'];r=s.search(E,class_filter='Warrior',extra=0);assert r['status']=='filtered_out' and not r['diagnostics'];l.clear();l.update(old)
r=s.search('38813',extra=0);assert r['status']=='linked' and not r['diagnostics'] and any(l['status']=='hash_only_match' for x in r['results'] for p in x['poe2db'] for l in p['official_links'])
u=next(l for l in s.ko['official_links'] if l['status']=='official_target_not_found');r=s.search(u['expression_id'],extra=0);assert r['status']=='linked' and not r['diagnostics'] and all(x['official'] is None for x in r['results'])
# Use immediate serialized pre-change CLI evidence, not aliased before.json objects.
old=json.loads((R/'docs/abyssal_supplement/source_evidence/before_normal.json').read_text(encoding='utf8'));assert s.search(E,limit=1,extra=0)==old
baseline=json.loads((R/'docs/character_lookup/store_refresh/normal_before.json').read_text(encoding='utf8'))
for q,want in baseline.items():assert s.search(q,extra=0)==want
(O/'execution.json').write_text(json.dumps({'same_store_cli':logs,'normal_regression':list(baseline),'result':'PASS'},ensure_ascii=False,indent=2),encoding='utf8');print('hash-only/unmatched/known filters/6 normal regression/serialized baseline PASS',flush=True)
