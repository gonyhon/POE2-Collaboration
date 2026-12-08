"""새 정규화의 단위 혼합·손상·진단 오분류 격리 검사."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
import collect_ascendancy_details as c
import normalize_ascendancy_details as normal
import validate_ascendancy_normalized as verify
from verify_ascendancy_details import independent_links

class NormalizedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.original=c.load(normal.OUT/'normalized.json')

    def test_mutation_matrix(self):
        def kitava(n):
            a=next(r for r in n['expressions'] if r['source']['source_url'].endswith('/Kitavan_Imprint'))
            b=next(r for r in n['expressions'] if r['source']['source_url'].endswith('/Kitavan_Engraving'))
            a['main_popup_ids']=b['main_popup_ids']
        def extra(n):next(r for r in n['popups'] if r['role']=='embedded_additional_popup')['expression_ids']=[n['expressions'][0]['expression_id']]
        def mixed(n):n['popups'][0]['role']='embedded_additional_popup'
        def expression(n):n['expressions'][0]['expression_id']='Fabricated:table:0'
        def effect(n):n['effects'][0]['raw']['text']='Fabricated effect 999%'
        def promoted(n):next(l for l in n['official_links'] if l['status']=='hash_only_match')['status']='id_hash_match'
        def page(n):n['pages'][0]['source']['source_row_ids']=['wrong:row:0']
        def row(n):n['source_rows'][0]['detail_url']=n['source_rows'][1]['detail_url']
        def offset(n):n['effects'][0]['raw']['character_end']-=1
        def failed_representative(n):next(f for f in n['followups'] if f['kind']=='representative_scope')['kind']='link_unconfirmed'
        def diagnostic(n):n['followups'].append(dict(kind='Fabricated'))
        def link(n):n['official_links'].append(copy.deepcopy(n['official_links'][0]))
        def absent_expression(n):n['expressions'].pop(0)
        def absent_popup(n):n['popups'].pop(0)
        def absent_effect(n):n['effects'].pop(0)
        cases=[('동명 오결합',kitava),('추가 팝업의 본 표현 연결',extra),('본/추가 혼합',mixed),('expression_id',expression),('효과 text',effect),
               ('hash-only 승격',promoted),('source page',page),('source row',row),('effect offset',offset),('정상 대표 실패 오분류',failed_representative),
               ('근거 없는 진단',diagnostic),('근거 없는 공식 연결',link),('expression 누락',absent_expression),('popup 누락',absent_popup),('효과 누락',absent_effect)]
        results=[]
        for name,mutate in cases:
            with self.subTest(name=name):
                n=copy.deepcopy(self.original);mutate(n)
                try:verify.validate(n)
                except ValueError as e:results.append(dict(case=name,status='FAIL_rejected',diagnostic=str(e)))
                else:self.fail('손상 입력이 통과함: '+name)
        c.save(c.ROOT/'docs/ascendancy_details/normalization_mutations.json',results)

    def test_source_html_hash_damage(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=c.Path(tmp);manifest=c.load(c.OUT/'manifest.json');c.save(root/'manifest.json',manifest);c.save(root/'candidates.json',c.load(c.OUT/'candidates.json'))
            path=root/manifest[0]['path'];path.parent.mkdir(parents=True);path.write_bytes((c.OUT/manifest[0]['path']).read_bytes()+b'altered')
            with self.assertRaisesRegex(ValueError,'html_hash_mismatch'):verify.validate(self.original,collection=root)

    def test_conflict_and_namespaces(self):
        from test_ascendancy_details import DetailsTests
        for duplicate,skill,want in [(False,'2','conflicting_identifiers'),(True,'1','multiple_candidates')]:
            data,html,structure,link=DetailsTests().fixture(skill=skill,duplicate=duplicate)
            rawrows=[(r['label'],r['value']) for r in structure['attribute_tables'][0]['rows']]
            independent=independent_links(rawrows,data)
            self.assertEqual(normal.STATUS.get(link['status'],link['status']),want)
            self.assertEqual(normal.STATUS.get(independent[2],independent[2]),want)

    def test_real_cli_nonzero(self):
        # 작은 source row 변조도 전체 진단 경로에서 FAIL/1을 반환해야 한다.
        n=copy.deepcopy(self.original);n['source_rows'][0]['source_row_id']='Fabricated'
        with tempfile.TemporaryDirectory() as tmp:
            path=c.Path(tmp)/'damaged.json';c.save(path,n)
            cmd=[sys.executable,'-X','utf8','-B','scripts/validate_ascendancy_normalized.py','--input',str(path)]
            p=subprocess.run(cmd,cwd=c.ROOT,capture_output=True,text=True,encoding='utf-8')
            self.assertEqual(p.returncode,1);self.assertEqual(json.loads(p.stdout)['status'],'FAIL')
            c.save(c.ROOT/'docs/ascendancy_details/normalization_failure_cli.json',dict(command=cmd,exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr))

if __name__=='__main__':unittest.main(verbosity=2)
