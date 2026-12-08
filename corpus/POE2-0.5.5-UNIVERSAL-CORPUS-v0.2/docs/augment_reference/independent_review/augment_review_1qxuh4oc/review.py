import pathlib,json,hashlib,collections,re,html,subprocess,sys
from urllib.parse import urljoin
from lxml import html as H
R=pathlib.Path.cwd();O=pathlib.Path(__file__).parent
load=lambda p:json.loads((R/p).read_text(encoding='utf-8-sig'))
d=load('derived/augment_reference/reference.json');raw=load('research/modifier_source_probe/sources/a17f3a4f283e71aa.bin');base=load('raw/repoe/base_items.min.json');pilot=load('research/modifier_normalization_pilot/pilot.json');pages=load('derived/modifier_pages/normalized.json');report={};commands=[]
def eq(a,b):
 assert type(a)==type(b),(type(a),type(b))
 if isinstance(a,dict):
  assert list(a)==list(b)
  for k in a:eq(a[k],b[k])
 elif isinstance(a,list):
  assert len(a)==len(b)
  for x,y in zip(a,b):eq(x,y)
 else:assert a==b

def state(d,k):
 if k not in d:return 'field_absent'
 v=d[k]
 if v is None:return 'null'
 if v==[]:return 'empty_array'
 if v=={}:return 'empty_object'
 if v=='':return 'empty_string'
 return 'source_present'
def ptr(*p):return '/'+ '/'.join(str(k).replace('~','~0').replace('/','~1') for k in p)
assert list(raw)==[r['metadata'] for r in d['records']]
counts=collections.Counter();target_types=collections.Counter();only=[];fieldstates=collections.Counter()
for r in d['records']:
 mid=r['metadata'];v=raw[mid];eq(v,r['raw_value']);assert r['source']['json_pointer']==ptr(mid);assert r['record_id']==d['sources']['augment']['sha256'][:16]+':'+ptr(mid)
 assert [c['category'] for c in r['categories']]==list(v['categories'])
 en=[n for n in r['names'] if n['language']=='en'];assert len(en)==1 and en[0]['value']==base[mid]['name'] and en[0]['pointer']==ptr(mid,'name') and en[0]['evidence']==dict(augment_metadata=mid,base_metadata=mid)
 for f in ('required_level','limit'):assert r[f+'_state']==state(v,f);fieldstates[f+':'+state(v,f)]+=1
 for c in r['categories']:
  cat=c['category'];cv=v['categories'][cat];eq(cv,c['raw_value']);eq(cv.get('target'),c['target']);assert c['target_state']==state(cv,'target');target_types[type(cv.get('target')).__name__]+=1
  assert [z['channel'] for z in c['channels']]==['ordinary','bonded']
  for z,pre in zip(c['channels'],('','bonded_')):
   for f in ('stats','stat_text'):
    eq(cv.get(pre+f),z[f]);assert z[f+'_state']==state(cv,pre+f) and z[f+'_pointer']==ptr(mid,'categories',cat,pre+f);fieldstates[f+':'+state(cv,pre+f)]+=1
   if any(pre+f in cv for f in ('stats','stat_text')):counts['present_channels']+=1
   if cv.get(pre+'stats') and not cv.get(pre+'stat_text'):only.append((mid,cat,z['channel']));assert z['interpretation']=='internal_stat_only'
  counts['categories']+=1
 counts['records']+=1
# Independent Type extraction from full saved HTML, no production metadata extraction.
bridges=collections.defaultdict(set);type_sources=[]
for page in pilot['item_pages']:
 if '/kr/' not in page['url']:continue
 source=d['sources']['pilot:'+page['source']['source_id']];text=(R/source['local_path']).read_text(encoding='utf8');doc=H.fromstring(text)
 for tr in doc.xpath('//tr'):
  cells=tr.xpath('./td|./th');values=[''.join(c.itertext()).strip() for c in cells]
  if len(values)>=2 and values[0]=='Type' and values[1] in raw:bridges[page['url']].add(values[1]);type_sources.append(source['local_path'])
# Scan only socketable/bonded links of stored class objects; do not audit other categories.
expected=collections.defaultdict(dict);decoder=json.JSONDecoder();views_count=0
for page in pages['pages']:
 source=next(s for s in pages['sources'] if s['source_id']==page['source_id']);text=(R/source['local_path']).read_text(encoding='utf8');matches=list(re.finditer(r'new\s+ModsView\s*\(\s*(?=\{)',text))
 for vi,match in enumerate(matches):
  obj,end=decoder.raw_decode(text,match.end());views_count+=1
  for cat in ('socketable','bonded'):
   for i,row in enumerate(obj.get(cat,[])):
    name=row.get('Name');anchors=H.fragment_fromstring(name,create_parent=True).xpath('.//a[@href]') if isinstance(name,str) else []
    urls=[urljoin(page['url'],a.get('href')) for a in anchors]
    for mid in {mid for url in urls for mid in bridges.get(url,set())}:
     sid=page['source_id']+f':view:{vi}:/'+cat+'/'+str(i);expected[mid][sid]=dict(raw=row,cat=cat,context={k:v for k,v in obj.items() if not isinstance(v,list)},url=page['url'],source_path=source['local_path'],names=[(''.join(a.itertext()).strip(),urljoin(page['url'],a.get('href'))) for a in anchors if mid in bridges.get(urljoin(page['url'],a.get('href')),set())])
