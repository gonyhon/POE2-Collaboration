"""출력 팝업 전체 검색 및 연결 오류 보존 회귀/CLI 검증."""
import json,sys,unittest,subprocess
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch
import unique_reference as u
import unique_details_lookup as d
OUT=u.ROOT/'docs/unique_reference/details_search_fix'
IDS=['dd49a4ec0f787cb2:popup:0','59e103422ed3a37e:popup:0','b8de1fe22294a88c:popup:0']
def broken():
    value=deepcopy(d.data())
    next(o for o in value['candidate_outcomes'] if o['candidate']['page_url'].endswith('/Brynhands_Mark'))['source_row_links']=[]
    return value
class SearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.ref=u.load(u.OUT/'reference.json');cls.lookup=d.Lookup()
    def test_all_output_ids(self):
        expected={}
        for g in self.ref['groups']:
            detail=self.lookup.get(g)
            pages=[detail['primary_page']]+[x['page'] for x in detail['related_language_pages']+detail['base_source_pages']]
            for p in pages:
                for v in p['unique_displays']+p['base_displays']+p['related_source_popups']:
                    expected.setdefault(v['source_representation_id'],set()).add(g['group_id'])
        for identifier,groups in expected.items():
            search=self.lookup.additional_matches(self.ref,identifier)
            self.assertEqual({g['group_id'] for g in search['matches']},groups,identifier)
            self.assertFalse(search['diagnostics'])
        (OUT/'coverage.json').write_text(json.dumps({'unique_popup_ids':len(expected),'popup_group_links':sum(map(len,expected.values())),'unsearchable':0}),encoding='utf-8')
    def test_shared_base_dedup(self):
        corpus=deepcopy(d.data());g=u.find(self.ref,'Astramentis')[0]
        p=next(p for p in corpus['pages'] if p['source']['requested_url']==g['page_url'])
        link={'line':1,'links':[{'href':'https://poe2db.tw/us/Wooden_Club'}]}
        p['base_links']+=[link,link]
        result=d.Lookup(corpus).additional_matches(self.ref,IDS[2])
        groups=[g['group_id'] for g in result['matches']]
        self.assertEqual(len(groups),2);self.assertEqual(len(set(groups)),2)
        self.assertTrue(all(result['evidence'][gid] for gid in groups))
    def test_broken_and_limit(self):
        lookup=d.Lookup(broken())
        with patch.object(d,'Lookup',return_value=lookup):
            for q in ['Brynhand']+IDS:
                value=json.loads(u.query(q,json_output=True,details=True,limit=1))
                self.assertEqual(value['details_search']['status'],'link_validation_failed')
                self.assertEqual(value['results'],[])
                self.assertTrue(value['details_search']['diagnostics'])
                self.assertIn('저장 자료는 발견했지만 연결 검증 실패',u.query(q,details=True,limit=1))
            value=json.loads(u.query('a',json_output=True,details=True,limit=1))
            self.assertTrue(value['details_search']['diagnostics']);self.assertEqual(value['details_search']['diagnostics_omitted'],0)
    def test_unknown_id(self):
        r=self.lookup.additional_matches(self.ref,'does-not-exist:popup:0')
        self.assertEqual(r['status'],'not_found');self.assertEqual(r['diagnostics'],[])
    def test_real_cli(self):
        records=[]
        for bad in [False,True]:
            for q in IDS+['Brynhand','does-not-exist:popup:0']:
                for as_json in [False,True]:
                    args=([str(Path(__file__).resolve()),'--broken-cli'] if bad else ['scripts/search_corpus.py'])+[q,'--uniques','--details','--limit','1']+(['--json'] if as_json else [])
                    cmd=[sys.executable,'-X','utf8']+args
                    p=subprocess.run(cmd,cwd=u.ROOT,capture_output=True,text=True,encoding='utf-8')
                    self.assertEqual(p.returncode,0,p.stderr)
                    expected='not_found' if q.startswith('does-') else ('link_validation_failed' if bad else 'linked')
                    if as_json:self.assertEqual(json.loads(p.stdout)['details_search']['status'],expected)
                    else:self.assertIn({'not_found':'일치하는 저장 자료 없음','link_validation_failed':'저장 자료는 발견했지만 연결 검증 실패','linked':'정상 연결된 검색 결과'}[expected],p.stdout)
                    records.append({'command':cmd,'exit_code':p.returncode,'stdout':p.stdout,'isolated_corruption':bad})
        (OUT/'cli.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='--broken-cli':
        corpus=broken();sys.argv=['scripts/search_corpus.py']+sys.argv[2:]
        with patch.object(d,'data',return_value=corpus):
            import search_corpus;search_corpus.main()
    else:unittest.main(verbosity=2)
