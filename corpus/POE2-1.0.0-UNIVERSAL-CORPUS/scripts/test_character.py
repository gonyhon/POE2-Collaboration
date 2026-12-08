"""공통 정규화의 정상 예외/손상 거부 집중 검사."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
import normalize_character as n
from validate_character import validate

class CharacterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data,cls.source=n.read_input()
        cls.value=n.load(n.OUT/'normalized.json')

    def test_original_exceptions_pass(self):
        self.assertEqual(validate(self.value,self.data,self.source)['status'],'PASS')

    def rejected(self,mutate):
        v=copy.deepcopy(self.value);mutate(v)
        with self.assertRaises((ValueError,KeyError,IndexError,TypeError)):
            validate(v,self.data,self.source)

    def test_missing_node(self):
        self.rejected(lambda v:v['records']['nodes'].pop())

    def test_missing_edge(self):
        self.rejected(lambda v:v['records']['edges'].pop())

    def test_missing_override(self):
        self.rejected(lambda v:v['relations'].remove(next(r for r in v['relations'] if r['kind']=='override')))

    def test_wrong_owner(self):
        def mutate(v):next(r for r in v['relations'] if r['kind']=='override')['owner_pointer']='/classes/0'
        self.rejected(mutate)

    def test_wrong_target(self):
        def mutate(v):next(r for r in v['relations'] if r['kind']=='override')['replacement']['candidates'][0]['pointer']='/nodes/55194'
        self.rejected(mutate)

    def test_fabricated_exception(self):
        def mutate(v):
            r=copy.deepcopy(v['exceptions'][0]);r['pointer']='/nodes/Fabricated';v['exceptions'].append(r)
        self.rejected(mutate)

    def test_missing_exception(self):
        self.rejected(lambda v:v['exceptions'].pop())

    def test_nested_skill_and_empty_type(self):
        def mutate(v):
            next(r for r in v['records']['nodes'] if 'grantedSkill' in r['raw'])['raw']['grantedSkill']={}
        self.rejected(mutate)
        def empty(v):v['records']['classes'][2]['raw']['overridePairs']={}
        self.rejected(empty)

    def test_ambiguous_namespace_and_uninterpreted_top(self):
        d=copy.deepcopy(self.data)
        old=next(iter(d['classes'][1]['overridePairs']))
        d['skillOverrides'][old]=copy.deepcopy(d['nodes'][old])
        d['opaque_future']={'a':None,'b':[],'c':[False,1,1.0,{}]}
        v=n.normalize(d,self.source)
        r=next(r for r in v['relations'] if r['pointer']=='/classes/1/overridePairs/'+old)
        self.assertEqual(r['original']['status'],'multiple_candidates')
        self.assertEqual([c['area'] for c in r['original']['candidates']],['nodes','skillOverrides'])
        self.assertEqual(validate(v,d,self.source)['status'],'PASS')

    def test_cli_failure_exit_and_body(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=n.Path(tmp)/'damaged.json';v=copy.deepcopy(self.value);v['exceptions'].append({'kind':'unsupported_allowance'})
            n.save(path,v)
            cmd=[sys.executable,'-X','utf8','-B',str(n.ROOT/'scripts/validate_character.py'),'--input',str(path)]
            proc=subprocess.run(cmd,capture_output=True,text=True,encoding='utf-8')
            self.assertEqual(proc.returncode,1);self.assertEqual(json.loads(proc.stdout)['status'],'FAIL')
            print(json.dumps(dict(command=cmd,exit_code=proc.returncode,stdout=proc.stdout),ensure_ascii=False))

if __name__=='__main__':unittest.main(verbosity=2)
