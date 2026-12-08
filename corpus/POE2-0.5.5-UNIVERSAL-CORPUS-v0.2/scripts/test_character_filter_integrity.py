"""선언·필터 원문 근거 검증 순서의 동일 Store 재현과 집중 검사."""
import copy,contextlib,hashlib,io,json,os,runpy,subprocess,sys,unittest
from unittest.mock import patch
import character_lookup as lookup
OUT=lookup.ROOT/'docs/character_lookup/filter_integrity'
def save(n,x):
    OUT.mkdir(exist_ok=True);(OUT/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def node(s,k):return next(r for r in s.off['records']['nodes'] if r['source_key']==k)
def cli(s,q,mode='identity',filtered=True):
    results=[]
    for fmt in ('json','md'):
        argv=['scripts/search_corpus.py',q,'--character','--character-search',mode,'--character-scope','general' if filtered else 'all','--limit','1','--character-extra-limit','0']
        if filtered:argv+=['--character-flag','isKeystone']
        if fmt=='json':argv+=['--json']
        stream=io.StringIO();code=0
        with patch.object(lookup,'store',return_value=s),patch.object(sys,'argv',argv),contextlib.redirect_stdout(stream):
            try:runpy.run_path(str(lookup.ROOT/'scripts/search_corpus.py'),run_name='__main__')
            except SystemExit as e:code=e.code or 0
        assert code==0
        results.append(dict(format=fmt,argv=argv,exit_code=code,text=stream.getvalue()))
    return results
def reproduce(stage):
    s=lookup.Store();r=node(s,'18684');original=copy.deepcopy(r['raw']);output={}
    output['declaration']=cli(s,'/nodes/41311',filtered=False)
    output['declared_example']=cli(s,'/nodes/23710',filtered=False)
    for phase in ('normal','damaged','restored'):
        r['raw']=copy.deepcopy(original)
        if phase=='damaged':r['raw']['isKeystone']=False
        output[phase]={mode:cli(s,'/nodes/18684' if mode=='identity' else original['stats'][0],mode) for mode in ('identity','stats')}
    if stage=='after':
        assert json.loads(output['declaration'][0]['text'])['results'][0]['passive_classification']['ascendancy']['declaration']=='undeclared'
        assert json.loads(output['declared_example'][0]['text'])['results'][0]['passive_classification']['ascendancy']['declaration']=='declared'
        for mode,values in output['damaged'].items():
            data=json.loads(values[0]['text']);assert data['status'] in ('linked_with_errors','link_validation_failed') and data['diagnostics']
            assert all(x['record_id']!=r['record_id'] for x in data['results'])
            assert r['record_id'] in values[1]['text'] and '연결 오류' in values[1]['text']
    save(stage+'.json',output)

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.s=lookup.Store()
    def test_declarations_from_raw(self):
        s=self.s;decl={}
        for i,c in enumerate(s.pinned['classes']):
            for j,a in enumerate(c.get('ascendancies',[])):decl.setdefault(a['id'],[]).append(f'/classes/{i}/ascendancies/{j}')
        undeclared=[]
        for area in ('nodes','skillOverrides'):
            for key,r in s.pinned[area].items():
                if 'ascendancyId' not in r:continue
                record=next(x for x in s.off['records'][area] if x['source_key']==key)
                d=lookup.passive.describe(record,s.filter_reference['declared'])['ascendancy']
                self.assertEqual(d['declaration'],'declared' if decl.get(r['ascendancyId']) else 'undeclared')
                self.assertEqual(d['declaration_pointers'],decl.get(r['ascendancyId'],[]))
                if not decl.get(r['ascendancyId']):undeclared.append((record['pointer'],r['ascendancyId']))
        for key in ('41311','23710'):
            result=s.search('/nodes/'+key,scope='all',extra=0);row=result['results'][0]
            d=row['passive_classification']['ascendancy'];m=next(x for x in row['membership']['evidence'] if x['type']=='node_ascendancyId')
            self.assertEqual(d['declaration'],m['status']);self.assertIn(d['declaration'],lookup.markdown(result))
        save('declarations.json',dict(undeclared_records=len(undeclared),undeclared_ids=sorted({a for _,a in undeclared}),records=undeclared))
    def test_flag_scope_membership_mutations(self):
        s=self.s;r=node(s,'18684');old=copy.deepcopy(r['raw']);base=s.search('/nodes/18684',scope='general',flags=['isKeystone'],extra=0)
        try:
            for change in ({'isKeystone':False},{'ascendancyId':'Warrior1'}):
                r['raw']={**copy.deepcopy(old),**change}
                for mode in ('identity','stats'):
                    for limit in (0,1):
                        got=s.search('/nodes/18684' if mode=='identity' else old['stats'][0],search_mode=mode,scope='general',flags=['isKeystone'],limit=limit,extra=0)
                        self.assertTrue(got['diagnostics']);self.assertIn(got['status'],('linked_with_errors','link_validation_failed'))
                        self.assertNotIn(r['record_id'],[x['record_id'] for x in got['results']]);self.assertIn(r['record_id'],lookup.markdown(got))
                r['raw']=copy.deepcopy(old);self.assertEqual(s.search('/nodes/18684',scope='general',flags=['isKeystone'],extra=0),base)
        finally:r['raw']=old
        # 원문상 필터 밖 false/부재를 true로 바꿔도 원문 기준 제외.
        for present in (True,False):
            target=s
            if present:
                off=copy.deepcopy(s.off);pin=copy.deepcopy(s.pinned)
                r=next(x for x in off['records']['nodes'] if x['source_key']=='58058')
                r['raw']['isKeystone']=False;pin['nodes']['58058']['isKeystone']=False
                target=lookup.Store(off,s.ko,pin)
            else:r=next(x for x in s.off['records']['nodes'] if 'isKeystone' not in x['raw'])
            old=copy.deepcopy(r['raw']);r['raw']['isKeystone']=True
            try:
                got=target.search(r['pointer'],scope='all',flags=['isKeystone']);self.assertEqual(got['status'],'filtered_out');self.assertFalse(got['diagnostics'])
            finally:r['raw']=old
        r=node(s,'23710');old=copy.deepcopy(r['raw']);r['raw']['ascendancyId']='Warrior1'
        try:
            got=s.search('/nodes/23710',class_filter='Witch',asc_filter='Witch3',scope='ascendancy',extra=0)
            self.assertEqual(got['status'],'link_validation_failed');self.assertTrue(got['diagnostics'])
            self.assertEqual(s.search('/nodes/23710',class_filter='Warrior')['status'],'filtered_out')
        finally:r['raw']=old
    def test_and_unknown_reference(self):
        s=self.s;off=copy.deepcopy(s.off);pin=copy.deepcopy(s.pinned)
        r=next(x for x in off['records']['nodes'] if x['source_key']=='18684');r['raw']['isNotable']=True;pin['nodes']['18684']['isNotable']=True
        isolated=lookup.Store(off,s.ko,pin);r['raw']['isKeystone']=False
        got=isolated.search('/nodes/18684',flags=['isKeystone','isNotable'],limit=0)
        self.assertEqual(got['status'],'link_validation_failed');self.assertTrue(got['diagnostics'])
        del pin['nodes']['18684']
        got=isolated.search('/nodes/18684',scope='ascendancy',flags=['isNotable'],class_filter='Warrior')
        self.assertEqual(got['status'],'link_validation_failed');self.assertTrue(got['diagnostics'])

def main(stage):
    OUT.mkdir(exist_ok=True)
    if stage=='before':
        assert not (OUT/'before.json').exists()
        allow={'STATUS.md','scripts/character_lookup.py','scripts/character_passive_search.py','docs/character_lookup/PASSIVE_SEARCH.md','docs/character_lookup/README.md','scripts/test_character_filter_integrity.py'}
        save('preservation_before.json',{p.relative_to(lookup.ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in lookup.ROOT.rglob('*') if p.is_file() and '.git' not in p.parts and '__pycache__' not in p.parts and OUT not in p.parents and p.relative_to(lookup.ROOT).as_posix() not in allow})
        reproduce(stage)
    else:
        if stage!='resume':reproduce('after')
        runs=json.loads((OUT/'execution.json').read_text(encoding='utf-8')) if stage=='resume' else []
        env=dict(os.environ,CHARACTER_TEST_OUTPUT=str(OUT/'effect_cli'));(OUT/'effect_cli').mkdir(exist_ok=True)
        for name in ['test_character_filter_integrity','test_character_passive_search','test_character_source_evidence','test_character_origin_validation','test_character_lookup','test_character_effect_integrity','test_character_store_refresh']:
            if stage=='resume' and any(r['exit_code']==0 and ('import '+name+' as m') in r['command'][-1] for r in runs):continue
            dest=OUT/name;dest.mkdir(exist_ok=True)
            if name=='test_character_store_refresh':
                source=lookup.ROOT/'docs/character_lookup/store_refresh/normal_before.json';target=dest/'normal_before.json';body=source.read_bytes()
                if target.exists():assert target.read_bytes()==body
                else:target.write_bytes(body)
                assert target.read_bytes()==body
                save('normal_baseline_provenance.json',dict(source=str(source),copy=str(target),sha256=hashlib.sha256(body).hexdigest(),byte_equal=True))
            code=f"import sys,unittest;sys.path.insert(0,'scripts');import {name} as m;from pathlib import Path;m.OUT=Path({str(dest)!r});r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(m));sys.exit(not r.wasSuccessful())"
            cmd=[sys.executable,'-X','utf8','-B','-c',code];p=subprocess.run(cmd,cwd=lookup.ROOT,env=env,capture_output=True,text=True,encoding='utf-8');runs.append(dict(command=cmd,exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr));save('execution.json',runs)
            if p.returncode:raise SystemExit(p.returncode)
        before=json.loads((OUT/'preservation_before.json').read_text(encoding='utf-8'));changed=[n for n,h in before.items() if not (lookup.ROOT/n).exists() or hashlib.sha256((lookup.ROOT/n).read_bytes()).hexdigest()!=h]
        save('preservation.json',dict(files=len(before),changed=changed));assert not changed
        print('PASS 선언/필터 집중 회귀 및 보존')
if __name__=='__main__':
    if len(sys.argv)>1:main(sys.argv[1])
    else:unittest.main(verbosity=2)
