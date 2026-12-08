"""출처 행 조회 전수 대조·CLI 본문·필터/연결 오류 집중 회귀."""
import copy
import io
import json
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch
import modifier_pages_lookup as m
import search_corpus

def fixture():
    # 실제 정규화 형태의 서로 다른 페이지/category를 갖는 최소 격리 자료.
    data={'sources':[],'pages':[],'rows':[],'relationships':[],'unresolved':[]}
    for i,(slug,cat,name) in enumerate([('A','normal','같은 이름'),('B','bonded','같은 이름'),('A','essence','다른 이름')]):
        sid=str(i);pid=sid+':view:0';rid=pid+':/'+cat+'/0';url='https://example.test/kr/'+slug
        loc=dict(source_id=sid,local_path=sid+'.html',view_index=0,json_pointer='/'+cat+'/0',character_start=1,character_end=9)
        raw={'Name':name,'str':'수치 +(20—29)%<br/>조건: A &amp; B','Level':'1','reqlvl':0}
        ident=m.p.identifiers(raw,cat,url)
        data['sources'].append(dict(source_id=sid,local_path=sid+'.html',request_url=url,final_url=url,collected_at='2026-09-01T00:00:00Z',version_status='version_unconfirmed'))
        data['pages'].append(dict(page_id=pid,source_id=sid,url=url,view_index=0,character_start=1,character_end=9,context={'baseitem':{'attr':[],'tags':None}},categories=[dict(category=cat,source_row_ids=[rid])]))
        data['rows'].append(dict(source_row_id=rid,page_id=pid,category=cat,ordinal=0,source=loc,raw_value=raw,identification=ident))
    # 세 번째 행을 정상 ID 없는 normal로 사용하여 불필요한 제작 관계를 만들지 않는다.
    data['pages'][2]['categories'][0]['category']='normal'
    r=data['rows'][2];r['category']='normal';r['source_row_id']='2:view:0:/normal/0';r['source']['json_pointer']='/normal/0'
    r['identification']=m.p.identifiers(r['raw_value'],'normal',data['pages'][2]['url']);data['pages'][2]['categories'][0]['source_row_ids']=[r['source_row_id']]
    return data

def cli(store,args):
    output=io.StringIO()
    with patch.object(m,'stored',return_value=store),patch.object(sys,'argv',['search_corpus.py',*args]),redirect_stdout(output):search_corpus.main()
    return output.getvalue()

