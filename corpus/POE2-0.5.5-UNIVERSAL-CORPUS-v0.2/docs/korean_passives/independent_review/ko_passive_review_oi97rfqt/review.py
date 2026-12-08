import pathlib,json,hashlib,collections,html,re,subprocess,sys,datetime
from html.parser import HTMLParser
R=pathlib.Path.cwd();O=pathlib.Path(__file__).parent
load=lambda p:json.loads((R/p).read_text(encoding='utf8'))
m=load('collections/poe2db_korean_passives/20260918/manifest.json');d=load('derived/korean_passives/20260918/records.json');raw=json.loads((R/d['source']['path']).read_bytes());off=json.loads((R/d['official_source']['local_path']).read_bytes());report={};commands=[]
for x in m:
 b=(R/x['path']).read_bytes();assert len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256'];assert x['http_status']==200 and x['final_url'];assert datetime.datetime.fromisoformat(x['collected_at_utc']).tzinfo
assert d['source'] in m
class H(HTMLParser):
 def __init__(self):super().__init__();self.lang=None;self.scripts=[]
 def handle_starttag(self,t,a):
  a=dict(a)
  if t=='html':self.lang=a.get('lang')
  if t=='script' and a.get('src'):self.scripts.append(a['src'])
page=next(x for x in m if x['request_url']=='https://poe2db.tw/kr/passive-skill-tree/');h=H();h.feed((R/page['path']).read_text());js=next(x for x in m if 'javascript' in x['content_type']);assert h.lang=='kr' and js['request_url'] in h.scripts
j=(R/js['path']).read_text();pos=j.index('getUrl()');report['discovery']=dict(lang=h.lang,script=js['request_url'],getUrl=j[pos:pos+900],config=[j[max(0,z.start()-70):z.start()+100] for z in re.finditer('poe2version:',j)])
# Exact type, mapping key order, and array order, independent of normalization functions.
def eq(a,b):
 assert type(a)==type(b)
 if isinstance(a,dict):
  assert list(a)==list(b)
  for k in a:eq(a[k],b[k])
 elif isinstance(a,list):
  assert len(a)==len(b)
  for x,y in zip(a,b):eq(x,y)
 else:assert a==b
assert list(raw['nodes'])==[r['source_key'] for r in d['records']];assert len(set(r['source_row_id'] for r in d['records']))==len(raw['nodes'])
idx=collections.defaultdict(set)
for space in ('nodes','skillOverrides'):
 for key,n in off[space].items():
  for f in ('id','skill'):
   if n.get(f) is not None and n[f]!='':idx[f,str(n[f])].add((space,key))
statuses=collections.Counter();scopes=collections.Counter();stats=collections.Counter()
for r in d['records']:
 key=r['source_key'];n=raw['nodes'][key];eq(n,r['raw']);assert r['pointer']=='/nodes/'+key and r['source_row_id']=='ko-tree:20260918:'+key;assert r['name']==n.get('name')
 expected=collections.defaultdict(set)
 for f in ('id','skill'):
  if n.get(f) is not None and n[f]!='':
   for target in idx[f,str(n[f])]:expected[target].add(f)
 assert len(expected)==len(r['official_candidates'])
 for c in r['official_candidates']:
  target=(c['space'],c['pointer'].split('/')[-1]);assert set(e['source_field'] for e in c['evidence'])==expected[target];assert c['pointer']=='/'+target[0]+'/'+target[1];assert c['record_id']==d['official_source']['commit']+':'+c['pointer']
  for e in c['evidence']:assert e==dict(source_field=e['source_field'],source_value=n[e['source_field']],official_field=e['source_field'],comparison='identifier_string_match')
  assert c['effect_version_identity']=='unconfirmed' and c['in_game_validation']=='unverified'
 status='multiple_candidates' if len(expected)>1 else ('id_and_skill_match' if len(next(iter(expected.values())))==2 else next(iter(next(iter(expected.values()))))+'_only_match') if expected else 'identifier_absent' if not any(n.get(f) is not None for f in ('id','skill')) else 'no_official_match'
 assert status==r['official_match_status'];statuses[status]+=1
 scope='root' if key=='root' else 'ascendancy' if 'ascendancyName' in n else 'general';assert scope==r['source_scope'];scopes[scope]+=1
 state='absent' if 'stats' not in n else 'null' if n['stats'] is None else 'empty_array' if n['stats']==[] else 'display_strings';assert r['stats_state']==state;stats[state]+=1
 assert [e['raw'] for e in r['effects']]==n.get('stats',[])
 for i,e in enumerate(r['effects']):assert e['index']==i and e['pointer']==r['pointer']+'/stats/'+str(i)
