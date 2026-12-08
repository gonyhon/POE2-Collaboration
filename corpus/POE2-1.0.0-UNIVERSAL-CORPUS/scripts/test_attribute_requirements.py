import unittest
from gem_reference import attribute_status, requirement_types


class AttributeTests(unittest.TestCase):
    def block(self, text):
        return {'text': text, 'classes': ['requirements']}

    def test_negative(self):
        for text in ('요구 사항: 레벨 (1—90)', 'Requires: Level 65', '요구 사항: 한손 철퇴, 양손 철퇴', 'Requires: Unarmed'):
            self.assertTrue(attribute_status([self.block(text)]).startswith('absent'))
            self.assertNotIn('attribute', requirement_types(self.block(text)))

    def test_positive_and_unknown_values(self):
        for text in ('보조 요구사항: +5 지능', 'Support Requirements: +5 Str', '요구 사항: 레벨 65, (4—157) 힘'):
            self.assertTrue(attribute_status([self.block(text)]).startswith('text_available'))
        for text in ('요구 사항: 지능 알 수 없음', 'Requires: Level 65, Strength unknown'):
            self.assertEqual(attribute_status([self.block(text)]), 'extraction_interpretation_unsupported')

    def test_unclassified_and_irrelevant(self):
        b = self.block('보조 요구사항: 알 수 없는 값')
        self.assertEqual(requirement_types(b), ['unclassified'])
        self.assertTrue(attribute_status([b]).startswith('absent'))
        self.assertTrue(attribute_status([{'text': 'Requires Strength to deal damage', 'classes': ['secDescrText']}]).startswith('absent'))


if __name__ == '__main__':
    unittest.main(verbosity=2)