class Stored(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.store=m.Store()
    def test_every_source_row_id_and_complete_payload(self):
        for original in self.store.data['rows']:
            result=self.store.search(original['source_row_id'],limit=1)
            self.assertEqual(result['search_status'],'linked',result['diagnostics'])
            self.assertEqual(result['total'],1)
            entry=result['results'][0]
            for key,value in original.items():self.assertEqual(entry[key],value)
            self.assertEqual(entry['source_record']['collected_at'],self.store.sources[original['source']['source_id']]['collected_at'])
            self.assertEqual(entry['version_status'],'version_unconfirmed')
        self.assertEqual(len(self.store.byid),len(self.store.data['rows']))
    def test_idless_name_effect_page_item_id(self):
        row=next(r for r in self.store.data['rows'] if r['identification']['status']=='field_absent' and r['raw_value'].get('Name') and r['raw_value'].get('str'))
        for term in [m.plain(row['raw_value']['Name']),m.plain(row['raw_value']['str']),row['source_row_id']]:
            result=self.store.search(term,limit=len(self.store.rows));self.assertIn(row['source_row_id'],[r['source_row_id'] for r in result['results']])
        mid=next(mid for mid,ids in self.store.data['indexes']['explicit_mod_id'].items() if len(ids)>1)
        result=self.store.search(mid,limit=len(self.store.rows));expected=self.store.data['indexes']['explicit_mod_id'][mid]
        self.assertTrue(set(expected)<={r['source_row_id'] for r in result['results']})
        entry=next(r for r in result['results'] if r['source_row_id'] in expected)
        self.assertEqual(entry['explicit_id_groups'],[g for g in self.store.data['id_groups'] if g['mod_id']==mid])
        self.assertIn('multiple_candidates',m.render(result))
        for url,ids in list(self.store.data['indexes']['crafting_item'].items())[:3]:
            self.assertEqual({r['source_row_id'] for r in self.store.search(url,limit=len(self.store.rows))['results']},set(ids))
        page=next(p for p in self.store.pages.values() if m.slug(p['url'])=='Body_Armours_dex')
        for term in [page['url'],m.slug(page['url'])]:
            result=self.store.search(term,limit=len(self.store.rows));self.assertTrue(result['results'])
            self.assertTrue(all(r['page_id']==page['page_id'] for r in result['results']))
    def test_category_and_relation_separation(self):
        for cat in ['essence','perfect_essence','corrupted','corruption_upgrade','socketable','bonded']:
            result=self.store.search('*',category=cat,limit=2);self.assertEqual(result['search_status'],'linked')
            self.assertTrue(all(r['category']==cat for r in result['results']))
        for kind in ['essence_item_class_mod','alloy_item_class_mod','item_link_category_expression']:
            rel=next(r for r in self.store.data['relationships'] if r['type']==kind)
            result=self.store.search(rel['source_row_id']);self.assertEqual(result['results'][0]['relationships'],[rel])
        for cat in ['socketable','bonded']:
            result=self.store.search('*',page='Body_Armours_dex',category=cat,limit=1)
            self.assertEqual(result['search_status'],'linked');self.assertEqual(result['results'][0]['effect_channel'],'bonded' if cat=='bonded' else 'ordinary')

class Isolated(unittest.TestCase):
    def test_status_matrix_cli_markdown_json_and_limit(self):
        normal=fixture();broken=copy.deepcopy(normal);broken['rows'][1]['source']['json_pointer']='/wrong/99'
        cases=[(normal,'같은 이름','A','normal','linked'),(normal,'0:view:0:/normal/0','B','bonded','filtered_out'),
               (normal,'같은 이름','A','bonded','filtered_out'),(broken,'1:view:0:/bonded/0','B','bonded','link_validation_failed'),
               (broken,'같은 이름','B','bonded','link_validation_failed'),(broken,'같은 이름','A','normal','linked'),
               (normal,'없는 검색어','A',None,'not_found'),(normal,'같은 이름','TYPO',None,'invalid_filter'),
               (normal,'같은 이름',None,'TYPO','invalid_filter'),(broken,'같은 이름',None,None,'linked_with_errors')]
        for data,term,page,cat,status in cases:
            store=m.Store(data);args=[term,'--modifiers','--korean-pages','--limit','1']
            if page:args+=['--page',page]
            if cat:args+=['--category',cat]
            with self.subTest(term=term,page=page,category=cat):
                result=json.loads(cli(store,args+['--json']));markdown=cli(store,args)
                self.assertEqual(result['search_status'],status);self.assertIn(m.LABELS[status],markdown)
                self.assertEqual(result['diagnostics_omitted'],0)
                if 'errors' in status or status=='link_validation_failed':
                    self.assertTrue(result['diagnostics']);self.assertIn('연결 오류',markdown)
        result=m.Store(normal).search('같은 이름',limit=1)
        self.assertEqual((result['total'],result['returned'],result['omitted']),(2,1,1))
    def test_missing_membership_and_missing_body(self):
        data=fixture();rid=data['rows'][0]['source_row_id'];data['rows'].pop(0)
        result=m.Store(data).search(rid);self.assertEqual(result['search_status'],'link_validation_failed')
        data=fixture();data['pages'][0]['categories'][0]['source_row_ids']=[]
        self.assertEqual(m.Store(data).search(rid)['search_status'],'link_validation_failed')
        for field in ['final_url','collected_at']:
            data=fixture();del data['sources'][0][field];result=m.Store(data).search(rid)
            self.assertEqual(result['search_status'],'link_validation_failed');self.assertIn('연결 오류',m.render(result))
    def test_corrupted_relationship_and_duplicate_row_fail_closed(self):
        data=fixture();rid=data['rows'][0]['source_row_id']
        data['rows'].append(copy.deepcopy(data['rows'][0]))
        result=m.Store(data).search(rid,limit=1)
        self.assertEqual(result['search_status'],'link_validation_failed');self.assertFalse(result['results'])
        data=fixture();data['relationships']=[{'source_row_id':rid,'type':'fabricated','item_urls':['https://example.test/Fake']}]
        result=m.Store(data).search(rid);self.assertEqual(result['search_status'],'link_validation_failed')
        self.assertTrue(result['diagnostics'])
    def test_markdown_special_html_signs_and_empty_values(self):
        value='<span>+(20<span>—</span>29)</span>%<br/>조건: &lt;5 &amp; A **x** [y] `z`'
        self.assertEqual(m.plain(value),'+(20—29)%\n조건: <5 & A **x** [y] `z`')
        safe=m.escape(m.plain(value));self.assertIn('20—29',safe);self.assertIn('&lt;5 &amp;',safe);self.assertIn('\\*\\*x',safe)
        data=fixture();row=data['rows'][0];row['raw_value']={'Name':'','str':value,'reqlvl':0};row['identification']=m.p.identifiers(row['raw_value'],'normal',data['pages'][0]['url'])
        result=m.Store(data).search(row['source_row_id']);markdown=m.render(result)
        self.assertEqual(result['results'][0]['display']['name'],'');self.assertIn('빈 문자열',markdown)
        self.assertIn('표기 없음 (0으로 해석하지 않음)',markdown);self.assertIn('"reqlvl": 0',markdown)
        self.assertIn('version_unconfirmed',markdown);self.assertIn('효과 동일성 미확정',markdown)
    def test_cli_rejects_ambiguous_option_combinations(self):
        for args in [['x','--korean-pages'],['x','--modifiers','--page','A'],['x','--modifiers','--korean-pages','--baseline'],['x','--modifiers','--korean-pages','--domain','item']]:
            with patch.object(sys,'argv',['search_corpus.py',*args]),self.assertRaises(SystemExit) as exc:search_corpus.main()
            self.assertEqual(exc.exception.code,2)

if __name__=='__main__':unittest.main(verbosity=2)
