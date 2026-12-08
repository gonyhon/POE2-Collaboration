import sys,pathlib,json,copy,io,contextlib,runpy,time
R=pathlib.Path.cwd();O=pathlib.Path(r'C:\Users\gonyh\AppData\Local\Temp\store_refresh_review_zfv7rms1');sys.path.insert(0,str(R/'scripts'));import character_lookup as m
E='38389652e0982ab5:effects:24878';P='38389652e0982ab5:page';s=m.Store();same=id(s);m.store=lambda:s
base=copy.deepcopy(s.search(E,extra=0));official=base['results'][0]['official'];effects=s.ko['effects'];pages=s.ko['pages'];v=next(r for r in effects if r['record_id']==E);idx=effects.index(v);other=next(r for r in effects if r['page_id']!=P);log=[]
def verify(r,mode,limit=1):
 assert id(s)==same and r['status']=='linked_with_errors' and r['diagnostics'];assert r['shown']==limit
 if limit:
  x=r['results'][0];assert x['official']==official and x['poe2db']==[] and x['poe2db_availability']=='link_validation_failed' and x['matched_local_records']==[]
 issues=[i for d in r['diagnostics'] for i in d.get('effect_integrity',[])];kind={'delete':'missing_effect','both':'missing_effect','duplicate':'duplicate_effect','substitute':'effect_identity_or_ownership_mismatch'}[mode];assert any(i['kind']==kind for i in issues)
 if mode in ('delete','both'):
  exp=next(i['expected'] for i in issues if i['kind']=='missing_effect' and i['expected']['record_id']==E);assert exp['character_start']==24878 and exp['character_end']==24927 and exp['popup_record_id']=='38389652e0982ab5:popup:24069' and exp['kinds']==['implicitMod']
for mode in ('delete','both','duplicate','substitute'):
 assert s.search(E,extra=0)==base
 # Mutate the actual input list in place; no mutation of internal indexes.
 if mode in ('delete','both'):del effects[idx]
 elif mode=='duplicate':effects[effects.index(other)]=copy.deepcopy(v)
 else:
  x=copy.deepcopy(other);x.update(record_id=E,page_id=P);effects[idx]=x
 if mode=='both':
  page=next(p for p in pages if p['record_id']==P);refs=page['record_ids']['effects'];page['record_ids']['effects']=[]
 try:
  for q in (E,'엄청난 역량'):
   for fmt in ('json','md'):
    sys.argv=['scripts/search_corpus.py',q,'--character','--limit','1','--character-extra-limit','0']+(['--json'] if fmt=='json' else []);out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(R/'scripts/search_corpus.py'),run_name='__main__')
    body=out.getvalue();name=f'{mode}_{"id" if q==E else "name"}.{fmt}';(O/name).write_text(body,encoding='utf8')
    if fmt=='json':verify(json.loads(body),mode)
    else:assert '정상 결과와 연결 검증 실패' in body and 'link_validation_failed' in body and '### 공식 원문' in body and '### PoE2DB 한국어 상세' not in body
    log.append({'mode':mode,'query':q,'format':fmt,'argv':sys.argv[:],'exit_code':0})
  r=s.search(E,class_filter='Monk',extra=0);assert r['status']=='filtered_out' and r['diagnostics']==[]
  for limit in (0,1):verify(s.search(E,class_filter='Warrior',limit=limit,extra=0),mode,limit)
  for q in ('38389652e0982ab5:effects:24879','38389652e0982ab5:other_effect_blocks:24878'):
   r=s.search(q,extra=0);assert r['status']=='not_found' and not r['diagnostics'] and not r['results']
 finally:
  if mode in ('delete','both'):effects.insert(idx,v)
  elif mode=='duplicate':effects[next(i for i,r in enumerate(effects) if i!=idx and r['record_id']==E)]=other
  else:effects[idx]=v
  if mode=='both':page['record_ids']['effects']=refs
 assert s.search(E,extra=0)==base;print(mode,'damage/restoration PASS',flush=True)
# Popup name terms are rebuilt, including removal of old evidence.
pop=next(p for p in s.ko['popups'] if p['page_id']==P);name=pop['names'][0];old=name['text'];alias='IndependentRefreshProbe987654';name['text']=alias
r=s.search(alias,extra=0);assert r['matched_before_filters']==1 and r['results'][0]['official']==official
r=s.search(old,extra=0);assert not any(e['space']=='poe2db_popup_name' and e['value']==old.strip() for row in r['results'] for e in row['match_evidence'])
name['text']=old;assert s.search(alias)['status']=='not_found';assert s.search(E,extra=0)==base
# Fixed stored pre-change full results, six representative queries.
expected=json.loads((R/'docs/character_lookup/store_refresh/normal_before.json').read_text(encoding='utf8'))
for q,want in expected.items():assert s.search(q,extra=0)==want,q
(O/'execution.json').write_text(json.dumps({'same_store_cli':log,'normal_regression_queries':list(expected),'result':'PASS'},ensure_ascii=False,indent=2),encoding='utf8');print('popup terms, 6 full normal regression, 16 same-store CLI outputs PASS',flush=True)
