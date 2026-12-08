"""Modifiers 정규화 전수 보존 및 검색/필터/오류 격리 검사."""
import unittest,json,sqlite3
from collections import Counter,defaultdict
from copy import copy
import modifier_reference as m
class ModifierTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.data,cls.index=m.stored();cls.store=m.Store()
    def test_all_raw_records_groups_and_db(self):
        d=self.data
        self.assertEqual(d['mods'],m.load(m.ROOT/m.PATHS['mods']));self.assertEqual(d['bases'],m.load(m.ROOT/m.PATHS['bases']))
        raw=m.load(m.ROOT/m.PATHS['relations']);expected=[]
        for gi,g in enumerate(d['relation_groups']):
            self.assertEqual(g['value'],raw[g['item_class']][g['tag_group']])
            for gen,fams in g['value']['mods'].items():
                for fam,mods in fams.items():
                    for mid,lv in mods.items():
                        for bi,bid in enumerate(g['value']['bases']):expected.append([gi,bi,bid,gen,fam,mid,lv])
        self.assertEqual(d['relations'],expected)
        con=sqlite3.connect((m.ROOT/'db/poe2_0_5_5_reference.sqlite').as_uri()+'?mode=ro',uri=True)
        tuples=[(d['relation_groups'][gi]['item_class'],d['relation_groups'][gi]['tag_group'],bid,gen,fam,mid,lv) for gi,bi,bid,gen,fam,mid,lv in expected]
        self.assertEqual(Counter(tuples),Counter(con.execute('SELECT item_class,tag_group,base_id,generation_type,mod_family,mod_id,required_level FROM mods_by_base')))
        self.assertEqual(con.execute("SELECT count(*) FROM entities WHERE dataset='corruptions'").fetchone()[0],6);con.close()
    def test_corruptions_rows_not_wrappers(self):
        raw=m.load(m.ROOT/m.PATHS['corruptions']);rows=self.data['corruption_rows']
        self.assertEqual([r['value'] for r in rows],[r for rs in raw['by_item_class'].values() for r in rs])
        self.assertEqual(len(rows),200);self.assertEqual(len({r['value']['mod_id'] for r in rows}),127)
        mid=next(mid for mid,ids in self.index['corruption_ids'].items() if len(ids)>1)
        result=self.store.search(mid,baseline=True)['results'][0]
        self.assertEqual(result['corruptions_baseline_0_5'],[dict(r,mod_link_status='exact_id_present',link_basis='원본 mod ID 정확히 일치. 버전/효과 동일성 미확정.') for r in rows if r['value']['mod_id']==mid])
    def test_index_all_ids_and_order(self):
        d=self.data;idx=self.index
        self.assertEqual(Counter(mid for ids in idx['domain'].values() for mid in ids),Counter(d['mods'].keys()))
        self.assertEqual(Counter(i for ids in idx['mod_relations'].values() for i in ids),Counter(range(len(d['relations']))))
        self.assertEqual(Counter(i for ids in idx['corruption_ids'].values() for i in ids),Counter(range(len(d['corruption_rows']))))
        for mid,r in d['mods'].items():
            self.assertIsInstance(mid,str)
            self.assertTrue(all(mid in idx['stat'][s['id']] for s in r['stats']))
            self.assertEqual(self.store.search(mid)['results'][0]['mod_id'],mid)
    def test_representatives_and_search(self):
        d=self.data
        chosen={'prefix':next(mid for mid,r in d['mods'].items() if r['generation_type']=='prefix'),'suffix':'Strength1',
            'multi_stat':next(mid for mid,r in d['mods'].items() if len(r['stats'])>1),
            'no_relation':next(mid for mid in d['mods'] if mid not in self.index['mod_relations']),
            'no_text':next(mid for mid,r in d['mods'].items() if not r.get('text')),
            'zero_weight':'Strength1',
            'duplicate_corruption':next(mid for mid,ids in self.index['corruption_ids'].items() if len(ids)>1)}
        m.save(m.DOC/'representatives.json',chosen)
        for key,mid in chosen.items():
            result=self.store.search(mid,baseline=True);self.assertEqual(result['total'],1)
            self.assertEqual(result['results'][0]['value'],d['mods'][mid])
            self.assertIn(mid,m.render(result))
        self.assertEqual(self.store.search(chosen['no_text'])['results'][0]['text_status'],'not_stated')
        self.assertIn('Strength1',[r['mod_id'] for r in self.store.search('additional_strength',limit=1000)['results']])
        self.assertIn('Strength1',[r['mod_id'] for r in self.store.search('+(5-8) to [Strength|Strength]',limit=1000)['results']])
    def test_filters_limit_and_absence(self):
        self.assertEqual(self.store.search('Strength1',generation='prefix')['search_status'],'filtered_out')
        self.assertEqual(self.store.search('no_such_123')['search_status'],'not_found')
        r=self.store.search('*',limit=1);self.assertEqual(r['total'],len(self.data['mods']));self.assertEqual(r['omitted'],len(self.data['mods'])-1)
        bid=next(bid for bid in self.data['bases'] if bid not in self.index['base_relations'])
        self.assertEqual(self.store.search('*',base_id=bid)['search_status'],'relations_not_observed')
        bid=next(iter(self.index['base_relations']));r=self.store.search('*',base_id=bid,limit=99999)
        self.assertTrue(r['results']);self.assertTrue(all(x['base_id']==bid for r in r['results'] for x in r['relations']))
        self.assertEqual(self.store.search('*',item_class='LifeFlask')['total'],self.store.search('*',item_class='Life Flasks')['total'])
    def test_link_failures_not_hidden_by_limit(self):
        d=dict(self.data);d['relations']=list(d['relations']);row=list(d['relations'][0]);row[-1]=99999;d['relations'][0]=row
        store=m.Store(d,self.index);r=store.search('*',limit=1)
        self.assertEqual(r['search_status'],'linked_with_errors');self.assertTrue(r['diagnostics']);self.assertEqual(r['diagnostics_omitted'],0)
        self.assertIn('원본 관계 또는 레벨 연결 불일치',m.render(r))
        d=dict(self.data);d['mods']=dict(d['mods']);missing=d['relations'][0][5];del d['mods'][missing]
        r=m.Store(d,self.index).search('*',base_id=d['relations'][0][2],limit=1);self.assertTrue(r['diagnostics'])
    def test_determinism(self):
        d,i=m.build();self.assertEqual(d,self.data);self.assertEqual(i,self.index)
if __name__=='__main__':unittest.main(verbosity=2)
