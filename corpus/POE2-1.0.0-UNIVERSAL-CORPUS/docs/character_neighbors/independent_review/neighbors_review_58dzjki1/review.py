import pathlib,json,hashlib,subprocess,sys,collections,html
R=pathlib.Path.cwd();O=pathlib.Path(__file__).parent
load=lambda p:json.loads((R/p).read_text(encoding='utf8'))
norm=load('derived/character_system/normalized.json');off=load(norm['source']['local_path']);ko=load('derived/korean_passives/20260918/records.json');kr=load(ko['source']['path']);cmds=[];summary={};results={}
for s,path in [(norm['source'],norm['source']['local_path']),(ko['source'],ko['source']['path'])]:assert hashlib.sha256((R/path).read_bytes()).hexdigest()==s['sha256']
def run(label,q,fmt='json',limit=30,options=None):
 cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',q]+(options if options is not None else ['--character','--character-neighbors'])+['--limit',str(limit)]+(['--json'] if fmt=='json' else [])
 p=subprocess.run(cmd,capture_output=True,text=True,encoding='utf8');assert p.returncode==0,p.stderr;f=label+'.'+fmt;(O/f).write_text(p.stdout,encoding='utf8');cmds.append(dict(command=cmd,exit_code=p.returncode,stderr=p.stderr,file=f));return json.loads(p.stdout) if fmt=='json' else p.stdout
# Independently construct relation occurrences directly from the four source arrays.
for key in ('47753','35653','root','50459'):
 n=off['nodes'][key];p='/nodes/'+key;expected=[]
 for f in ('out','in'):
  for i,v in enumerate(n.get(f,[])):expected.append((f,p+'/'+f+'/'+str(i),str(v),v,key if f=='out' else str(v),str(v) if f=='out' else key))
 for i,ix in enumerate(n.get('edges',[])):
  e=off['edges'][ix];a,b=str(e['from']),str(e['to']);assert key in (a,b);expected.append(('edges',p+'/edges/'+str(i),b if a==key else a,ix,a,b))
 x=run(key,p);md=run(key,p,'md');results[key]=x
 assert x['node']['official']['raw']==n and x['node']['official']['pointer']==p
 assert [(e['kind'],e['pointer'],e['target_key'],e['reference_value'],e['from_key'],e['to_key']) for e in x['relations']]==expected
 targets=list(dict.fromkeys(e[2] for e in expected));assert [r['target_key'] for r in x['neighbors']]==targets
 assert x['counts']==dict(total_targets=len(targets),shown_targets=len(targets),omitted_targets=0,source_reference_occurrences=len(expected))
 diag=[]
 for i,e in enumerate(x['relations']):
  assert e['occurrence_id']==i and e['self_loop']==(e['target_key']==key) and e['target_space']=='nodes' and e['status']=='resolved_reference'
  assert e['pointer'] in md
  if e['kind'] in ('out','in'):
   op='in' if e['kind']=='out' else 'out';t=e['target_key'];rec=[f'/nodes/{t}/{op}/{j}' for j,v in enumerate(off['nodes'][t].get(op,[])) if str(v)==key];assert e['reciprocal_pointers']==rec and e['reciprocity']==('present' if rec else 'absent')
   if not rec:diag.append(('asymmetric_out_in',e['pointer']))
  else:
   ix=e['reference_value'];assert e['edge_raw']==off['edges'][ix] and e['edge_pointer']=='/edges/'+str(ix)
   assert e['from_pointer']==e['edge_pointer']+'/from' and e['to_pointer']==e['edge_pointer']+'/to'
   assert e['duplicate_index_positions']==[p+'/edges/'+str(j) for j,v in enumerate(n['edges']) if v==ix]
   a,b=e['from_key'],e['to_key'];out=[f'/nodes/{a}/out/{j}' for j,v in enumerate(off['nodes'][a].get('out',[])) if str(v)==b];inn=[f'/nodes/{b}/in/{j}' for j,v in enumerate(off['nodes'][b].get('in',[])) if str(v)==a];assert e['out_pointer_observed']==out and e['in_pointer_observed']==inn
   if not out or not inn:diag.append(('edge_out_in_representation_gap',e['pointer']))
 assert [(z['kind'],z['pointer']) for z in x['diagnostics']]==diag
 assert x['status']==('found_with_observations' if diag else 'found')
 for rec in [x['node']]+[y['record'] for y in x['neighbors']]:
  target=rec['official']['source_key'];original=off['nodes'][target];assert rec['official']['raw']==original
  # Korean candidates from the actual Korean raw identifiers, not stored official_candidates.
  candidates={k:{f for f in ('id','skill') if original.get(f) not in (None,'') and v.get(f) not in (None,'') and str(original[f])==str(v[f])} for k,v in kr['nodes'].items()};candidates={k:v for k,v in candidates.items() if v}
  assert {z['source_row_id'].split(':')[-1] for z in rec['korean']['candidates']}==set(candidates)
  for c in rec['korean']['candidates']:
   k=c['source_row_id'].split(':')[-1];assert c['name']==kr['nodes'][k].get('name');assert [v['raw'] for v in c['effects']]==kr['nodes'][k].get('stats',[]);assert {v['source_field'] for v in c['matched_candidate']['evidence']}==candidates[k];assert c['matched_candidate']['pointer']=='/nodes/'+target and c['matched_candidate']['space']=='nodes';assert c['matched_candidate']['effect_version_identity']=='unconfirmed'
  for text in original.get('stats',[]):
   # Read rendered Markdown spelling without escape characters for comparison.
   assert text.replace('\\','') in html.unescape(md).replace('\\','')
 assert x['official_source']==norm['source'] and x['korean_source']==ko['source'] and x['korean_snapshot']==ko['snapshot'];assert 'version_unconfirmed' in md and 'commit_labeled_0.5.5' in md
 summary[key]=dict(targets=targets,occurrences=len(expected),self_loops=sum(e[2]==key for e in expected),diagnostics=diag)
 for y in x['neighbors']:assert y['relation_occurrences']==[i for i,e in enumerate(expected) if e[2]==y['target_key']]
