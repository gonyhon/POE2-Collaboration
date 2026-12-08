"""읽기 전용 Character 조회의 관계·필터·오류·표시 제한 집중 검사."""
import copy
import json
import unittest
from collections import Counter
import character_lookup as lookup

class LookupTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.s=lookup.Store()

    def test_representatives(self):
        s=self.s
        for query in ('Warrior','Titan','엄청난 역량','키타바의 각인','Rupture the Flesh','38813','심연의 리치','Heat of the Forge','/nodes/58058'):
            r=s.search(query,limit=30);self.assertTrue(r['results'],query);self.assertFalse(r['diagnostics'],query)
            md=lookup.markdown(r);self.assertIn('AUDITED_PARTIAL',md);self.assertIn('commit_labeled_0.5.5',md)
        kit=s.search('키타바의 각인');self.assertEqual({x['official']['record']['source_key'] for x in kit['results']},{'16276','60913'})
        r=s.search('38813');self.assertEqual(r['results'][0]['poe2db'][0]['official_links'][0]['status'],'hash_only_match')
        r=s.search('/skillOverrides/390');self.assertTrue(r['results'][0]['official']['referencing_override_pairs'])
        self.assertEqual(r['results'][0]['kind'],'skillOverrides')
        r=s.search('https://poe2db.tw/kr/Abyssal_Lich');self.assertEqual(r['results'][0]['poe2db'][0]['structure_status'],'structure_unconfirmed')
        self.assertEqual(s.search('/nodes/58058')['results'][0]['poe2db_availability'],'not_observed_for_official_record')

    def test_filters_and_no_result(self):
        s=self.s
        self.assertEqual(s.search('Colossal Capacity',class_filter='Warrior')['status'],'linked')
        self.assertEqual(s.search('Colossal Capacity',class_filter='Monk')['status'],'filtered_out')
        self.assertEqual(s.search('Colossal Capacity',class_filter='Fabricated')['status'],'invalid_filter')
        self.assertEqual(s.search('Fabricated query',class_filter='Warrior')['status'],'not_found')
        self.assertEqual(s.search('https://poe2db.tw/kr/Abyssal_Lich',asc_filter='Abyssal Lich')['status'],'filtered_out')
        self.assertEqual(s.search('/skillOverrides/390',asc_filter='Witch3b')['status'],'linked')
        self.assertEqual(s.search('/skillOverrides/390',asc_filter='Witch3')['status'],'filtered_out')

    def test_broken_link_filter_and_limit(self):
        s=self.s;pid=next(p for p,x in s.pages.items() if x['source']['request_url'].endswith('/Colossal_Capacity'));l=s.links[pid][0];before=copy.deepcopy(l)
        try:
            l['candidates'][0]['pointer']='/nodes/Fabricated';s.page_cache.clear()
            r=s.search('Colossal Capacity',class_filter='Warrior');self.assertEqual(r['status'],'linked_with_errors');self.assertTrue(r['diagnostics']);self.assertEqual(r['results'][0]['poe2db'],[])
            s.page_cache.clear();r=s.search('Colossal Capacity',class_filter='Monk');self.assertEqual(r['status'],'filtered_out');self.assertEqual(r['diagnostics'],[]);self.assertNotIn(pid,s.page_cache)
            r=s.search('*',limit=1);self.assertEqual(r['shown'],1);self.assertTrue(any(x['record_id']==pid for x in r['diagnostics']))
            self.assertIn('연결 오류',lookup.markdown(r));self.assertGreater(r['omitted'],0)
        finally:l.clear();l.update(before);s.page_cache.clear()

    def test_main_additional_not_mixed(self):
        s=self.s;pid=next(p for p,x in s.pages.items() if x['source']['request_url'].endswith('/Called_Shots'))
        r=s.search('https://poe2db.tw/kr/Called_Shots',extra=0)['results'][0]['poe2db'][0]
        self.assertEqual(r['additional_popups']['shown'],0);self.assertGreater(r['additional_popups']['omitted'],0)
        self.assertTrue(all(x['context']=='main_ascendancy_popup' for x in r['main_effects']))
        e=next(x for x in s.pageparts[pid]['other_effect_blocks'] if x['context']=='embedded_additional_popup');old=e['context']
        try:
            e['context']='main_ascendancy_popup';s.page_cache.clear();self.assertTrue(s.search('https://poe2db.tw/kr/Called_Shots')['diagnostics'])
        finally:e['context']=old;s.page_cache.clear()
        extra=s.pageparts[pid]['popups'][-1];r=s.search(extra['record_id'],extra=0)
        self.assertTrue(any(x['record_id']==extra['record_id'] for y in r['results'] for x in y['matched_local_records']))

    def test_duplicate_spaces_and_multiple_candidates(self):
        # 독립 공식 공간에 같은 skill/id가 있으면 검색에서 한 개로 축약하지 않는다.
        off=copy.deepcopy(self.s.off);raw=copy.deepcopy(self.s.pinned);ko=copy.deepcopy(self.s.ko)
        original=next(r for r in off['records']['nodes'] if r['source_key']=='60634');extra=copy.deepcopy(original)
        extra['pointer']='/skillOverrides/60634';extra['record_id']=lookup.official.rid(extra['pointer']);off['records']['skillOverrides'].append(extra);raw['skillOverrides']['60634']=extra['raw']
        from verify_ascendancy_details import independent_links
        for l in ko['official_links']:
            if '60634' in l['hashes']:
                ca=copy.deepcopy(l['candidates'][0]);ca.update(pointer=extra['pointer'],record_id=extra['record_id'],area='skillOverrides');l['candidates'].append(ca);l['status']='multiple_candidates';l['candidate_space']='multiple_spaces'
        store=lookup.Store(off,ko,raw);r=store.search('60634');self.assertEqual({x['kind'] for x in r['results'] if x['official']},{'nodes','skillOverrides'})
        self.assertFalse(r['diagnostics']);self.assertTrue(all(x['poe2db'][0]['official_links'][0]['status']=='multiple_candidates' for x in r['results']))

    def test_missing_expression_and_broken_row_not_hidden(self):
        ko=dict(self.s.ko);pid=next(p for p,x in self.s.pages.items() if x['source']['request_url'].endswith('/Colossal_Capacity'))
        ko['pages']=copy.deepcopy(ko['pages']);page=next(p for p in ko['pages'] if p['record_id']==pid)
        rowid=page['source']['source_row_ids'][0];page['source']['source_row_ids']=[]
        ko['expressions']=[r for r in ko['expressions'] if r['page_id']!=pid]
        s=lookup.Store(self.s.off,ko,self.s.pinned)
        for q in (rowid,'엄청난 역량','60634'):
            r=s.search(q);self.assertTrue(r['diagnostics']);self.assertEqual(r['status'],'linked_with_errors')
            self.assertTrue(all(not x['poe2db'] for x in r['results']))
        r=s.search(rowid,class_filter='Monk');self.assertEqual(r['status'],'filtered_out');self.assertEqual(r['diagnostics'],[])
        self.assertTrue(self.s.search('Marauder1')['results'])

if __name__=='__main__':unittest.main(verbosity=2)
