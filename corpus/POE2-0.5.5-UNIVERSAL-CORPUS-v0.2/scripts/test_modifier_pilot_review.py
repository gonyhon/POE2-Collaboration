"""독립 검토 두 결함의 격리 회귀. JS를 실행하지 않는다."""
import copy
import json
import unittest
from unittest.mock import patch
import normalize_modifier_pilot as p

class ReviewTests(unittest.TestCase):
    def extract(self,body):return [r['value'] for r in p.extract_views('<script>'+body+'</script>')]
    def test_comments_strings_and_escapes(self):
        fake='new ModsView({"fake":1});'
        inert=['// '+fake,'/* '+fake+' */',"const s='"+fake+"';",'const s="new ModsView({});";',
               "const s='escaped \\' "+fake+"';",'const s="escaped \\" new ModsView({});";']
        for code in inert:
            with self.subTest(code=code):
                with self.assertRaisesRegex(ValueError,'ModsView JSON 없음'):self.extract(code)
                self.assertEqual(self.extract(code+'\nnew ModsView({"real":1});'),[{'real':1}])
        self.assertEqual(self.extract('new /* comment */ ModsView({"a":1}); new ModsView({"b":2});'),[{'a':1},{'b':2}])
        self.assertEqual(self.extract('new ModsView({"text":"new ModsView({});"});'),[{'text':'new ModsView({});'}])
    def test_unsupported_and_strict_json(self):
        for code in ['const s=`new ModsView({});`;', 'const r=/new ModsView/;', '/* new ModsView({});',
                     "const s='new ModsView({});", 'const x=1/2; new ModsView({});']:
            with self.subTest(code=code):
                with self.assertRaisesRegex(p.ParsingUnsupported,'파싱 미지원'):self.extract(code)
        for arg in ['{"a":1,"a":2}','{"a":NaN}','{a:1}','{"a":run()}','{},run()']:
            with self.assertRaises(ValueError):self.extract('new ModsView('+arg+');')
    def fixture(self,fields):
        original=p.Sources.text
        def altered(src,url):
            text=original(src,url)
            if url==p.RINGS['us']:
                v=p.extract_views(text)[0];raw=copy.deepcopy(v['value']);row=raw['corrupted'][0]
                row.pop('Code',None);row.pop('hover',None);row.update(fields)
                text=text[:v['character_start']]+json.dumps(raw)+text[v['character_end']:]
            return text
        with patch.object(p.Sources,'text',altered):return p.build()
    def test_missing_independent_id_is_candidate(self):
        data=self.fixture({})
        r=[r for r in data['relationships'] if r.get('mod_id')=='CorruptionIncreasedMana1' and r.get('candidate_rows')]
        self.assertEqual(len(r),1);self.assertEqual(r[0]['status'],'link_unconfirmed')
    def test_different_explicit_id_is_diagnostic(self):
        for fields in [{'Code':'DifferentExplicitId'},{'hover':'?s=Data%5CMods%2FDifferentExplicitId'}]:
            data=self.fixture(fields)
            self.assertFalse([r for r in data['relationships'] if r.get('mod_id')=='CorruptionIncreasedMana1' and r.get('candidate_rows')])
            diag=next(d for d in data['unresolved'] if d.get('reason')=='explicit_id_mismatch')
            self.assertEqual(diag['expected_mod_id'],'CorruptionIncreasedMana1');self.assertEqual(diag['other_mod_id'],'DifferentExplicitId')
            self.assertTrue(diag['explicit_rows']);self.assertTrue(diag['other_evidence']);self.assertTrue(diag['explicit_evidence'])
    def test_conflicting_row_and_normal_match(self):
        data=self.fixture({'Code':'DifferentExplicitId','hover':'?s=Data%5CMods%2FCorruptionIncreasedMana1'})
        self.assertFalse([r for r in data['relationships'] if r.get('mod_id')=='CorruptionIncreasedMana1' and r.get('candidate_rows')])
        diag=next(d for d in data['unresolved'] if d.get('reason')=='row_identifier_conflict')
        self.assertIsNone(diag['other_mod_id']);self.assertEqual(len(diag['other_evidence']),2)
        data=self.fixture({'Code':'CorruptionIncreasedMana1'})
        r=next(r for r in data['relationships'] if r.get('mod_id')=='CorruptionIncreasedMana1' and r['status']=='id_string_match')
        self.assertEqual(r['cardinality'],'1:1');self.assertEqual(r['effect_equivalence'],'unconfirmed')

    def test_mixed_match_mismatch_and_order(self):
        observed=[]
        for reverse in [False,True]:
            original=p.Sources.text
            def altered(src,url):
                text=original(src,url)
                if url==p.RINGS['us']:
                    v=p.extract_views(text)[0];raw=copy.deepcopy(v['value']);row=raw['corrupted'][0]
                    row['Code']='CorruptionIncreasedMana1';extra=copy.deepcopy(row)
                    extra['Code']='DifferentExplicitId';extra.pop('hover',None)
                    raw['corrupted'].append(extra)
                    if reverse:raw['corrupted'].reverse()
                    text=text[:v['character_start']]+json.dumps(raw)+text[v['character_end']:]
                return text
            with patch.object(p.Sources,'text',altered):data=p.build()
            matches=[r for r in data['relationships'] if r.get('mod_id')=='CorruptionIncreasedMana1' and r['status']=='id_string_match']
            self.assertEqual(len(matches),1)
            diag=next(d for d in data['unresolved'] if d.get('reason')=='explicit_id_mismatch' and d.get('expected_mod_id')=='CorruptionIncreasedMana1')
            self.assertEqual(diag['other_mod_id'],'DifferentExplicitId')
            self.assertNotIn(diag['other_row'],matches[0]['us_rows'])
            self.assertFalse([r for r in data['relationships'] if diag['other_row'] in r.get('candidate_rows',[])])
            self.assertTrue(diag['explicit_evidence']);self.assertTrue(diag['other_source'])
            observed.append((diag['expected_mod_id'],diag['other_mod_id'],matches[0]['cardinality']))
        self.assertEqual(observed[0],observed[1])

    def test_mismatch_scope_excludes_other_category_and_item_path(self):
        original=p.Sources.text
        def altered(src,url):
            text=original(src,url)
            if url==p.RINGS['us']:
                v=p.extract_views(text)[0];raw=copy.deepcopy(v['value'])
                extra=copy.deepcopy(raw['corrupted'][0]);extra['Code']='UnrelatedCategory';extra.pop('hover',None)
                raw['normal'].append(extra)
                extra=copy.deepcopy(raw['essence'][0]);extra['Code']='UnrelatedItem'
                extra['Name']='IncreasedLife2';raw['essence'].append(extra)
                text=text[:v['character_start']]+json.dumps(raw)+text[v['character_end']:]
            return text
        with patch.object(p.Sources,'text',altered):data=p.build()
        self.assertFalse([d for d in data['unresolved'] if d.get('reason')=='explicit_id_mismatch' and d.get('other_mod_id') in ['UnrelatedCategory','UnrelatedItem']])

if __name__=='__main__':unittest.main(verbosity=2)
