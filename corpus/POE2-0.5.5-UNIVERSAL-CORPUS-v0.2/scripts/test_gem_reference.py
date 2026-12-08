"""Coverage, raw-text reconstruction, variant and quality regression tests."""
import unittest
from gem_reference import ROOT, Blocks, build_reference, find, load, render, supplement


class ReferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reference = build_reference()

    def test_all_source_rows_and_popups_queryable(self):
        n = load(ROOT / 'derived/gems_normalized.json')
        for r in n['rows']:
            self.assertTrue(any(r['row_id'] in {x['row_id'] for x in g['source_rows']} for g in find(self.reference, r['row_id'])))
            self.assertTrue(find(self.reference, r['name']))
            self.assertTrue(find(self.reference, r['slug_key']))
        self.assertEqual(set(self.reference['popups']), {v['variant_id'] for v in n['variants']})

    def test_normalized_effects_preserved_in_raw_blocks(self):
        n = load(ROOT / 'derived/gems_normalized.json')
        selected = {'property', 'hybridProperty', 'requirements', 'secDescrText', 'explicitMod', 'qualityMod', 'secondaryQualityMod'}
        for line in n['lines']:
            if line['kind'] in selected:
                blocks = self.reference['popups'][line['variant_id']]['all_blocks']
                self.assertTrue(any(line['text'] in b['text'] for b in blocks), (line['variant_id'], line['line_index'], line['text']))

    def test_conditions_inline_and_quality(self):
        p = Blocks()
        p.feed('<div class="GemPopup"><div class="explicitMod">고유 적에게서 비롯되는<br>충격파의 명중 피해 <span>50%</span> 증폭</div><div class="qualityMod">10%</div><div class="secondaryQualityMod">20%</div></div>')
        self.assertEqual(p.output()[0]['text'], '고유 적에게서 비롯되는 충격파의 명중 피해 50% 증폭')
        g = find(self.reference, '뼈 박살')[0]
        v = self.reference['popups'][g['variant_ids'][0]]
        self.assertEqual(v['fields']['quality_general'][0]['text'], '공격 속도 (0—20)% 증가')
        self.assertEqual(v['fields']['quality_gemling'][0]['text'], '충격파 반경 (0—2)미터')
        self.assertTrue(any('고유 적에게서 비롯되는 충격파' in b['text'] for b in v['fields']['effects_conditions']))

    def test_variants_language_and_shared_hover(self):
        self.assertEqual(len(find(self.reference, 'Spark')[0]['variant_ids']), 2)
        sniper = find(self.reference, 'Skeletal Sniper')[0]
        self.assertEqual(len(sniper['source_rows']), 2)
        self.assertEqual(len(sniper['variant_ids']), 1)
        g = find(self.reference, "Styrn's Mountain")[0]
        self.assertEqual(len(find(self.reference, '스티른의 산')), 1)
        self.assertEqual({self.reference['popups'][vid]['locale'] for vid in g['variant_ids']}, {'ko', 'en'})
        self.assertFalse(g['compatibility']['current_verified'])

    def test_render_absence_and_baseline_separation(self):
        g = find(self.reference, 'Boneshatter')[0]
        default = render(g, self.reference)
        self.assertIn('범위', default)
        self.assertIn('수치 원문 자료 부재:', default)
        self.assertNotIn('## 0.5 baseline 보충', default)
        added = render(g, self.reference, baseline=supplement(g['slug']))
        self.assertIn('## 0.5 baseline 보충', added)
        self.assertIn('현재 값이나 최신 호환성으로 사용할 수 없음', added)


if __name__ == '__main__':
    unittest.main(verbosity=2)
