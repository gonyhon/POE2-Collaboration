import pathlib,json,hashlib,collections,re,html,subprocess,sys,datetime
from lxml import html as H,etree
from urllib.parse import urljoin
R=pathlib.Path.cwd();O=pathlib.Path(__file__).parent
load=lambda p:json.loads((R/p).read_text(encoding='utf-8-sig'))
d=load('derived/mace_bases/20260919/records.json');manifest=load('collections/poe2db_mace_bases/20260919/manifest.json')['records'];proposal=load('research/base_source_probe/candidates.json');bases=load('raw/repoe/base_items.min.json');summary={};cmds=[]
def has(n,c):return c in (n.get('class') or '').split()
def txt(n):
 out=n.text or ''
 for c in n:
  if c.tag in ('br','p','div','li','tr'):out+='\n'
  out+=txt(c)
  if c.tag in ('p','div','li','tr'):out+='\n'
  out+=c.tail or ''
 return out
def clean(n):return txt(n).strip()
def canon(n):return etree.tostring(n,method='c14n',with_tail=False)
def part(x,n,text):
 loc=x['location'];assert text[loc['character_start']:loc['character_end']]==x['raw_html'];assert canon(H.fromstring(x['raw_html']))==canon(n);assert x['attributes']==dict(n.attrib);assert re.sub(r'\s+',' ',x['text']).strip()==re.sub(r'\s+',' ',clean(n)).strip()
def fields(x,n,text):
 for group,classes in [('display_properties',['property']),('wear_requirements',['requirements']),('fixed_effects',['implicitMod','explicitMod']),('granted_skills',['grantsSkill'])]:
  expected=[y for y in n.iter() if any(has(y,c) for c in classes)];assert len(expected)==len(x[group])
  for b,y in zip(x[group],expected):part(b,y,text)
 assert x['requirements_state']==('source_present' if x['wear_requirements'] else 'not_recorded')
listing=(R/d['list_source']['local_path']).read_bytes();assert hashlib.sha256(listing).hexdigest()==d['list_source']['sha256'];lt=listing.decode('utf8');tree=H.fromstring(lt);sec=tree.get_element_by_id('한손철퇴아이템');grid=next(n for n in sec.iter() if has(n,'row-cols-1'));cards=sorted([c for p in d['pages'] for c in p['list_cards']],key=lambda c:c['ordinal']);assert len(cards)==len(grid);urls=[]
for i,(c,n) in enumerate(zip(cards,grid)):
 assert c['ordinal']==i and c['source_row_id']==proposal['cards'][i]['source_row_id'];part(c,n,lt);fields(c['fields'],n,lt);body=next(x for x in n.iter() if has(x,'flex-grow-1'));anchors=[x for x in body if x.tag=='a' and x.get('href')];assert len(anchors)==len(c['links'])
 for a,x in zip(c['links'],anchors):assert a['name']==clean(x) and a['href']==x.get('href') and a['hover']==x.get('data-hover') and a['url']==urljoin(d['list_source']['url'],x.get('href'));urls.append(a['url'])
 assert c['expression_link_status']=='unconfirmed_not_matched_by_name_order_or_values'
assert set(urls)==set(proposal['distinct_urls'])=={x['request_url'] for x in manifest}=={p['url'] for p in d['pages']};assert len(manifest)==len(set(urls))
roles=collections.Counter();types=[];tablecount=0;reqtables=[];table_issues=[]
for p in d['pages']:
 src=next(x for x in manifest if x['request_url']==p['url']);assert p['source']==src;assert src['source_row_ids']==[c['source_row_id'] for c in cards if any(a['url']==p['url'] for a in c['links'])];b=(R/src['local_path']).read_bytes();assert len(b)==src['bytes'] and hashlib.sha256(b).hexdigest()==src['sha256'];assert src['http_status']==200 and src['final_url']==src['request_url'] and src['version_status']=='version_unconfirmed';datetime.datetime.fromisoformat(src['collected_at'])
 if src['origin']=='reused':
  old=src['original_record'];assert old in load(src['original_manifest']);assert all(src[k]==old[k] for k in ('sha256','bytes','collected_at','final_url'));assert (R/src['original_manifest']).parent/old['path']==R/src['local_path']
 text=b.decode('utf8');dom=H.fromstring(text);assert dom.xpath('string(//title)');pops=[n for n in dom.iter() if has(n,'newItemPopup')];assert len(pops)==len(p['detail_expressions']);assert any(has(n,'NormalPopup') for n in pops)
 for x,n in zip(p['detail_expressions'],pops):
  part(x,n,text);fields(x['fields'],n,text);role='base_expression' if has(n,'NormalPopup') else 'related_unique' if has(n,'UniquePopup') else 'related_passive' if has(n,'notablePopup') else 'unclassified_related';assert x['role']==role;roles[role]+=1;assert x['metadata_attribution'].startswith('page_candidate_only');assert x['names']==[clean(y) for y in n.iter() if has(y,'itemName')]
 tables=dom.xpath('//table');assert len(tables)==len(p['context_tables']);mids=[]
 for ti,(n,t) in enumerate(zip(tables,p['context_tables'])):
  part(t,n,text);trs=n.xpath('.//tr');assert len(trs)==len(t['rows']);tablecount+=1
  for ri,(tr,row) in enumerate(zip(trs,t['rows'])):
   cells=[clean(c) for c in tr if c.tag in ('td','th')];
   if [re.sub(r'\s+',' ',v).strip() for v in row['cells']]!=[re.sub(r'\s+',' ',v).strip() for v in cells]:table_issues.append(dict(url=p['url'],table=t['record_id'],row=ri,expected_cells=cells,actual_cells=row['cells'],location=row['location']))
   else:part(row,tr,text)
   if len(cells)>1 and cells[0]=='Type' and cells[1].startswith('Metadata/'):mids.append((cells[1],t['record_id'],ri,row['location']))
  labels=[r['cells'][0] for r in t['rows'] if r['cells']]
  if 'Req. level' in labels:assert t['role']=='modifier_or_other_context';reqtables.append(t['record_id'])
 assert mids==[(e['metadata'],e['table_id'],e['row_index'],e['location']) for e in p['metadata_evidence']];types += [x[0] for x in mids]
 assert {x['metadata'] for x in p['repoe_candidates']}=={x[0] for x in mids};assert not p['unmatched_metadata']
 for c in p['repoe_candidates']:assert c['raw_value']==bases[c['metadata']] and c['status']=='explicit_metadata_string_match_page_level'
 for e in p['metadata_evidence']:assert e['level']=='page_candidate' and e['repoe_match']
