import pathlib,json,hashlib,collections,subprocess,sys,re,html
from lxml import html as H,etree
from urllib.parse import urljoin
R=pathlib.Path.cwd();O=pathlib.Path(__file__).parent
load=lambda p:json.loads((R/p).read_text(encoding='utf-8-sig'))
d=load('derived/liquid_recipes/records.json');blob=(R/d['source']['local_path']).read_bytes();assert len(blob)==d['source']['bytes'] and hashlib.sha256(blob).hexdigest()==d['source']['sha256'];text=blob.decode('utf8');tree=H.fromstring(text);base=d['source']['url'];expected=[];counts={};roles=collections.Counter();cmds=[]
def has(n,c):return c in n.get('class','').split()
def txt(n):
 out=n.text or ''
 for c in n:
  out+=('\n' if c.tag=='br' else txt(c))+(c.tail or '')
 return out
def canon(n):return etree.tostring(n,method='c14n',with_tail=False)
def fragment(rec,dom):
 a,b=rec['location']['character_start'],rec['location']['character_end'];s=text[a:b];assert s==rec.get('html',rec.get('raw_html'));assert canon(H.fromstring(s))==canon(dom)
def link(rec,n):
 fragment(rec,n);assert rec['attributes']==dict(n.attrib);assert rec['name']==txt(n).strip();assert rec['href']==n.get('href') and rec['url']==urljoin(base,n.get('href'));assert rec['hover']==n.get('data-hover');assert rec['metadata_status']=='identifier_not_provided_not_inferred'
for cid in ('액체감정Passives','액체감정OnlyPassives'):
 section=tree.get_element_by_id(cid);grids=[n for n in section.iterdescendants() if has(n,'row-cols-1')];assert len(grids)==1;cards=list(grids[0]);counts[cid]=len(cards)
 for i,c in enumerate(cards):expected.append((cid,i,c))
assert len(expected)==len(d['records']);names=collections.Counter();urls=collections.Counter()
for r,(cid,i,card) in zip(d['records'],expected):
 assert r['source_row_id']==f"liquid:{hashlib.sha256(blob).hexdigest()[:16]}:{cid}:{i}" and r['container']==cid and r['card_index']==i;fragment(r,card)
 bodies=[n for n in card.iterdescendants() if has(n,'flex-grow-1')];assert len(bodies)==1;body=bodies[0];title=list(body)[0];results=[a for a in title.iter('a') if has(a,'PassiveSkills')];assert len(results)==len(r['result_passives'])
 for a,n in zip(r['result_passives'],results):link(a,n);names[a['name']]+=1;urls[a['url']]+=1
 mats=[a for n in body if has(n,'property') for a in n.iter('a') if has(a,'BlightCraftingItems')];assert len(mats)==len(r['materials'])
 for j,(a,n) in enumerate(zip(r['materials'],mats)):link(a,n);assert a['display_index']==j
 assert len(body)==len(r['blocks'])
 for j,(b,n) in enumerate(zip(r['blocks'],body)):
  fragment(b,n);assert b['index']==j and b['attributes']==dict(n.attrib) and b['text']==txt(n).strip()
  role='result_title' if j==0 else ('recipe' if any(has(a,'BlightCraftingItems') for a in n.iter('a')) else 'additional_property') if has(n,'property') else 'effect' if has(n,'implicitMod') else 'separator' if has(n,'separator') else 'unclassified_preserved';assert b['role']==role;roles[role]+=1
 assert r['identity_link']['status']=='page_link_only' and not any(r['identity_link'][k] for k in ('explicit_node_identifiers','korean_tree_candidates','official_candidates'));assert r['detail_status']=='not_acquired_in_this_recipe_layer' and r['status']=='source_card' and not r['issues']
assert len(set(r['source_row_id'] for r in d['records']))==len(expected)
representative=next(r for r in d['records'] if r['result_passives'][0]['name']=='원소 조종');only=next(r for r in d['records'] if r['container'].endswith('OnlyPassives'));summary=dict(containers=counts,cards=len(expected),blocks=dict(roles),duplicate_name_groups=sum(v>1 for v in names.values()),duplicate_url_groups=sum(v>1 for v in urls.values()),representative=dict(location=representative['location'],materials=[(a['name'],a['href'],a['display_index']) for a in representative['materials']]),queries={})
cases=[('name','원소 조종',1),('url',representative['result_passives'][0]['url'],1),('row',representative['source_row_id'],1),('duplicate','파편',1),('duplicate_all','파편',30),('additional','적응형 공격',1),('only',only['source_row_id'],1),('missing','liquid:not-present',1)]
for label,q,limit in cases:
 if q.startswith('liquid:'):wanted=[r for r in d['records'] if r['source_row_id']==q]
 elif q.startswith('https://'):wanted=[r for r in d['records'] if any(a['url']==q for a in r['result_passives'])]
 else:wanted=[r for r in d['records'] if any(a['name']==q for a in r['result_passives'])]
 for fmt in ('json','md'):
  cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',q,'--liquid-recipes','--limit',str(limit)]+(['--json'] if fmt=='json' else []);p=subprocess.run(cmd,capture_output=True,text=True,encoding='utf8');assert p.returncode==0,p.stderr;(O/(label+'.'+fmt)).write_text(p.stdout,encoding='utf8');cmds.append(dict(command=cmd,exit_code=p.returncode,stderr=p.stderr,output=label+'.'+fmt))
  if fmt=='json':
   x=json.loads(p.stdout);assert x['results']==wanted[:limit] and x['total']==len(wanted) and x['shown']==min(len(wanted),limit) and x['omitted']==max(0,len(wanted)-limit);assert x['source']==d['source']
  else:
   rendered=html.unescape(re.sub(r'\\([\\`*_{}\[\]()#+.!|>~-])',r'\1',p.stdout)).replace('<br>','\n');assert 'version_unconfirmed' in rendered
   for r in wanted[:limit]:
    assert r['source_row_id'] in rendered and 'page_link_only' in rendered and r['detail_status'] in rendered
    for a in r['materials']:assert a['name'] in rendered and a['url'] in rendered
    for b in r['blocks']:
     if b['role'] in ('effect','additional_property'):assert b['text'] in rendered
 summary['queries'][label]=dict(total=len(wanted),shown=min(limit,len(wanted)),ids=[r['source_row_id'] for r in wanted])
for label,q,opt in [('augment','Iron Rune','--augments'),('korean_passive','원소 조종','--korean-passives')]:
 cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',q,opt,'--json','--limit','1'];p=subprocess.run(cmd,capture_output=True,text=True,encoding='utf8');assert p.returncode==0;x=json.loads(p.stdout);assert x['results'] and x==load('docs/liquid_recipes/evidence/'+label+'.json');(O/(label+'.json')).write_text(p.stdout,encoding='utf8');cmds.append(dict(command=cmd,exit_code=p.returncode,output=label+'.json'))
protected=load('docs/liquid_recipes/preservation_before.json');assert all(hashlib.sha256((R/p).read_bytes()).hexdigest()==v for p,v in protected.items());summary['previous_protected']=len(protected)
(O/'results.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf8');(O/'commands.json').write_text(json.dumps(cmds,ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps(summary,ensure_ascii=False));print('PASS CLI',len(cmds))
