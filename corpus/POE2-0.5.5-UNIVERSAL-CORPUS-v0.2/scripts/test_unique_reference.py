"""고유 원문 경계·표현 변형·조건과 기존 보충 분리 회귀."""
import json
from pathlib import Path
import tempfile
import unittest
from copy import deepcopy
from unittest.mock import patch
import unique_reference as u

class UniqueTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.ref=u.build_reference()
    def test_every_raw_row_block_and_order(self):
        ref=self.ref
        self.assertTrue(all(r['text_coverage_equal'] for r in ref['rows']))
        linked=[v for g in ref['groups'] for v in g['source_row_ids']]
        self.assertEqual(sorted(linked),sorted(r['row_id'] for r in ref['rows']))
        for row in ref['rows']:
            v=ref['variants'][row['row_id']]
            self.assertEqual(v['ordered_blocks'],row['blocks'])
            self.assertEqual(sorted(b['order'] for bs in v['fields'].values() for b in bs),list(range(len(row['blocks']))))
            self.assertEqual(v['fields']['implicit'],[b for b in row['blocks'] if b['field']=='implicit'])
            self.assertEqual(v['fields']['explicit'],[b for b in row['blocks'] if b['field']=='explicit'])
            self.assertTrue(u.find(ref,row['row_id']))
        self.assertTrue(all(c['rows']==c['declared_count'] for c in ref['counts']['cards']))
    def test_cultivated_not_discarded_or_merged(self):
        for v in self.ref['variants'].values():
            if v['representation']!='cultivated_listing':continue
            self.assertTrue(v['related_standard_rows'])
            for rid in v['related_standard_rows']:
                other=self.ref['variants'][rid]
                self.assertEqual(other['page_url'],v['page_url']);self.assertEqual(other['hover_url'],v['hover_url'])
                self.assertNotEqual(other['variant_id'],v['variant_id'])
            self.assertTrue(v['fields']['cultivated_options'])
            self.assertEqual(v['field_status']['base'],'not_stated')
        g=u.find(self.ref,"Greed's Embrace")[0]
        self.assertTrue(any('포위' in b['text'] for vid in g['variant_ids'] for b in self.ref['variants'][vid]['fields']['cultivated_options']))
    def test_requirements_fraction_absence_and_unsupported(self):
        self.assertEqual(u.requirements('요구 사항: 레벨 33 , 40.5 민첩')['attributes'],{'민첩':40.5})
        self.assertEqual(u.requirements('요구 사항: 레벨 39 , 52.5 민첩 , 52.5 지능')['attributes'],{'민첩':52.5,'지능':52.5})
        self.assertEqual(u.requirements('요구 사항: 레벨 1')['attribute_status'],'not_stated')
        self.assertIsNone(u.requirements('')['level'])
        self.assertEqual(u.requirements('요구 사항: 힘 ???')['status'],'extraction_unsupported')
        self.assertEqual(u.requirements('요구 사항: (10—20) 힘')['attributes'],{})
    def test_names_base_range_and_conditions(self):
        g=u.find(self.ref,'브린핸드의 징표')[0];v=self.ref['variants'][g['variant_ids'][0]]
        self.assertEqual(v['fields']['name'][0]['text'],'브린핸드의 징표')
        self.assertEqual(v['fields']['base'][0]['text'],'목재 곤봉')
        self.assertEqual(v['fields']['explicit'][0]['range_tokens'],['(10 — 14)','(16 — 20)'])
        self.assertEqual(v['field_status']['base_stats'],'not_stated')
        self.assertEqual(u.find(self.ref,"Brynhand's Mark")[0]['group_id'],g['group_id'])
    def test_same_name_other_url_and_unknown_field(self):
        row=lambda href,body:f'<div class="col"><a href="{href}" data-hover="Poe_Data_UniqueItems_hover/{href}"><span class="uniqueName">같은 이름</span><span class="uniqueTypeLine">베이스</span></a>{body}</div>'
        html='<h5></h5><div><h5>Weapon 고유 /2</h5>'+row('A','<div class="implicitMod">조건 A<br>10%</div><div class="explicitMod">조건 B 20%</div>')+row('B','<div class="unknownClass">미지원 조건</div>')+'</div>'
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);p=root/u.SOURCE;p.parent.mkdir(parents=True);p.write_text(html,encoding='utf-8')
            u.save(root/'snapshot_manifest.json',{'snapshot_target':'unknown','records':[{'path':u.SOURCE,'url':'https://poe2db.tw/kr/Unique_item','sha256':u.sha(p.read_bytes()),'fetched_at':'test'}]})
            u.save(root/u.BASELINE,{'items':[],'version':'0.5'})
            with patch.object(u,'ROOT',root):ref=u.build_reference()
        self.assertEqual(len(ref['groups']),2)
        self.assertEqual(len(u.find(ref,'같은 이름')),2)
        self.assertEqual(ref['variants']['weapon:1']['field_status']['unclassified'],'extraction_unsupported')
        self.assertTrue(all(r['text_coverage_equal'] for r in ref['rows']))
    def test_baseline_is_explicit_and_same_name_records_preserved(self):
        value=json.loads(u.query('Grand Spectrum',json_output=True))
        self.assertNotIn('baseline_0_5',value)
        supplemented=json.loads(u.query('Grand Spectrum',json_output=True,baseline=True))
        expected=[r for r in u.load(u.ROOT/u.BASELINE)['items'] if r['name']=='Grand Spectrum']
        self.assertEqual([r['value'] for r in supplemented['baseline_0_5']['records']],expected)
        self.assertEqual(value['results'],supplemented['results'])
        self.assertEqual(supplemented['baseline_0_5']['status'],'link_unconfirmed')
    def test_isolated_omission_and_mixing_fail_validation(self):
        from validate_unique_reference import check
        self.assertEqual(check(self.ref),[])
        bad=deepcopy(self.ref)
        first=next(v for v in bad['variants'].values() if v['fields']['explicit'])
        first['fields']['implicit'].append(first['fields']['explicit'].pop())
        self.assertTrue(check(bad))
        bad=deepcopy(self.ref);bad['rows'].pop()
        self.assertTrue(check(bad))
        bad=deepcopy(self.ref);bad['rows'][0]['blocks'][0]['text']='조건을 의도적으로 누락'
        self.assertTrue(check(bad))

if __name__=='__main__':unittest.main(verbosity=2)
