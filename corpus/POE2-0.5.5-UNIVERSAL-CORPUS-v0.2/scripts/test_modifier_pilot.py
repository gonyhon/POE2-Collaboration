"""대표 정규화의 전수 보존·오류 격리 검사. 입력 원문을 수정하지 않는다."""
import copy
import json
import unittest
from collections import Counter
from unittest.mock import patch
import normalize_modifier_pilot as p

class PilotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=p.build();cls.sources=p.Sources();cls.rows={r['row_id']:r for r in cls.data['modifier_rows']}
    def test_all_rings_rows_fields_and_empty_categories(self):
        for page in self.data['pages']:
            url=p.RINGS[page['language']];source=self.sources.text(url)
            lo=page['source']['character_start'];hi=page['source']['character_end']
            original=json.loads(source[lo:hi])
            rebuilt=copy.deepcopy(page['view_context'])
            for category in page['categories']:
                rebuilt[category['category']]=[self.rows[rid]['raw_value'] for rid in category['row_ids']]
                for i,rid in enumerate(category['row_ids']):
                    self.assertEqual(self.rows[rid]['ordinal'],i)
                    self.assertEqual(self.rows[rid]['source']['json_pointer'],p.pointer(category['category'],i))
            self.assertEqual(original,rebuilt)
        self.assertEqual(len(self.rows),len(self.data['modifier_rows']))
        self.assertTrue(any(c['state']=='explicit_empty_array' for page in self.data['pages'] for c in page['categories']))
    def test_name_and_direct_ids(self):
        rows=self.data['modifier_rows']
        noid=next(r for r in rows if r['language']=='kr' and r['category']=='normal' and r['ordinal']==0)
        self.assertEqual(noid['identification']['status'],'field_absent');self.assertIsNone(noid['identification']['mod_id'])
        self.assertEqual(noid['identification']['name_role'],'display_name')
        query=next(r for r in rows if r['identification']['mod_id']=='IncreasedEvasionRating2')
        self.assertEqual(query['identification']['evidence'][0]['basis'],'explicit_data_mods_query')
        corruption=next(r for r in rows if r['language']=='kr' and r['identification']['mod_id']=='CorruptionIncreasedMana1')
        self.assertEqual(corruption['identification']['name_role'],'identifier_label_corroborated')
        essence=next(r for r in rows if r['category']=='essence' and r['ordinal']==0)
        self.assertEqual(essence['identification']['name_role'],'crafting_item_markup')
        self.assertEqual(essence['identification']['mod_id'],'IncreasedLife2')
        arbitrary=p.identifiers({'Name':'Strength1'},'normal',p.RINGS['kr'])
        self.assertIsNone(arbitrary['mod_id'])
    def test_language_relations_not_ordinal_or_name_confirmation(self):
        for r in self.data['relationships']:
            if r['type']=='language_page_mapping':
                self.assertEqual(r['status'],'site_language_link');self.assertEqual(r['effect_equivalence'],'unconfirmed')
            if r['type']=='language_expression_mapping' and r['status']=='id_string_match':
                self.assertEqual(len(r['kr_rows']),1);self.assertEqual(len(r['us_rows']),1)
                for rid in r['kr_rows']+r['us_rows']:
                    self.assertEqual(self.rows[rid]['identification']['mod_id'],r['mod_id'])
                    self.assertEqual(self.rows[rid]['identification']['status'],'explicit_id')
            if r.get('candidate_rows'):self.assertEqual(r['status'],'link_unconfirmed')
        noid=[r['row_id'] for r in self.data['modifier_rows'] if r['identification']['status']=='field_absent']
        confirmed=[rid for r in self.data['relationships'] if r['type']=='language_expression_mapping' and r['status']=='id_string_match' for rid in r['kr_rows']+r['us_rows']]
        self.assertFalse(set(noid)&set(confirmed))
    def test_essence_all_class_rows_and_metadata(self):
        expected=[r for r in self.data['modifier_rows'] if r['category'] in ('essence','perfect_essence')]
        rels=[r for r in self.data['relationships'] if r['type'] in ('essence_item_class_mod','other_crafting_item_class_mod')]
        self.assertEqual(Counter(r['row_id'] for r in expected),Counter(r['source_rows'][0] for r in rels))
        for r in rels:
            raw=self.rows[r['source_rows'][0]]['raw_value'];self.assertEqual(r['raw_relation_fields'],raw)
            self.assertEqual(r['mod_id'],raw['Code'])
            if raw.get('IsAlloy'):self.assertEqual(r['type'],'other_crafting_item_class_mod')
        lesser=[r for r in rels if r['mod_id']=='IncreasedLife2']
        self.assertTrue(lesser)
        self.assertTrue(all(r['item_metadata']=='Metadata/Items/Currency/CurrencyLesserEssenceLife' for r in lesser))
        pages=[page for page in self.data['item_pages'] if 'Lesser_Essence_of_the_Body' in page['url']]
        self.assertEqual(len(pages),2)
        self.assertTrue(all(len(page['effect_tables'][0]['rows'])==11 for page in pages))
    def test_item_html_offsets_and_effect_channels(self):
        for page in self.data['item_pages']:
            text=self.sources.text(page['url'])
            for popup in page['popups']:
                self.assertEqual(popup['html'],text[popup['character_start']:popup['character_end']])
                for block in popup['blocks']:
                    self.assertEqual(block['html'],text[block['character_start']:block['character_end']])
                    if 'bondedMod' in block['classes']:self.assertEqual(block['effect_channel'],'bonded')
            for table in page['effect_tables']:
                self.assertEqual(table['html'],text[table['character_start']:table['character_end']])
                self.assertEqual(table['row_mod_id_status'],'field_absent')
        iron=[x for page in self.data['item_pages'] if '/kr/Iron_Rune' in page['url'] for po in page['popups'] for x in po['blocks']]
        self.assertTrue(any(x['effect_channel']=='ordinary' for x in iron));self.assertTrue(any(x['effect_channel']=='bonded' for x in iron))
    def test_augments_all_fields_relations_and_no_invented_values(self):
        _,source=self.sources.data('/augments.min.json')
        rels=[r for r in self.data['relationships'] if r['type']=='augment_item_category_stats']
        expected=[]
        for item in self.data['augment_items']:
            mid=item['metadata'];self.assertEqual(item['raw_value'],source[mid])
            for cat,fields in source[mid]['categories'].items():
                for channel,prefix in [('ordinary',''),('bonded','bonded_')]:
                    if prefix+'stats' not in fields and prefix+'stat_text' not in fields:continue
                    expected.append((mid,cat,channel))
                    r=next(r for r in rels if (r['metadata'],r['category'],r['effect_channel'])==(mid,cat,channel))
                    self.assertEqual(r['stats'],fields.get(prefix+'stats'));self.assertEqual(r['stat_text'],fields.get(prefix+'stat_text'))
                    self.assertEqual(r['target'],fields.get('target'));self.assertEqual(r['raw_numeric_values_status'],'field_absent')
                    self.assertNotIn('raw_numeric_values',r)
        self.assertEqual(Counter(expected),Counter((r['metadata'],r['category'],r['effect_channel']) for r in rels))
        self.assertTrue(any(isinstance(r['target'],str) for r in rels));self.assertTrue(any(isinstance(r['target'],list) for r in rels))
        soul=next(r for r in rels if r['metadata'].endswith('/SoulCoreSpecial5'))
        self.assertEqual(len(soul['stats']),2);self.assertEqual(soul['limit'],'1');self.assertEqual(soul['target'],['Helmets'])
    def test_translation_all_rules_handlers_and_empty_reference(self):
        _,source=self.sources.data('/stat_descriptions.min.json');_,handlers=self.sources.data('/stat_value_handlers.min.json')
        rels=[r for r in self.data['relationships'] if r['type']=='display_template_stats']
        expected=0
        for r in self.data['translation_records']:
            raw=source[int(r['source']['json_pointer'][1:])];self.assertEqual(raw,r['raw_value'])
            for i,rule in enumerate(raw['English']):
                expected+=1
                matches=[x for x in rels if x['record_id']==r['record_id'] and x['source']['json_pointer'].endswith('/English/'+str(i))]
                self.assertEqual(len(matches),1);self.assertEqual(matches[0]['rule'],rule)
        self.assertEqual(len(rels),expected)
        strength=next(r for r in rels if r['ids']==['additional_strength'])
        self.assertEqual(strength['rule']['condition'],[{}]);self.assertEqual(strength['rule']['format'],['+#'])
        self.assertEqual(strength['rule']['index_handlers'],[[]])
        for r in self.data['handler_records']:self.assertEqual(r['raw_value'],handlers.get(r['handler_id']))
    def test_safe_json_no_javascript_evaluation(self):
        self.assertEqual(p.extract_views('<script>new ModsView({"normal":[]});</script>')[0]['value'],{'normal':[]})
        for payload in ['{normal:[]}','{"normal":callMe()}','{"normal":[],"normal":[1]}','{"value":NaN}','{"normal":[]}, doSomething()','{"normal":[]} + other']:
            with self.assertRaises((ValueError,json.JSONDecodeError)):p.extract_views('<script>new ModsView('+payload+');</script>')
        with self.assertRaises(ValueError):p.extract_views('<div>no supported data</div>')
    def test_isolated_conflict_multiple_candidates_and_no_fabrication(self):
        original=p.Sources.text
        def changed(src,url):
            text=original(src,url)
            if url==p.RINGS['kr']:
                v=p.extract_views(text)[0];raw=copy.deepcopy(v['value'])
                raw['essence'][0]['hover']='?s=Data%5CMods%2FDifferentId'
                raw['essence'].append(copy.deepcopy(raw['essence'][1]))
                text=text[:v['character_start']]+json.dumps(raw)+text[v['character_end']:]
            return text
        with patch.object(p.Sources,'text',changed):data=p.build()
        damaged=next(r for r in data['modifier_rows'] if r['language']=='kr' and r['category']=='essence' and r['ordinal']==0)
        self.assertEqual(damaged['identification']['status'],'conflicting_identifiers');self.assertIsNone(damaged['identification']['mod_id'])
        affected=[r for r in data['relationships'] if damaged['row_id'] in r.get('source_rows',[])]
        self.assertTrue(affected);self.assertTrue(all(r['status']=='link_unconfirmed' for r in affected))
        ambiguous=[r for r in data['relationships'] if r['status']=='multiple_candidates']
        self.assertTrue(ambiguous);self.assertTrue(all(r['effect_equivalence']=='unconfirmed' for r in ambiguous))
    def test_failure_states_and_determinism(self):
        self.assertEqual(p.build(),self.data)
        failures=[s for s in self.data['sources'] if s['status']==403]
        self.assertEqual({s['source_id'] for s in failures},{x['reference'] for x in self.data['unresolved'] if x['status']=='http_access_failure'})
        self.assertTrue(all(r['effect_equivalence']=='unconfirmed' and r['version_equivalence']=='unconfirmed' for r in self.data['relationships']))
        self.assertTrue(all(r['version_status']=='version_unconfirmed' for r in self.data['sources']))
        stored=p.read(p.OUTPUT/'pilot.json')
        # 보호된 과거 산출물은 덮어쓰지 않는다. 혼합 ID 수정은 진단만 추가한다.
        for key in stored:
            if key not in ('unresolved','counts'):self.assertEqual(self.data[key],stored[key])
        self.assertTrue(all(d in self.data['unresolved'] for d in stored['unresolved']))
        added=[d for d in self.data['unresolved'] if d not in stored['unresolved']]
        from validate_modifier_diagnostics import validate
        validate(self.data['unresolved'])
        for d in added:
            self.assertEqual(d['reason'],'explicit_id_mismatch')
            self.assertNotEqual(d['expected_mod_id'],d['other_mod_id'])
            self.assertTrue(d['explicit_evidence']);self.assertTrue(d['other_source'])
        for key in stored['counts']:
            if key!='unresolved':self.assertEqual(self.data['counts'][key],stored['counts'][key])
        self.assertEqual(Counter(d['status'] for d in self.data['unresolved']),self.data['counts']['unresolved'])
        source_ids={s['source_id'] for s in self.data['sources']}
        page_ids={page['page_id'] for page in self.data['item_pages']}
        for r in self.data['relationships']:
            for field in ['source_rows','kr_rows','us_rows','explicit_rows','candidate_rows']:
                self.assertTrue(set(r.get(field,[]))<=set(self.rows))
            if 'source' in r:self.assertIn(r['source']['source_id'],source_ids)
            for field in ['from_source','to_source']:
                if field in r:self.assertIn(r[field],source_ids)
            if 'page_id' in r:self.assertIn(r['page_id'],page_ids)

if __name__=='__main__':unittest.main(verbosity=2)
