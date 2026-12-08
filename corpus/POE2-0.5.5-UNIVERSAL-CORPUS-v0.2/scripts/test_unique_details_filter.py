import json,sys,subprocess,unittest
from copy import deepcopy
from unittest.mock import patch
import unique_reference as u
import unique_details_lookup as d
from test_unique_details_search import broken
OUT=u.ROOT/'docs/unique_reference/details_filter_fix'
PID='dd49a4ec0f787cb2:popup:0'
LABEL={'linked':'정상 연결된 검색 결과','filtered_out':'현재 필터에 해당하는 결과 없음','not_found':'일치하는 저장 자료 없음','link_validation_failed':'저장 자료는 발견했지만 연결 검증 실패','linked_with_errors':'정상 연결 결과와 연결 검증 실패가 함께 있음'}
class FilterTests(unittest.TestCase):
    def test_matrix_and_cli(self):
        records=[]
        for bad in [False,True]:
            for dataset in ['weapon','armour']:
                for q in ['Brynhand',PID]:
                    expected=('filtered_out' if dataset=='armour' else ('link_validation_failed' if bad else 'linked'))
                    for fmt in [False,True]:
                        prefix=['scripts/test_unique_details_search.py','--broken-cli'] if bad else ['scripts/search_corpus.py']
                        cmd=[sys.executable,'-X','utf8','-B']+prefix+[q,'--uniques','--details','--dataset',dataset]+(['--json'] if fmt else [])
                        p=subprocess.run(cmd,cwd=u.ROOT,capture_output=True,text=True,encoding='utf-8')
                        self.assertEqual(p.returncode,0,p.stderr)
                        if fmt:
                            obj=json.loads(p.stdout);self.assertEqual(obj['details_search']['status'],expected)
                            if expected=='filtered_out':self.assertEqual(obj['details_search']['diagnostics'],[]);self.assertEqual(obj['results'],[])
                        else:self.assertIn(LABEL[expected],p.stdout)
                        records.append({'command':cmd,'exit_code':p.returncode,'expected_status':expected,'stdout':p.stdout})
        (OUT/'cli.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
    def test_nonexistent(self):
        lookup=d.Lookup()
        with patch.object(d,'Lookup',return_value=lookup):
            for q in ['no_such_item_12345','no_such_id:popup:99']:
                for fmt in [False,True]:
                    result=u.query(q,dataset='armour',details=True,json_output=fmt)
                    if fmt:self.assertEqual(json.loads(result)['details_search']['status'],'not_found')
                    else:self.assertIn(LABEL['not_found'],result)
    def test_shared_cross_category_and_limit(self):
        corpus=deepcopy(d.data());ref=u.load(u.OUT/'reference.json')
        # 이름·ID가 같은 공유 팝업 fixture. 실제 베이스는 typeLine만 있어 이름 검색 대상이 아니다.
        base=next(p for p in corpus['pages'] if p['source']['requested_url']=='https://poe2db.tw/us/Wooden_Club')
        base['popups'][0]['unlabelled_footer_text'].append({'text':'Shared filter fixture'})
        for name in ['Bramblejack','Astramentis']:
            g=u.find(ref,name)[0];p=next(p for p in corpus['pages'] if p['source']['requested_url']==g['page_url'])
            row={'line':1,'links':[{'href':'https://poe2db.tw/us/Wooden_Club'}]};p['base_links'] += [row,row]
            if name=='Astramentis':next(o for o in corpus['candidate_outcomes'] if o['candidate']['page_url']==g['page_url'])['source_row_links']=[]
        lookup=d.Lookup(corpus);records=[]
        with patch.object(d,'Lookup',return_value=lookup):
            for q in ['Shared filter fixture','b8de1fe22294a88c:popup:0']:
                for category,expected in [(None,'linked_with_errors'),('weapon','linked'),('armour','linked'),('other','link_validation_failed'),('no_category','filtered_out')]:
                    for fmt in [False,True]:
                        result=u.query(q,dataset=category,limit=1,details=True,json_output=fmt)
                        if fmt:
                            obj=json.loads(result);self.assertEqual(obj['details_search']['status'],expected)
                            if category is None:
                                self.assertEqual(obj['total_matches'],2);self.assertEqual(obj['returned'],1)
                                self.assertEqual(obj['details_search']['diagnostic_count'],1);self.assertEqual(obj['details_search']['diagnostics_omitted'],0)
                            if category in ['weapon','armour','no_category']:self.assertFalse(obj['details_search']['diagnostics'])
                        else:self.assertIn(LABEL[expected],result)
                        records.append({'query':q,'dataset':category,'limit':1,'json':fmt,'expected':expected,'result':json.loads(result) if fmt else result})
        (OUT/'isolated_shared.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
if __name__=='__main__':unittest.main(verbosity=2)
