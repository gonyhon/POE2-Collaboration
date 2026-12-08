import sys,json,pathlib,copy,runpy,contextlib,io,hashlib
from unittest.mock import patch
ROOT=pathlib.Path.cwd();OUT=pathlib.Path(__file__).parent
sys.path.insert(0,str(ROOT/'scripts'));import character_lookup as L
raw=json.loads((ROOT/'research/character_source_probe/sources/cb2bea1941d74198815c.bin').read_bytes());decl={}
for i,c in enumerate(raw['classes']):
 for j,a in enumerate(c.get('ascendancies',[])):decl.setdefault(a['id'],[]).append(f'/classes/{i}/ascendancies/{j}')
s=L.Store(); findings={};runs=[]
def save(n,x):(OUT/n).write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf8')
def check(q,**kw):return json.loads(json.dumps(s.search(q,extra=0,**kw)))
def cli(q,**kw):
 args=['scripts/search_corpus.py',q,'--character','--character-extra-limit','0','--limit','1']
 for k,v in kw.items():
  flag={'scope':'--character-scope','search_mode':'--character-search','class_filter':'--character-class','asc_filter':'--character-ascendancy'}[k];args += [flag,v]
 if kw.get('scope')=='general':args+=['--character-flag','isKeystone']
 outs=[]
 for fmt in ('json','md'):
  argv=args+(['--json'] if fmt=='json' else []);stream=io.StringIO();code=0
  with patch.object(L,'store',return_value=s),patch.object(sys,'argv',argv),contextlib.redirect_stdout(stream):
   try:runpy.run_path(str(ROOT/'scripts/search_corpus.py'),run_name='__main__')
   except SystemExit as e:code=e.code or 0
  assert code==0;r=dict(argv=argv,exit_code=code,format=fmt,text=stream.getvalue());runs.append(r);outs.append(json.loads(r['text']) if fmt=='json' else r['text'])
 return outs
und=[];checked=0
for area in ('nodes','skillOverrides'):
 for r in s.off['records'][area]:
  v=raw[area][r['source_key']]
  if 'ascendancyId' not in v:continue
  expected=decl.get(v['ascendancyId'],[]);actual=L.passive.describe(r,s.filter_reference['declared'])['ascendancy'];assert actual['declaration_pointers']==expected;assert actual['declaration']==('declared' if expected else 'undeclared');checked+=1
  if not expected:und.append((r['pointer'],v['ascendancyId']))
findings['declarations']=dict(checked=checked,declared_ids=len(decl),undeclared_records=len(und),undeclared_ids=sorted({v for _,v in und}))
for key in ('41311','23710'):
 j,m=cli('/nodes/'+key,scope='all');d=j['results'][0]['passive_classification']['ascendancy'];assert d['declaration_pointers']==decl.get(raw['nodes'][key]['ascendancyId'],[]);assert d['declaration'] in m
r=next(r for r in s.off['records']['nodes'] if r['source_key']=='18684');old=copy.deepcopy(r['raw']);q=raw['nodes']['18684']['stats'][0];normal={mode:check('/nodes/18684' if mode=='identity' else q,search_mode=mode,scope='general',flags=['isKeystone']) for mode in ('identity','stats')}
findings['mutations']=[]
for change in ({'isKeystone':False},{'ascendancyId':'Warrior1'}):
 r['raw']={**copy.deepcopy(old),**change}
 for mode in ('identity','stats'):
  query='/nodes/18684' if mode=='identity' else q
  for limit in (0,1):
   got=check(query,search_mode=mode,scope='general',flags=['isKeystone'],limit=limit);assert got['status']=='link_validation_failed' and got['diagnostics'] and not got['results'];findings['mutations'].append(dict(change=change,mode=mode,limit=limit,result=got))
  j,m=cli(query,search_mode=mode,scope='general');assert j['status']=='link_validation_failed' and r['record_id'] in m
 mixed=check('*',search_mode='stats',scope='general',flags=['isKeystone'],limit=1);assert mixed['status']=='linked_with_errors' and mixed['diagnostics'];assert all(x['record_id']!=r['record_id'] for x in mixed['results'])
 r['raw']=copy.deepcopy(old)
 for mode in normal:assert check('/nodes/18684' if mode=='identity' else q,search_mode=mode,scope='general',flags=['isKeystone'])==normal[mode]
findings['restoration']=True
r=next(r for r in s.off['records']['nodes'] if r['source_key']=='23710');old=copy.deepcopy(r['raw']);r['raw']['ascendancyId']='Warrior1'
got=check('/nodes/23710',class_filter='Witch',asc_filter='Witch3',scope='ascendancy');assert got['status']=='link_validation_failed';outside=check('/nodes/23710',class_filter='Warrior');assert outside['status']=='filtered_out' and not outside['diagnostics'];r['raw']=old
r=next(r for r in s.off['records']['nodes'] if r['source_key']=='17788');old=copy.deepcopy(r['raw']);base=check(r['pointer'],flags=['isNotable','isJewelSocket']);assert base['status']=='linked';r['raw']['isJewelSocket']=False;got=check(r['pointer'],flags=['isNotable','isJewelSocket'],limit=0);assert got['status']=='link_validation_failed';r['raw']=old;assert check(r['pointer'],flags=['isNotable','isJewelSocket'])==base
r=next(r for r in s.off['records']['nodes'] if 'isKeystone' not in r['raw']);old=copy.deepcopy(r['raw']);r['raw']['isKeystone']=True;got=check(r['pointer'],flags=['isKeystone']);assert got['status']=='filtered_out' and not got['diagnostics'];r['raw']=old
# Unknown source record: mutate real input, retain pinned original intact.
r=next(r for r in s.off['records']['nodes'] if r['source_key']=='18684');old=copy.deepcopy(r);r.update(pointer='/nodes/independent_missing',source_key='independent_missing',record_id=old['record_id'].split(':')[0]+':/nodes/independent_missing')
got=check(r['pointer'],scope='ascendancy',flags=['isNotable'],class_filter='Warrior',limit=0);assert got['status']=='link_validation_failed' and any(x.get('filter_scope')=='unconfirmed' and x.get('reason') for x in got['diagnostics']);findings['unknown']=got;r.clear();r.update(old)
# Baseline provenance and historical execution, without invoking audit writer.
p=json.loads((ROOT/'docs/character_lookup/filter_integrity/normal_baseline_provenance.json').read_text());a=pathlib.Path(p['source']).read_bytes();b=pathlib.Path(p['copy']).read_bytes();assert a==b and hashlib.sha256(a).hexdigest()==p['sha256'];findings['baseline_hash']=p['sha256']
ex=json.loads((ROOT/'docs/character_lookup/filter_integrity/execution.json').read_text());findings['historical_runs']=[dict(exit=x['exit_code'],stderr=x['stderr'][-1500:]) for x in ex]
save('independent_results.json',findings);save('independent_cli.json',runs);print('PASS',findings['declarations'], 'CLI',len(runs))
