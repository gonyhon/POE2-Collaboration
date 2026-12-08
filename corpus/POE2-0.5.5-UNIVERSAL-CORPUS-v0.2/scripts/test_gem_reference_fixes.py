import unittest
from gem_reference import Blocks, build_reference, field_of, multiplier_value, property_availability, ROOT, OUTPUT, load, render


class FixTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reference = build_reference()

    def test_all_reported_raw_occurrences_preserved(self):
        samples = load(OUTPUT / 'fix_audit_20260909/reproduction.json')
        fields = {'restriction': 'application_restrictions', 'attribute': 'requirements',
                  'multiplier': 'cost_multiplier', 'level': 'level_conditions'}
        for kind, occurrences in samples.items():
            for record in occurrences:
                popup = self.reference['popups'][record['variant_id']]
                self.assertTrue(any(b['text'] == record['text'] for b in popup['fields'][fields[kind]]), record)
                if kind == 'attribute':
                    self.assertTrue(popup['property_availability']['속성 요구'].startswith('text_available'))
                if kind == 'multiplier':
                    self.assertTrue(popup['property_availability']['비용 배율'].startswith('text_available'))
                if kind == 'level':
                    self.assertFalse(any(b['text'] == record['text'] for b in popup['fields']['tags']))
        # Render one actual occurrence of each kind, not only JSON extraction.
        for occurrences in samples.values():
            r = occurrences[0]
            group = next(g for g in self.reference['groups'] if r['variant_id'] in g['variant_ids'])
            self.assertIn(r['text'], render(group, self.reference))

    def test_multiplier_not_fixed_cost(self):
        block = {'classes': ['property'], 'text': '소모 배율: 150%'}
        self.assertEqual(field_of(block), 'cost_multiplier')
        self.assertEqual(multiplier_value(block['text'])['value_percent'], 150)
        self.assertTrue(property_availability([block])['비용'].startswith('absent'))
        self.assertEqual(multiplier_value('Cost Multiplier: (100—200)%')['range_percent'], [100, 200])
        self.assertEqual(multiplier_value('Cost Multiplier: unknown')['status'], 'extraction_interpretation_unsupported')
        self.assertTrue(property_availability([{'text': '보조 요구사항: 알 수 없는 값', 'classes': ['requirements']}])['속성 요구'].startswith('absent'))

    def test_bilingual_conditions_and_unknown_blocks(self):
        for text in ('이 스킬은 스킬이 장착되어 있는 젬의 레벨을 따릅니다.',
                     'This Skill will copy the Level of the Gem it is Socketed in'):
            self.assertEqual(field_of({'classes': ['hybridProperty'], 'text': text}), 'level_conditions')
        self.assertEqual(field_of({'classes': ['hybridProperty'], 'text': 'Unknown level rule'}), 'unclassified')
        self.assertEqual(field_of({'classes': ['property'], 'text': 'Not proven tags'}), 'unclassified')
        parser = Blocks()
        parser.feed('<div class="GemPopup"><div class="default fst-italic">You cannot have multiple Support Gems of the same Category socketed within one Skill.</div><div class="default fst-italic">Other guidance</div></div>')
        self.assertEqual([field_of(b) for b in parser.output()], ['application_restrictions', 'instructions'])

    def test_existing_identifiers_quality_and_sources_unchanged(self):
        old = load(OUTPUT / 'fix_audit_20260909/reference_before.json')
        self.assertEqual(old['groups'], self.reference['groups'])
        for vid, before in old['popups'].items():
            after = self.reference['popups'][vid]
            for key in ('source_path', 'source_url', 'source_sha256', 'locale', 'english_names'):
                self.assertEqual(before[key], after[key])
            for field in ('quality_general', 'quality_gemling', 'effects_conditions'):
                self.assertEqual([(b['text'], b['section']) for b in before['fields'][field]],
                                 [(b['text'], b['section']) for b in after['fields'][field]])


if __name__ == '__main__':
    unittest.main(verbosity=2)
