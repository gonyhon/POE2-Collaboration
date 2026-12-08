"""고유 상세 조회 연결·불확실성·기존 결과 보존 검증."""
import json
import unittest
from copy import deepcopy
from collections import Counter
import unique_reference as u
from unique_details_lookup import Lookup,render
from unique_details_lookup_audit import AUDIT,save
class DetailsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ref=u.load(u.OUT/'reference.json');cls.lookup=Lookup()
    def group(self,name):return u.find(self.ref,name)[0]
    def test_all_source_rows_and_roles(self):
        counts=Counter();rows=[];failures=[]
        for g in self.ref['groups']:
            o,p,error=self.lookup.connect(g)
            if error:failures.append((g['group_id'],error));continue
            d=self.lookup.get(g);v=d['primary_page']
            self.assertEqual(d['page_link_status'],'page_source_only')
            self.assertEqual(d['representation_link_status'],'link_unconfirmed')
            self.assertEqual(v['source'],p['source'])
            observed=v['unique_displays']+v['base_displays']+v['related_source_popups']
            self.assertEqual({x['source_representation_id'] for x in observed},{x['source_representation_id'] for x in p['popups']})
            for popup in p['popups']:self.assertIn(popup,observed)
            self.assertEqual(v['embedded_item_examples'],p['embedded_item_examples'])
            self.assertEqual(v['cultivated_rows'],p['cultivated_rows'])
            self.assertEqual(v['mutation_comparison_rows'],p['mutation_comparison_rows'])
            counts.update(x['role'] for x in observed);rows.extend(o['candidate']['source_rows'])
        self.assertEqual(failures,[])
        self.assertEqual(Counter(rows),Counter(r['row_id'] for r in self.ref['rows']))
        save('coverage.json',{'groups':len(self.ref['groups']),'source_rows':len(rows),'role_counts':dict(counts),'link_errors':failures})
    def test_bad_links_fail_closed(self):
        g=self.group('Brynhand');bad=deepcopy(g);bad['source_row_ids']=['other:999'];self.assertIsNotNone(self.lookup.connect(bad)[2])
        bad=deepcopy(g);bad['page_url']=self.group('Astramentis')['page_url'];self.assertIsNotNone(self.lookup.connect(bad)[2])
        bad=deepcopy(g);bad['page_url']='https://example.invalid/same-name';d=self.lookup.get(bad)
        self.assertEqual(d['page_link_status'],'link_unconfirmed');self.assertIsNone(d['primary_page']);self.assertIn('연결 실패',render(d))
    def test_grand_all_expressions_and_baseline(self):
        d=self.lookup.get(self.group('Grand Spectrum'));p=d['primary_page']
        raw=self.lookup.pages[p['source']['requested_url']][0]
        self.assertEqual(len(p['unique_displays']),3)
        self.assertEqual(len({x['source_representation_id'] for x in p['unique_displays']}),3)
        text=render(d)
        for v in raw['popups']:self.assertIn(v['text'],text)
        value=json.loads(u.query('Grand Spectrum',json_output=True,baseline=True,details=True))
        self.assertEqual(len(value['baseline_0_5']['records']),3)
        self.assertIn('current_snapshot',value['results'][0]);self.assertIn('additional_live_details',value['results'][0])
    def test_flask_quality_and_examples(self):
        d=self.lookup.get(self.group('Melting Maelstrom'));p=d['primary_page']
        self.assertTrue(p['embedded_item_examples']);self.assertTrue(d['base_source_pages'])
        for r in d['related_language_pages']:
            for e in r['page']['embedded_item_examples']:
                self.assertEqual(e['value']['ilvl'],79)
                self.assertIn('9.80',str(e['value']))
        self.assertIn('310',p['unique_displays'][0]['text']);self.assertIn('품질',render(d))
    def test_related_and_mutation_rows(self):
        d=self.lookup.get(self.group('Seeing Stars'));self.assertEqual(len(d['primary_page']['related_source_popups']),1)
        self.assertEqual(d['primary_page']['related_source_popups'][0]['role'],'related_notable_popup')
        d=self.lookup.get(self.group("Greed's Embrace"));self.assertEqual(len(d['primary_page']['cultivated_rows']),1)
        d=self.lookup.get(self.group("Atziri's Acuity"));self.assertTrue(d['primary_page']['mutation_comparison_rows'])
        self.assertEqual(len(d['primary_page']['cultivated_rows']),1)
    def test_original_queries_unchanged(self):
        before=u.load(AUDIT/'default_before.json')
        for q,expected in before.items():self.assertEqual(u.query(q,json_output=True,baseline=True),expected)
        plain=json.loads(u.query('Brynhand',json_output=True));self.assertNotIn('additional_live_details',plain['results'][0])
    def test_search_and_baseline_no_inheritance(self):
        g=self.group('Brynhand');d=self.lookup.get(g)
        for text in [g['names_ko'][0],g['group_id'],g['source_row_ids'][0],"Brynhand's Mark",d['primary_page']['unique_displays'][0]['source_representation_id']]:
            value=json.loads(u.query(text,json_output=True,details=True))
            self.assertEqual(value['results'][0]['current_snapshot']['group_id'],g['group_id'])
            actual=value['results'][0]['additional_live_details'];self.assertEqual(actual['version'],'version_unconfirmed')
            for key in ['representation_link_status','unique_internal_id_status','official_english_status']:self.assertEqual(actual[key],'link_unconfirmed')
        with_baseline=json.loads(u.query('Brynhand',json_output=True,baseline=True,details=True))
        self.assertEqual(with_baseline['results'][0]['additional_live_details'],d)
if __name__=='__main__':unittest.main(verbosity=2)