# The actual root group exception is context only.
x=results['root'];assert '0' not in summary['root']['targets'];assert any(e['pointer']=='/nodes/root/group' for e in x['node']['context_exceptions']);assert x['node']['korean']['candidates']==[]
limited=run('limited','/nodes/root',limit=1);run('limited','/nodes/root','md',1);assert limited['relations']==x['relations'] and limited['diagnostics']==x['diagnostics'] and limited['node']==x['node'];assert limited['counts']['omitted_targets']==len(x['neighbors'])-1 and limited['neighbors']==x['neighbors'][:1]
rid=norm['source']['commit']+':/nodes/47753';a=run('record_id',rid);b=dict(results['47753'],query=rid);assert a==b
for label,q,status in [('name','Fire Penetration','invalid_selector'),('number','47753','invalid_selector'),('internal','fire48','invalid_selector'),('override','/skillOverrides/390','invalid_selector'),('missing','/nodes/not_in_source','not_found')]:
 x=run('selector_'+label,q);assert x['status']==status and x['node'] is None and not x['neighbors']
for label,q,args,saved in [('name','Fire Penetration',['--character'],'docs/character_neighbors/evidence/existing_name.json'),('pointer','/nodes/47753',['--character'],'docs/character_neighbors/evidence/existing_pointer.json'),('korean','화염 저항 8%',['--korean-passives'],'docs/character_neighbors/evidence/existing_korean.json')]:
 x=run('regression_'+label,q,limit=3,options=args);assert x==load(saved) and x['results']
protected=load('docs/character_neighbors/preservation_before.json');assert all(hashlib.sha256((R/p).read_bytes()).hexdigest()==v for p,v in protected.items())
(O/'results.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf8');(O/'commands.json').write_text(json.dumps(cmds,ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps(summary,ensure_ascii=False));print('PASS CLI',len(cmds),'protected',len(protected))
