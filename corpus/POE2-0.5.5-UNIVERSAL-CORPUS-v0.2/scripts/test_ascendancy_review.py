"""기존 상세 검증기의 두 누락과 다중 표현 혼합에 대한 실제 CLI 격리 검사."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
import collect_ascendancy_details as c
import verify_ascendancy_details as v

class ReviewTests(unittest.TestCase):
    def test_mutations_fail_cli(self):
        original=c.load(c.RESEARCH/'pages.json');records=[]
        def table(p):p['structure']['attribute_tables'][0]['expression_id']='Fabricated:table:0'
        def link(p):p['official_links'][0]['expression_id']='Fabricated:table:0'
        def text(p):p['structure']['effects'][0]['text']='Fabricated effect 999%'
        def html(p):p['structure']['effects'][0]['html']='<div>Fabricated</div>'
        def offset(p):p['structure']['effects'][0]['character_start']+=1
        def swap_text(p):p['structure']['effects'][0]['text']=p['structure']['effects'][1]['text']
        def swap_block(p):p['structure']['effects'][0]=copy.deepcopy(p['structure']['effects'][1])
        def swap_table(p):p['structure']['attribute_tables'][0]['expression_id']=original['pages'][0]['structure']['attribute_tables'][0]['expression_id']
        cases=[('table_expression',table,'table_expression_id_mismatch'),('link_expression',link,'link_expression_id_mismatch'),
               ('effect_text',text,'effect_text_mismatch'),('effect_html',html,'effect_html_mismatch'),('effect_offset',offset,'effect_offset_mismatch'),
               ('other_effect_text',swap_text,'effect_text_mismatch'),('other_effect_block',swap_block,'effect_offset_mismatch'),('other_page_table',swap_table,'table_expression_id_mismatch')]
        for name,change,message in cases:
            with self.subTest(name=name),tempfile.TemporaryDirectory() as tmp:
                value=copy.deepcopy(original);page=next(p for p in value['pages'] if p['source']['request_url'].endswith('/Warcallers_Bellow'))
                self.assertGreater(len(page['structure']['popups']),1);self.assertGreater(len(page['structure']['effects']),1)
                change(page);path=c.Path(tmp)/'pages.json';c.save(path,value)
                cmd=[sys.executable,'-X','utf8','-B','scripts/verify_ascendancy_details.py','--pages',str(path)]
                proc=subprocess.run(cmd,cwd=c.ROOT,capture_output=True,text=True,encoding='utf-8')
                records.append(dict(case=name,command=cmd,exit_code=proc.returncode,stdout=proc.stdout,stderr=proc.stderr))
                self.assertNotEqual(proc.returncode,0);self.assertEqual(json.loads(proc.stdout)['status'],'FAIL');self.assertIn(message,proc.stdout)
        c.save(c.ROOT/'docs/ascendancy_details/review_mutations.json',records)

    def test_normal_page(self):
        data,_=c.official.read_input();page=next(p for p in c.load(c.RESEARCH/'pages.json')['pages'] if p['source']['request_url'].endswith('/Called_Shots'))
        v.verify_page(page,data,{page['source']['request_url']:page['source']})

if __name__=='__main__':unittest.main(verbosity=2)
