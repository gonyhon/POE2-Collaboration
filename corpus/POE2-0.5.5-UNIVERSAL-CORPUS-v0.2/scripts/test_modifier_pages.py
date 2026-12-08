"""현재 원문 전수 검증과 의도적 훼손 회귀. 네트워크 없음."""
import copy
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import normalize_modifier_pilot as p
import normalize_modifier_pages as n
import validate_modifier_pages as v
import validate_modifier_diagnostics as d

class Diagnostics(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pilot=p.build();cls.rows=d.source_rows()
        cls.diags=[x for x in cls.pilot['unresolved'] if x.get('reason') in ('explicit_id_mismatch','row_identifier_conflict')]
    def test_source_evidence_and_preserved_review(self):
        result=d.validate(self.diags,self.rows)
        self.assertEqual(result['expected_diagnostics'],len(self.diags))
        old=p.read(p.OUTPUT/'mixed_id_review/current_input_delta.json')['added_diagnostics']
        self.assertEqual(old,self.diags)
        self.assertEqual(self.pilot['relationships'],p.read(p.OUTPUT/'pilot.json')['relationships'])
    def test_fabricated_missing_wrong_scope_and_evidence_fail(self):
        mutations={
            'FabricatedA':lambda ds:ds[0].update(expected_mod_id='FabricatedA'),
            'FabricatedB':lambda ds:ds[0].update(other_mod_id='FabricatedB'),
            'wrong_row':lambda ds:ds[0].update(other_row=ds[0]['explicit_rows'][0]),
            'wrong_source':lambda ds:ds[0]['other_source'].update(json_pointer='/normal/99999'),
            'wrong_code':lambda ds:ds[0]['explicit_evidence'][0]['identification']['evidence'][0].update(value='FabricatedA'),
            'wrong_query':lambda ds:ds[0]['other_evidence'][0].update(query_value='Data/Mods/FabricatedB'),
            'outside_category':lambda ds:ds[0].update(category='normal'),
            'outside_item':lambda ds:ds[0].update(item_context=['Unrelated_Item']),
            'missing':lambda ds:ds.pop(),
            'duplicate':lambda ds:ds.append(copy.deepcopy(ds[0])),
        }
        for name,mutate in mutations.items():
            with self.subTest(name=name):
                values=copy.deepcopy(self.diags);mutate(values)
                with self.assertRaises(ValueError):d.validate(values,self.rows)

class Pages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.data=p.read(n.OUTPUT/'normalized.json')
    def test_all_sources_reassembly_relationships_and_indexes(self):
        self.assertEqual(v.validate(self.data)['source_rows'],len(self.data['rows']))
        self.assertTrue(all('ids' not in [c['category'] for c in page['categories']] for page in self.data['pages']))
        self.assertTrue(all(r['category'] not in n.CONTEXT for r in self.data['rows']))
    def test_deterministic_regeneration(self):
        fresh=n.build();self.assertEqual(n.fingerprint(fresh),n.fingerprint(self.data))
        with tempfile.TemporaryDirectory() as temp:
            out=Path(temp);n.write(fresh,out)
            for f in n.OUTPUT.rglob('*'):
                if f.is_file():self.assertEqual(f.read_bytes(),(out/f.relative_to(n.OUTPUT)).read_bytes(),str(f))
    def test_context_page_separation_and_channels(self):
        byhref={}
        for page in self.data['pages']:
            base=page['context'].get('baseitem',{});href=base.get('href')
            if href:byhref.setdefault(href,[]).append(page['page_id'])
        self.assertTrue(any(len(ids)>1 for ids in byhref.values()))
        self.assertTrue(self.data['indexes']['category']['socketable']);self.assertTrue(self.data['indexes']['category']['bonded'])
        self.assertTrue(any(r['type']=='alloy_item_class_mod' for r in self.data['relationships']))
        self.assertFalse(any(r['type']=='language_expression_mapping' for r in self.data['relationships']))
    def test_unknown_fields_categories_types_and_empty_arrays(self):
        # 동일 저장 페이지의 객체 추출만 격리 교체. 원문/manifest 쓰기 없음.
        payload={'baseitem':{'attr':[],'tags':None},'ids':[1,1], 'future':[
            {'Name':'X','Code':'A','hover':'?s=Data%5CMods%2FB','unknown':{'ordered':[True,1,1.0,None]}}],
            'empty_future':[],'normal':[{'Name':'A'}]}
        with patch.object(p,'extract_views',return_value=[{'value':payload,'character_start':0,'character_end':1}]):data=n.build()
        row=data['rows'][0]
        self.assertEqual(row['identification']['status'],'conflicting_identifiers')
        self.assertEqual(row['raw_value'],payload['future'][0])
        self.assertTrue(any(x.get('field')=='unknown' and x['status']=='interpretation_unsupported' for x in data['unresolved']))
        self.assertEqual(data['pages'][0]['context']['ids'],[1,1])
        self.assertEqual(data['pages'][0]['categories'][1]['state'],'explicit_empty_array')
    def test_bad_reference_missing_row_and_field_fail(self):
        # 각 훼손 후 복원하여 큰 출력의 불필요한 복제를 피한다.
        row=self.data['rows'][0];old=copy.deepcopy(row)
        try:
            row['source']['json_pointer']='/normal/99999'
            with self.assertRaises(ValueError):v.validate(self.data)
            row.clear();row.update(copy.deepcopy(old));row['raw_value']['Fabricated']=1
            with self.assertRaises(ValueError):v.validate(self.data)
        finally:row.clear();row.update(old)
        last=self.data['relationships'].pop()
        try:
            with self.assertRaises(ValueError):v.validate(self.data)
        finally:self.data['relationships'].append(last)

if __name__=='__main__':unittest.main(verbosity=2)