for r in d['records']:
 mid=r['metadata'];want=expected[mid];assert len(r['korean']['rows'])==len(want) and {x['source_row_id'] for x in r['korean']['rows']}==set(want)
 for row in r['korean']['rows']:
  e=want[row['source_row_id']];eq(e['raw'],row['raw_value']);assert row['page_url']==e['url'] and row['source']['local_path']==e['source_path'];assert row['category']==e['cat'];assert row['effect_channel']==('ordinary' if e['cat']=='socketable' else 'bonded');eq(e['context'],row['page_context']);assert row['sentence_stat_mapping']==row['effect_version_equivalence']=='unconfirmed'
  for proof in row['metadata_evidence']:assert mid in bridges[proof['url']]
 for n in [x for x in r['names'] if x['language']=='ko']:assert (n['value'],n['anchor']['url']) in want[n['source_row_id']]['names']
used={'augment','base'}|{x['source']['source_id'] for r in d['records'] for x in r['korean']['rows']}|{p['source_id'] for r in d['records'] for x in r['korean']['rows'] for p in x['metadata_evidence']}
for sid in used:
 s=d['sources'][sid];b=(R/s['local_path']).read_bytes();assert hashlib.sha256(b).hexdigest()==s['sha256'];assert s['version_status']=='version_unconfirmed'
 if s['bytes'] is not None:assert len(b)==s['bytes']
report.update(counts=dict(counts),target_types=dict(target_types),field_states=dict(fieldstates),stats_only=only,korean={m:len(rows) for m,rows in expected.items() if rows},english_names=len(raw),duplicate_english={k:v for k,v in collections.Counter(base[m]['name'] for m in raw).items() if v>1},scanned_class_views=views_count)
# Actual representative CLI; validate JSON whole item and Markdown fields, not just exit code.
cases=[('metadata','Metadata/Items/SoulCores/RuneEnhance'),('english','Iron Rune'),('korean','철 룬'),('multi','Metadata/Items/SoulCores/SoulCoreSpecial5'),('unlinked',"Amanamu's Gaze"),('stats_only',only[0][0]),('bonded_stats_only',only[1][0]),('limited','Rune'),('missing','Metadata/Items/NotInStoredAugments')]
for label,q in cases:
 if q.startswith('Metadata/'):want=[r for r in d['records'] if r['metadata']==q]
 else:
  want=[r for r in d['records'] if any(n['value'].casefold()==q.casefold() for n in r['names'])]
  if not want:want=[r for r in d['records'] if any(q.casefold() in n['value'].casefold() for n in r['names'])]
 for fmt in ('json','md'):
  cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',q,'--augments','--limit','1']+(['--json'] if fmt=='json' else []);p=subprocess.run(cmd,capture_output=True,text=True,encoding='utf8');assert p.returncode==0,p.stderr;(O/(label+'.'+fmt)).write_text(p.stdout,encoding='utf8');commands.append(dict(command=cmd,exit_code=p.returncode,stderr=p.stderr,output=label+'.'+fmt))
  if fmt=='json':
   result=json.loads(p.stdout);assert result['results']==want[:1];assert result['total']==len(want) and result['shown']==min(1,len(want)) and result['omitted']==max(0,len(want)-1)
   for s in result['sources'].values():assert s['version_status']=='version_unconfirmed'
  else:
   text=html.unescape(p.stdout).replace('\\','').replace('<br>','\n');assert 'version_unconfirmed' in text and ('found' if want else 'not_found') in text
   for r in want[:1]:
    assert r['metadata'] in text
    for cat in r['categories']:
     assert cat['category'] in text
     for ch in cat['channels']:
      assert ch['stats_state'] in text and ch['stat_text_state'] in text
      for t in ch['stat_text'] or []:assert t.replace('\\','') in text
    for row in r['korean']['rows']:assert row['source_row_id'] in text and row['effect_channel'] in text and row['effect_text'].replace('\\','') in text
# Direct CLI regression only; no DB audit.
for label,args,file in [('baseline',['Iron Rune','--dataset','runes'],'baseline.md'),('korean_modifiers',['철 룬','--modifiers','--korean-pages','--json'],'korean_modifiers.json')]:
 cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',*args,'--limit','1'];p=subprocess.run(cmd,capture_output=True,text=True,encoding='utf8');assert p.returncode==0;(O/file).write_text(p.stdout,encoding='utf8');commands.append(dict(command=cmd,exit_code=p.returncode,output=file));old=(R/'docs/augment_reference/evidence'/file).read_text(encoding='utf8');assert json.loads(p.stdout)==json.loads(old) if file.endswith('.json') else p.stdout==old
protected=load('docs/augment_reference/preservation_before.json');persistent={p:h for p,h in protected.items() if not p.endswith(('.sqlite-shm','.sqlite-wal'))};assert all((R/p).is_file() and hashlib.sha256((R/p).read_bytes()).hexdigest()==h for p,h in persistent.items());report['persistent_protected']=len(persistent);report['prior_sidecars']={p:dict(prior_hash=h,current_exists=(R/p).exists()) for p,h in protected.items() if p not in persistent}
(O/'results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8');(O/'commands.json').write_text(json.dumps(commands,ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps(report,ensure_ascii=False));print('PASS CLI',len(commands))
