"""이번 공지 원문·조회 변경층에 한정한 자체 검사. 과거 코퍼스 전수 감사 아님."""
import csv
import hashlib
import json
import re
import sqlite3
import sys
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import release_lookup as lookup
import build_release_reference as builder


def resolve(document,pointer):
    value=document
    for token in pointer[1:].split('/'):
        key=token.replace('~1','/').replace('~0','~')
        value=value[int(key)] if type(value) is list else value[key]
    return value


def leaves(node):
    if isinstance(node,dict):
        if node.get('type')=='text':yield node['text']
        elif node.get('type')=='hardBreak':yield '\n'
        else:
            for child in node.get('content',[]):yield from leaves(child)


def source_items(node,pointer='',parent=None):
    """생산 extract/검색 함수를 사용하지 않고 원본 객체를 순회한다."""
    if isinstance(node,dict):
        if node.get('type')=='listItem':
            yield pointer,node,parent
            parent=pointer
        for key,value in node.items():yield from source_items(value,pointer+'/'+key,parent)
    elif isinstance(node,list):
        for i,value in enumerate(node):yield from source_items(value,pointer+'/'+str(i),parent)


class ReleaseReference(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads((ROOT/'patches/patch_1_0_0_delta.json').read_text(encoding='utf8'))
        cls.source=json.loads((ROOT/cls.data['source']['path']).read_bytes())
        cls.rows={r['id']:r for r in cls.data['entries']}
        cls.old=json.loads((ROOT/builder.LEGACY).read_text(encoding='utf8'))

    def test_source_manifest(self):
        manifest=json.loads((ROOT/builder.EVIDENCE/'sources/manifest.json').read_text(encoding='utf8'))
        for row in manifest:
            body=(ROOT/row['path']).read_bytes()
            self.assertEqual(len(body),row['bytes']);self.assertEqual(hashlib.sha256(body).hexdigest(),row['sha256'])

    def test_all_notice_items_text_pointers_parents(self):
        original={p:(n,parent) for p,n,parent in source_items(self.source)}
        actual={r['source_pointer']:r for r in self.rows.values() if r['ordinal'] is not None}
        self.assertEqual(set(original),set(actual))
        for pointer,(raw,parent) in original.items():
            row=actual[pointer]
            expected='\n'.join(''.join(leaves(block)) for block in raw['content'] if block['type'] not in ('bulletList','orderedList'))
            self.assertEqual(row['original_text'],expected,pointer)
            self.assertEqual(row['parent'],actual[parent]['id'] if parent else None,pointer)
            for b in row['original_blocks']:
                self.assertEqual(b['text'],''.join(leaves(resolve(self.source,b['pointer']))))

    def test_headings_context_preserved(self):
        source=self.source['data']['content']['content']
        headings=[(i,n) for i,n in enumerate(source) if n['type']=='heading']
        self.assertEqual(len(headings),len(self.data['source_sections']))
        for r in self.data['source_sections']+self.data['source_context']:
            self.assertEqual(r['raw_value'],resolve(self.source,r['pointer']))
        context_pointers={r['pointer'] for r in self.data['source_context']}
        expected={f'/data/content/content/{i}' for i,n in enumerate(source) if n['type'] not in ('heading','bulletList')}
        self.assertEqual(context_pointers,expected)

    def test_existing_ids_and_prior_fields_retained(self):
        self.assertEqual(set(self.rows),{r['id'] for r in self.old['entries']})
        for old in self.old['entries']:self.assertEqual(self.rows[old['id']]['legacy_index'],old)
        self.assertTrue(all(r['client_status']=='UNVERIFIED' for r in self.rows.values()))

    def test_database_json_same(self):
        with sqlite3.connect((ROOT/'db/poe2_1_0_0_reference.sqlite').as_uri()+'?mode=ro',uri=True) as db:
            rows={k:json.loads(v) for k,v in db.execute('select id,payload_json from notice_changes')}
        self.assertEqual(rows,self.rows)

    def test_regeneration_same(self):
        self.assertEqual(builder.build(),self.data)

    def test_source_effect_search_expected_from_original(self):
        phrase='maximum Glory'
        expected={r['id'] for r in self.rows.values() if phrase.casefold() in '\n'.join(''.join(leaves(resolve(self.source,b['pointer']))) for b in r['original_blocks']).casefold()}
        result=lookup.search(phrase,limit=2500)
        self.assertEqual({r['id'] for r in result['rows']},expected)
        self.assertTrue(expected)

    def test_exact_id_and_source_pointer(self):
        for q in ('tactician:1',self.rows['tactician:1']['source_pointer']):
            result=lookup.search(q)
            self.assertEqual(result['total'],1);self.assertEqual(result['rows'][0]['id'],'tactician:1')
            self.assertTrue(any(e['mode']=='exact' for e in result['rows'][0]['match_evidence']))

    def test_additional_quality_scope_and_changed_effect(self):
        row=lookup.search('gemling-legionnaire:2')['rows'][0]
        self.assertIn('additional Quality',row['parent_context'][0]['original_text'])
        self.assertIn('20 quality',row['parent_context'][0]['original_text'])
        self.assertIn('6% increased Attack Speed per Active Totem',row['original_text'])
        self.assertIn('50% increased Totem Life',row['original_text'])
        self.assertEqual(row['metrics'],[])
        self.assertTrue(row['legacy_index']['metrics'])

    def test_parent_limit_preserves_all_child_conditions(self):
        parent=next(r for r in self.rows.values() if r['original_text']=='Rebalanced Unique item: The Adorned.')
        result=lookup.search(parent['id'],limit=1)
        children={r['id'] for r in self.rows.values() if parent['id'] in r['ancestor_ids']}
        self.assertEqual({r['id'] for r in result['rows'][0]['nested_items']},children)
        text=lookup.markdown(result)
        self.assertIn('Corrupted Magic Jewels',text);self.assertIn('Corrupted Rare Jewels',text)

    def test_rename_keeps_ids_and_source_conflicts(self):
        r=self.rows['crossbow-skill-changes:10']
        self.assertEqual(r['source_name_change']['previous_name'],'Galvanic Shards')
        self.assertEqual(r['source_name_change']['announced_name'],'Shockburst Shards')
        self.assertFalse(r['source_name_change']['apply_to_historical_records'])
        self.assertTrue(r['source_issues'])
        self.assertEqual(self.rows['unique-items:214']['source_name_change']['previous_name'],'The Dancing Mirage')
        self.assertEqual(self.rows['updated-patch-notes:6']['source_name_change']['status'],'same_name_in_source_unresolved')

    def test_crosswalk_not_promoted(self):
        with (ROOT/'docs/0.5.5-to-1.0.0-crosswalk.csv').open(encoding='utf-8-sig',newline='') as f:old=list(csv.DictReader(f))
        self.assertEqual(sum(len(r['historical_candidates']) for r in self.rows.values()),len(old))
        for r in self.rows.values():
            for c in r['historical_candidates']:self.assertIn('not_1_0_identity',c['scope'])

    def test_filter_and_display_states(self):
        self.assertEqual(lookup.search('tactician:1',section='support-gem-changes')['search_status'],'filtered_out')
        self.assertEqual(lookup.search('tactician:1',section='not-an-existing-section')['search_status'],'invalid_filter')
        self.assertEqual(lookup.search('NoSuchReleaseRecord987987')['search_status'],'not_found')
        r=lookup.search('Glory',limit=1)
        self.assertEqual(r['shown']+r['omitted'],r['total'])

    def test_html_embedded_source_data(self):
        page=(ROOT/'1.0.0 변경 목록.html').read_text(encoding='utf8')
        obj=json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>',page,re.S)[1])
        self.assertEqual(obj['rows'],self.data['entries'])
        self.assertNotIn('<script src=',page)


if __name__=='__main__':unittest.main(verbosity=2)
