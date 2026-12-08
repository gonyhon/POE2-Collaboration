"""원본 관계에서 수량을 재산출하고 조회 상태 보존을 검사한다."""
import json
import unittest
from gem_reference import ROOT, load, query
from supported_by_lookup import lookup, stored, relation_view, render

class LookupTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ref=load(ROOT/'derived/gem_reference/reference.json')
        cls.store=stored()
    def forward(self,name,**kwargs): return lookup(self.ref,name,'forward',store=self.store,**kwargs)
    def reverse(self,name,**kwargs): return lookup(self.ref,name,'reverse',store=self.store,**kwargs)
    def test_spark_variants_and_languages(self):
        en=self.forward('Spark',relation_limit=1);ko=self.forward('전기불꽃',relation_limit=1)
        self.assertEqual(en['pages'],ko['pages'])
        sections=en['pages'][0]['sections']
        ids={s['assigned_variant']['identity']['Id'] for s in sections}
        self.assertIn('Spark',ids);self.assertIn('UniqueEarthboundTriggeredSpark',ids)
        for s in sections:
            raw=self.store.by_section[(en['pages'][0]['page_url'],s['container_id'])]
            self.assertEqual(s['total_relations'],len(raw))
            self.assertEqual(s['displayed_relations'],1)
            self.assertEqual(s['omitted_relations'],len(raw)-1)
            self.assertEqual(s['relations'][0]['corpus_skill_link']['status'],'page_candidate')
        selected=self.forward('Spark',skill_id='UniqueEarthboundTriggeredSpark')
        self.assertEqual(len(selected['pages'][0]['sections']),1)
    def test_meta_self_not_triggered_skills(self):
        d=self.forward('Cast on Critical',relation_limit=10000)
        rows=[r for s in d['pages'][0]['sections'] for r in s['relations']]
        self.assertTrue(rows)
        self.assertEqual({r['variant']['identity']['Id'] for r in rows},{'CastOnCriticalStrike'})
        self.assertEqual(d['total_relations'],sum(len(v) for (u,_),v in self.store.by_section.items() if u.endswith('/Cast_on_Critical')))
    def test_lineage_forward_reverse_original_states(self):
        f=self.forward('Raise Shield',support="Styrn's Mountain",relation_limit=10000)
        rows=[r for p in f['pages'] for s in p['sections'] for r in s['relations']]
        self.assertTrue(rows)
        rev=self.reverse('스티른의 산',relation_limit=10000)
        index={r['relation_id']:r for r in rev['relations']}
        for r in rows: self.assertEqual(index[r['relation_id']],r)
        en=self.reverse("Styrn's Mountain",relation_limit=10000)
        self.assertEqual(en['relations'],rev['relations'])
    def test_firebolt_never_assigned(self):
        d=self.forward('Firebolt',relation_limit=10000)
        expected=[r for r in self.store.relations if r['page_url'].endswith('/Firebolt')]
        self.assertTrue(expected);self.assertEqual(d['total_relations'],len(expected))
        for s in d['pages'][0]['sections']:
            self.assertIsNone(s['assigned_variant'])
            self.assertEqual(s['variant_linkage'],'unresolved')
            for r in s['relations']: self.assertIsNone(r['assigned_variant'])
        # 역방향 길이 제한에서 미확정 관계가 생략돼도 총 미확정 수를 숨기지 않는다.
        rev=self.reverse(expected[0]['support']['name'],relation_limit=1)
        self.assertGreater(rev['unresolved_variant_relations'],0)
        self.assertIn('변형 연결 미확정',render(rev))
    def test_unleash_absent_and_follow_up(self):
        filtered=self.forward('Unleash',skill_id='UnleashSupport')
        self.assertEqual(filtered['total_relations'],0)
        self.assertIn('필터에 해당하는 저장 관측 관계 0개',render(filtered))
        for d in (self.forward('Unleash'),self.reverse('Unleash')):
            p=next(p for p in d['pages'] if p['page_url'].endswith('/Unleash'))
            absent=[v for v in p['variants'] if v['variant']['identity'].get('Id')=='UnleashSupport']
            self.assertEqual(absent[0]['list_status'],'list_absent')
            self.assertTrue(p['follow_up_sources'])
            self.assertEqual(p['follow_up_sources'][0]['status'],'not_imported')
            self.assertIn('장착 불가나 관련 정보 전체 부재',render(d))
        self.assertFalse(any((r['variant'] or {}).get('identity',{}).get('Id')=='UnleashSupport' for r in self.store.relations))
    def test_absence_and_invalid_candidate_are_not_incompatible(self):
        d=self.forward('Spark',support='존재하지 않는 보조젬 식별자')
        self.assertEqual(d['total_relations'],0)
        self.assertEqual(d['query_status'],'page_or_support_candidate_unresolved')
        # 실재하지만 이 목록에 없는 보조젬을 저장 집합 차이로 선정한다.
        observed={r['support']['url'] for (u,_),rs in self.store.by_section.items() if u.endswith('/Spark') for r in rs}
        missing=next(u for u in self.store.reverse if u not in observed)
        d=self.forward('Spark',support=self.store.support_names[missing])
        self.assertEqual(d['query_status'],'not_observed_with_unconfirmed_linkage')
        self.assertIn('목록에서 관측되지 않음',render(d))
        self.assertEqual(d['collection_coverage']['corpus_link_status'],'unconfirmed')
    def test_every_relation_preserves_original_fields(self):
        for raw in self.store.relations:
            view=relation_view(raw)
            for key,value in raw.items(): self.assertEqual(view[key],value)
            self.assertEqual(view['corpus_skill_link']['status'],'page_candidate')
        self.assertEqual(sum(map(len,self.store.reverse.values())),len(self.store.relations))
    def test_json_opt_in_and_baseline_separate(self):
        value=json.loads(query('Spark',json_output=True,supported_by='forward',relation_limit=1))
        d=value['supported_by_snapshot'];r=d['pages'][0]['sections'][0]['relations'][0]
        for k in ['corpus_link','variant_linkage','collected_at','version','equip_verification','effect_verification','source_path','page_url']:
            self.assertIn(k,r)
        self.assertNotIn('baseline_0_5',value)
        supplement=json.loads(query('Spark',json_output=True,baseline=True,supported_by='forward',relation_limit=1))
        self.assertEqual(supplement['supported_by_snapshot'],d)
        self.assertIn('baseline_0_5',supplement)
        plain=json.loads(query('Spark',json_output=True))
        self.assertNotIn('supported_by_snapshot',plain)
        self.assertTrue(plain['results'][0]['popups'])

if __name__=='__main__': unittest.main(verbosity=2)
