"""고정 JSON 직접 기대값과 공식 표시 문구 검색/분류의 집중 비교."""
import copy,contextlib,hashlib,io,json,os,runpy,subprocess,sys,unittest
from pathlib import Path
from unittest.mock import patch
import character_lookup as lookup
OUT=lookup.ROOT/'docs/character_lookup/passive_search'
RAW=lookup.ROOT/'research/character_source_probe/sources/cb2bea1941d74198815c.bin'
def save(n,x):(OUT/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def expected(data,q,scope=None,flags=(),aid=None):
    result={}
    for area in ('nodes','skillOverrides'):
        for key,r in data[area].items():
            category='override' if area=='skillOverrides' else 'root' if key=='root' else 'ascendancy' if 'ascendancyId' in r else 'general'
            if scope and scope!='all' and category!=scope:continue
            if any(r.get(f) is not True for f in flags):continue
            if aid and r.get('ascendancyId')!=aid:continue
            texts=r.get('stats',[])
            if type(texts) is not list or any(type(v) is not str for v in texts):continue
            hits=[(i,t) for i,t in enumerate(texts) if q=='*' or q.strip().casefold() in t.casefold()]
            if hits:result[f'/{area}/{key}']=hits
    return result

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.s=lookup.Store();cls.raw=json.loads(RAW.read_bytes())
    def test_independent_sets_and_filters(self):
        cases=[('bow damage',None,()),('Grants 1 Passive Skill Point',None,()),('Damage','override',()),('*','general',('isKeystone',)),('*','general',('isJewelSocket',)),('nothing_987_없는문구',None,())]
        rows=[]
        for q,scope,flags in cases:
            want=expected(self.raw,q,scope,flags);got=self.s.search(q,search_mode='stats',scope=scope,flags=flags,limit=10000,extra=0)
            actual={r['official']['record']['pointer']:[(e['array_index'],e['value']) for e in r['match_evidence']] for r in got['results']}
            self.assertEqual(actual,want);self.assertFalse(got['diagnostics']);self.assertEqual(got['total'],len(want))
            rows.append(dict(query=q,scope=scope,flags=flags,expected_records=len(want),match=True))
        want=expected(self.raw,'*','ascendancy',(), 'Warrior3')
        got=self.s.search('*',search_mode='stats',scope='ascendancy',class_filter='Warrior',asc_filter='Warrior3',limit=10000,extra=0)
        self.assertEqual({r['official']['record']['pointer'] for r in got['results']},set(want))
        rows.append(dict(query='*',scope='ascendancy',class_filter='Warrior',ascendancy='Warrior3',expected_records=len(want),match=True))
        save('independent_comparison.json',rows)
    def test_evidence_scopes_flags_and_limits(self):
        s=self.s;r=s.search('Damage',search_mode='stats',scope='override',limit=1000,extra=0)
        self.assertTrue(any(len(x['match_evidence'])>1 for x in r['results']))
        names=[x['official']['record']['raw'].get('name') for x in r['results']];self.assertLess(len(set(names)),len(names))
        for x in r['results']:
            self.assertEqual(x['kind'],'skillOverrides');self.assertEqual(x['passive_classification']['scope'],'override')
            self.assertTrue(all(e['space']=='skillOverrides' and e['pointer'].endswith('/'+str(e['array_index'])) for e in x['match_evidence']))
        limited=s.search('DAMAGE',search_mode='stats',scope='override',limit=1,extra=0)
        self.assertEqual(limited['total'],r['total']);self.assertEqual(limited['omitted'],r['total']-1);self.assertIn('array_index',lookup.markdown(limited))
        for scope,pointer in [('root','/nodes/root'),('general','/nodes/58058'),('ascendancy','/nodes/23710'),('override','/skillOverrides/390')]:
            x=s.search(pointer,scope=scope,extra=0)['results'][0];self.assertEqual(x['passive_classification']['scope'],scope)
        self.assertEqual(s.search('x',scope='bad')['status'],'invalid_filter');self.assertEqual(s.search('x',flags=['bad'])['status'],'invalid_filter')
        self.assertEqual(s.search('*',search_mode='stats',kind='classes')['status'],'filtered_out')
    def test_current_stats_and_unsupported_states(self):
        s=self.s;r=next(x for x in s.off['records']['nodes'] if x['raw'].get('stats') and 'ascendancyId' not in x['raw']);original=copy.deepcopy(r['raw']);q=original['stats'][0]
        baseline=copy.deepcopy(s.search(q,search_mode='stats',limit=10000,extra=0))
        try:
            for mode in ('change','delete','bad'):
                r['raw']=copy.deepcopy(original)
                if mode=='delete':r['raw'].pop('stats')
                else:r['raw']['stats']=['fabricated_987'] if mode=='change' else {'bad':'fabricated_987'}
                for limit in (0,1):
                    got=s.search(q,search_mode='stats',limit=limit,extra=0)
                    self.assertTrue(any(d['record_id']==r['record_id'] for d in got['diagnostics']))
                    self.assertNotIn(r['record_id'],[x['record_id'] for x in got['results']]);self.assertIn(r['record_id'],lookup.markdown(got))
                self.assertFalse(s.search(q,search_mode='stats',scope='override',extra=0)['diagnostics'])
                r['raw']=copy.deepcopy(original);self.assertEqual(s.search(q,search_mode='stats',limit=10000,extra=0),baseline)
        finally:r['raw']=original
        # 구조별 상태·중첩 플래그는 격리된 공식 입력에도 소실되지 않는다.
        for value,state in [(None,'null'),([],'empty_array'),({},'unsupported_structure')]:
            row=copy.deepcopy(r);row['raw']['stats']=value;row['raw']['isNotable']=True;row['raw']['isKeystone']=True
            desc=lookup.passive.describe(row,{})
            self.assertEqual(desc['stats']['state'],state);self.assertTrue(desc['flags']['isNotable']['value'] and desc['flags']['isKeystone']['value'])
        self.assertEqual(lookup.passive.describe(next(x for x in s.off['records']['nodes'] if x['source_key']=='root'),{})['stats']['state'],'absent')
    def test_actual_cli_and_legacy(self):
        commands=[]
        for fmt in ('json','md'):
            cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py','Damage','--character','--character-search','stats','--character-scope','override','--limit','2','--character-extra-limit','0']
            if fmt=='json':cmd+=['--json']
            p=subprocess.run(cmd,cwd=lookup.ROOT,capture_output=True,text=True,encoding='utf-8');self.assertEqual(p.returncode,0)
            (OUT/('example.'+fmt)).write_text(p.stdout,encoding='utf-8');self.assertIn('array_index',p.stdout);self.assertIn('commit_labeled_0.5.5',p.stdout)
            if fmt=='json':self.assertEqual(json.loads(p.stdout)['status'],'linked')
            commands.append(dict(command=cmd,exit_code=p.returncode,output='example.'+fmt))
        for q in ('/nodes/58058','oracle_bow_mastery1','Bow Mastery'):
            r=self.s.search(q,extra=0);self.assertTrue(any(x['official']['record']['pointer']=='/nodes/58058' for x in r['results']));self.assertNotIn('passive_options',r)
        save('cli_execution.json',commands)

    def test_isolated_overlapping_flags_and_stats_shapes(self):
        off=copy.deepcopy(self.s.off);pin=copy.deepcopy(self.raw)
        r=next(x for x in off['records']['nodes'] if x['source_key']=='58058');p=r['pointer']
        r['raw'].update(isNotable=True,isKeystone=True,isJewelSocket=False)
        pin['nodes']['58058']=copy.deepcopy(r['raw']);s=lookup.Store(off,self.s.ko,pin)
        got=s.search(p,flags=['isNotable','isKeystone'],extra=0)
        self.assertEqual(got['status'],'linked');d=got['results'][0]['passive_classification']
        self.assertTrue(d['flags']['isNotable']['value']);self.assertTrue(d['flags']['isKeystone']['value'])
        self.assertEqual(s.search(p,flags=['isJewelSocket'])['status'],'filtered_out')
        for value,state in [(None,'null'),([],'empty_array'),({},'unsupported_structure')]:
            r['raw']['stats']=value;pin['nodes']['58058']['stats']=copy.deepcopy(value)
            got=s.search(p,scope='general',extra=0)
            self.assertEqual(got['results'][0]['passive_classification']['stats']['state'],state)
            if state=='unsupported_structure':
                bad=s.search('not_matching_987',search_mode='stats',limit=0)
                self.assertEqual(bad['status'],'link_validation_failed');self.assertIn('미지원',bad['diagnostics'][0]['reason'])
        del r['raw']['isJewelSocket'];del pin['nodes']['58058']['isJewelSocket']
        self.assertEqual(s.search(p,scope='general')['results'][0]['passive_classification']['flags']['isJewelSocket']['state'],'absent')

def audit():
    env=dict(os.environ,CHARACTER_TEST_OUTPUT=str(OUT/'effect_cli'));(OUT/'effect_cli').mkdir(exist_ok=True);runs=[]
    for name in ['test_character_passive_search','test_character_source_evidence','test_character_origin_validation','test_character_lookup','test_character_effect_integrity','test_character_store_refresh']:
        cmd=[sys.executable,'-X','utf8','-B','scripts/'+name+'.py'];p=subprocess.run(cmd,cwd=lookup.ROOT,env=env,capture_output=True,text=True,encoding='utf-8')
        runs.append(dict(command=cmd,exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr));save('execution.json',runs)
        if p.returncode:raise SystemExit(p.returncode)
    b=json.loads((OUT/'preservation_before.json').read_text(encoding='utf-8'));changed=[n for n,h in b.items() if not (lookup.ROOT/n).exists() or hashlib.sha256((lookup.ROOT/n).read_bytes()).hexdigest()!=h]
    save('preservation.json',dict(files=len(b),changed=changed));assert not changed
    print('PASS: 공식 패시브 집중 검증·보존')
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='audit':audit()
    else:unittest.main(verbosity=2)