summary.update(cards=len(cards),urls=len(set(urls)),origins=dict(collections.Counter(x['origin'] for x in manifest)),expressions=dict(roles),tables=tablecount,metadata_rows=len(types),metadata_unique=len(set(types)),mod_req_tables=len(reqtables),table_issues=table_issues)
wood=next(p for p in d['pages'] if p['url'].endswith('/Wooden_Club'));assert not wood['detail_expressions'][0]['fields']['wear_requirements'];assert wood['repoe_candidates'][0]['raw_value']['requirements']['strength']==0;assert any(r['cells']==['AttributeRequirements.strength_requirement','100'] for t in wood['context_tables'] for r in t['rows'])
multi=next(p for p in d['pages'] if p['url'].endswith('/Runemastered_Torment_Club'));second=next(p for p in d['pages'] if any(a['name']=='룬벼림 칼구르 대장망치' for c in p['list_cards'] for a in c['links']));summary['multiple']={p['url']:[len(p['list_cards']),len(p['detail_expressions']),len(p['context_tables'])] for p in (multi,second)}
cases=[('wood','목재 곤봉'),('english','Wooden Club'),('smith','대장장이 망치'),('morning','모닝스타'),('multi','룬숙련 고통 곤봉'),('multi2','룬벼림 칼구르 대장망치'),('metadata_multi',multi['metadata_evidence'][0]['metadata']),('row',multi['list_cards'][0]['source_row_id']),('missing','Metadata/NotInMaceSource')]
for label,q in cases:
 expected=[p for p in d['pages'] if (any(e['metadata']==q for e in p['metadata_evidence']) if q.startswith('Metadata/') else any(c['source_row_id']==q for c in p['list_cards']) if q.startswith('base-probe:') else any(q.casefold() in n.casefold() for n in [a['name'] for c in p['list_cards'] for a in c['links']]+[n for x in p['detail_expressions'] for n in x['names']]+[r['cells'][1] for t in p['context_tables'] for r in t['rows'] if len(r['cells'])>1 and r['cells'][0]=='BaseType']))]
 for fmt in ('json','md'):
  cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',q,'--mace-bases','--limit','1']+(['--json'] if fmt=='json' else []);run=subprocess.run(cmd,capture_output=True,text=True,encoding='utf8');assert run.returncode==0,run.stderr;(O/(label+'.'+fmt)).write_text(run.stdout,encoding='utf8');cmds.append(dict(command=cmd,exit_code=run.returncode,file=label+'.'+fmt))
  if fmt=='json':
   x=json.loads(run.stdout);assert x['total']==len(expected) and x['shown']==min(1,len(expected)) and x['omitted']==max(0,len(expected)-1);assert [{k:v for k,v in p.items() if k!='match_evidence'} for p in x['results']]==expected[:1]
   if label=='metadata_multi':assert all(e['evidence']['metadata']==q and e['kind']=='explicit_Type_Metadata_page_candidate' for e in x['results'][0]['match_evidence'])
  else:
   rendered=html.unescape(re.sub(r'\\([\\`*_{}\[\]()#+.!|>~-])',r'\1',run.stdout)).replace('<br>','\n');assert 'version_unconfirmed' in rendered
   for p in expected[:1]:
    assert p['link_limit'] in rendered
    for c in p['list_cards']:assert c['source_row_id'] in rendered and c['text'] in rendered
    for e in p['detail_expressions']:assert e['record_id'] in rendered and e['text'] in rendered and e['metadata_attribution'] in rendered
    for t in p['context_tables']:
     assert t['record_id'] in rendered
     for row in t['rows']:assert ' | '.join(row['cells']) in rendered
# Only directly affected normal CLI branches.
for label,args in [('baseline',['Wooden Club','--dataset','bases']),('modifier',['','--modifiers','--base-id',wood['metadata_evidence'][0]['metadata'],'--json']),('liquid',['원소 조종','--liquid-recipes','--json'])]:
 cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',*args,'--limit','1'];p=subprocess.run(cmd,capture_output=True,text=True,encoding='utf8');assert p.returncode==0;old=(R/'docs/mace_bases/evidence'/(label+'.txt')).read_text();assert json.loads(p.stdout)==json.loads(old) if '--json' in args else p.stdout==old;(O/(label+'.txt')).write_text(p.stdout,encoding='utf8');cmds.append(dict(command=cmd,exit_code=p.returncode,file=label+'.txt'))
protected=load('docs/mace_bases/preservation_before.json');changed=[p for p,v in protected.items() if not (R/p).is_file() or hashlib.sha256((R/p).read_bytes()).hexdigest()!=v];assert not changed;summary['protected']=dict(files=len(protected),changed=changed)
(O/'results.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf8');(O/'commands.json').write_text(json.dumps(cmds,ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps(summary,ensure_ascii=False));print('PASS CLI',len(cmds))