report['counts']=dict(nodes=len(raw['nodes']),scope=dict(scopes),match=dict(statuses),stats=dict(stats),effect_strings=sum(len(n.get('stats',[])) for n in raw['nodes'].values()),same_name_attributes=sum(n.get('name')=='능력치' for n in raw['nodes'].values()),responses=len(m))
# Representative CLI expected matching set read from stored raw; independent display expansion.
def disp(t):
 out='';i=0
 while i<len(t):
  if t[i]=='[' and ']' in t[i:]:
   e=t.index(']',i);part=t[i+1:e]
   if '|' in part:out+=part.split('|',1)[1];i=e+1;continue
  out+=t[i];i+=1
 return html.unescape(out)
cases=[('effect','화염 저항 8%'),('name','화염 관통'),('attributes','능력치'),('id','47753'),('internal_id','fire48'),('source','ko-tree:20260918:47753'),('condition','ko-tree:20260918:21218'),('placeholder','ko-tree:20260918:41311'),('empty','ko-tree:20260918:42761'),('root','ko-tree:20260918:root'),('missing','존재하지않는패시브xyz')]
report['queries']={}
for label,q in cases:
 expected=[]
 for k,n in raw['nodes'].items():
  values=[k,'/nodes/'+k,'ko-tree:20260918:'+k,n.get('name'),n.get('id'),n.get('skill')]+n.get('stats',[])+[disp(t) for t in n.get('stats',[])]
  if any(v is not None and q.casefold() in str(v).casefold() for v in values):expected.append(k)
 for fmt in ('json','md'):
  cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',q,'--korean-passives','--passive-snapshot','20260918','--limit','3']+(['--json'] if fmt=='json' else []);p=subprocess.run(cmd,capture_output=True,text=True,encoding='utf8');commands.append(dict(command=cmd,exit_code=p.returncode,stderr=p.stderr,output=label+'.'+fmt));(O/(label+'.'+fmt)).write_text(p.stdout,encoding='utf8');assert p.returncode==0,p.stderr
  if fmt=='json':
   got=json.loads(p.stdout);assert got['total']==len(expected) and [r['source_key'] for r in got['results']]==expected[:3];assert got['shown']+got['omitted']==len(expected);assert got['source']==d['source'] and got['snapshot']=='20260918' and got['official_source']==d['official_source'];assert got['status']==('found' if expected else 'not_found')
   for r in got['results']:
    original=next(x for x in d['records'] if x['source_key']==r['source_key']);eq(original,{k:v for k,v in r.items() if k!='search_evidence'})
    for e in r['effects']:assert e['display']==disp(e['raw'])
  else:
   assert 'version_unconfirmed' in p.stdout and d['source']['collected_at_utc'] in p.stdout and '효과·버전 동일성 인증이 아니며' in p.stdout
   if label=='condition':assert '활 사용 시 피해 16% 증가' in p.stdout and '보이지 않는 길 필요' in p.stdout
   if label=='effect':assert '피해가 화염 저항 8% 관통' in p.stdout and 'fire48' in p.stdout and 'ignite' in p.stdout
 report['queries'][q]=dict(total=len(expected),shown=min(3,len(expected)),keys=expected)
for label,args in [('character',['/nodes/47753','--character']),('gem',['Spark','--gems']),('unique',['Brynhand','--uniques']),('modifier',['Strength1','--modifiers'])]:
 cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',*args,'--json','--limit','1'];p=subprocess.run(cmd,capture_output=True,text=True,encoding='utf8');assert p.returncode==0;got=json.loads(p.stdout);(O/(label+'.json')).write_text(p.stdout,encoding='utf8');commands.append(dict(command=cmd,exit_code=p.returncode,stderr=p.stderr));report[label]=dict(type=type(got).__name__,equal_saved=got==load('docs/korean_passives/evidence/regression_'+label+'.json'));assert report[label]['equal_saved']
protected=load('docs/korean_passives/preservation_before.json');changed=[p for p,v in protected.items() if not (R/p).is_file() or hashlib.sha256((R/p).read_bytes()).hexdigest()!=v];assert not changed;report['previous_preservation']=dict(count=len(protected),changed=changed)
(O/'results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8');(O/'commands.json').write_text(json.dumps(commands,ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps(report['counts'],ensure_ascii=False));print('PASS CLI',len(commands))
