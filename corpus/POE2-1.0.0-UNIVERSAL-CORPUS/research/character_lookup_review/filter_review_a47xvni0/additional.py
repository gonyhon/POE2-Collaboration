import sys,pathlib,json,copy,io,contextlib,runpy,subprocess
from unittest.mock import patch
R=pathlib.Path.cwd();O=pathlib.Path(__file__).parent;sys.path.insert(0,str(R/'scripts'));import character_lookup as L
s=L.Store();logs=[];r=next(x for x in s.off['records']['nodes'] if x['source_key']=='18684');old=copy.deepcopy(r['raw'])
for phase in ('normal','damaged','restored'):
 r['raw']=copy.deepcopy(old)
 if phase=='damaged':r['raw']['isKeystone']=False
 for mode,q in [('identity','/nodes/18684'),('stats',old['stats'][0]),('stats','*')]:
  for fmt in ('json','md'):
   argv=['scripts/search_corpus.py',q,'--character','--character-search',mode,'--character-scope','general','--character-flag','isKeystone','--limit','1','--character-extra-limit','0']+(['--json'] if fmt=='json' else []);stream=io.StringIO();exitcode=0
   with patch.object(L,'store',return_value=s),patch.object(sys,'argv',argv),contextlib.redirect_stdout(stream):
    try:runpy.run_path(str(R/'scripts/search_corpus.py'),run_name='__main__')
    except SystemExit as e:exitcode=e.code or 0
   assert exitcode==0;text=stream.getvalue()
   if fmt=='json':
    data=json.loads(text);assert data['status']==('linked_with_errors' if q=='*' else 'link_validation_failed') if phase=='damaged' else data['status']=='linked'
   elif phase=='damaged':assert '연결 오류' in text
   logs.append(dict(phase=phase,argv=argv,exit_code=exitcode,format=fmt,text=text))
# Normal class/asc conjunction: independent raw nested declarations.
raw=json.loads((R/'research/character_source_probe/sources/cb2bea1941d74198815c.bin').read_bytes());ci=next(i for i,c in enumerate(raw['classes']) if c['name']=='Witch');aid=raw['nodes']['23710']['ascendancyId'];assert aid in [a['id'] for a in raw['classes'][ci]['ascendancies']]
for mode,q in [('identity','/nodes/23710'),('stats','*')]:
 x=s.search(q,search_mode=mode,class_filter='Witch',asc_filter=aid,scope='ascendancy',limit=1000,extra=0);assert x['status']=='linked';assert any(y['official']['record']['pointer']=='/nodes/23710' for y in x['results']) == (mode=='identity' or bool(raw['nodes']['23710'].get('stats')))
# Synthetic explicit false input; real corpus has no false isKeystone records.
off=copy.deepcopy(s.off);pin=copy.deepcopy(raw);t=next(x for x in off['records']['nodes'] if x['source_key']=='58058');t['raw']['isKeystone']=False;pin['nodes']['58058']['isKeystone']=False;synt=L.Store(off,s.ko,pin);t['raw']['isKeystone']=True;x=synt.search('/nodes/58058',flags=['isKeystone']);assert x['status']=='filtered_out' and not x['diagnostics']
cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py','/nodes/18684','--character','--limit','0'];p=subprocess.run(cmd,capture_output=True,text=True,encoding='utf8');assert p.returncode==2
(O/'additional.json').write_text(json.dumps(dict(cli=logs,limit_cli=dict(command=cmd,exit=p.returncode,stderr=p.stderr)),ensure_ascii=False,indent=2),encoding='utf8');print('PASS normal/damage/restore CLI',len(logs),'limit 0 exit',p.returncode)
