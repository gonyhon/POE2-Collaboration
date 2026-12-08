import unittest
from collect_unique_details import parse, PROBE, load, ROOT
class ProbeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages={r['requested_url']:parse((ROOT/r['path']).read_text(encoding='utf-8'),r['requested_url']) for r in load(PROBE/'manifest.json')['records'] if r['response_status']==200}
    def test_grand(self):
        for lang in ['us','kr']:
            p=self.pages[f'https://poe2db.tw/{lang}/Grand_Spectrum']
            self.assertEqual(len([x for x in p['popups'] if x['role']=='unique_display']),3)
    def test_cultivated(self):
        p=self.pages['https://poe2db.tw/us/Greeds_Embrace']
        self.assertTrue(p['cultivated_rows']);self.assertTrue(any(f['field']=='mutatedMod' for r in p['cultivated_rows'] for f in r['fields']))
    def test_flask_example(self):
        p=self.pages['https://poe2db.tw/us/Melting_Maelstrom'];v=p['embedded_item_examples'][0]['value']
        self.assertEqual(v['ilvl'],79);self.assertIn('310',p['popups'][0]['text']);self.assertIn('9.80',str(v))
    def test_base_and_unique(self):
        self.assertEqual(self.pages['https://poe2db.tw/us/Wooden_Club']['popups'][0]['role'],'base_display')
        p=self.pages['https://poe2db.tw/us/Brynhands_Mark']['popups'][0]
        self.assertIn('1.16',p['text']);self.assertIn('(16-20)',p['text']);self.assertEqual(p['role'],'unique_display')
    def test_unparseable_example(self):
        p=parse('<div class="newItemPopup UniquePopup"></div><pre>{bad json}</pre>','u')
        self.assertEqual(p['status'],'parse_failure');self.assertEqual(len(p['errors']),1)
    def test_same_name_distinct_roles(self):
        p=parse('<div class="newItemPopup UniquePopup"><div class="itemName">Same</div></div><div class="newItemPopup notablePopup"><div class="itemName">Same</div></div>','u')
        self.assertEqual(len(p['popups']),2);self.assertEqual(p['popups'][1]['role'],'related_notable_popup')
        self.assertNotEqual(p['popups'][0]['source_representation_id'],p['popups'][1]['source_representation_id'])
    def test_failure(self):
        self.assertEqual(parse('<html>Access denied</html>','u')['status'],'parse_failure')
    def test_conditions_and_separation(self):
        p=parse('<div class="newItemPopup UniquePopup"><div class="implicitMod">+5 Life</div><div class="explicitMod">10% while moving</div></div>','u')
        self.assertEqual([f['field'] for f in p['popups'][0]['fields']],['implicitMod','explicitMod']);self.assertIn('while moving',p['popups'][0]['fields'][1]['text'])
    def test_mutation_comparison_not_item(self):
        p=parse('<table><tr><td><a data-hover="Poe_Data_UniqueItems_hover/1">Item</a><div class="mutatedMod">10 while moving</div></td></tr><tr><td><div class="mutatedMod">comparison</div></td></tr></table>','u')
        self.assertEqual(len(p['cultivated_rows']),1)
        self.assertEqual(len(p['mutation_comparison_rows']),1)
        self.assertIn('while moving',p['cultivated_rows'][0]['text'])


from unittest.mock import patch
from types import SimpleNamespace
from tempfile import TemporaryDirectory
from pathlib import Path
from io import BytesIO
from urllib.error import HTTPError
import collect_unique_details as mod
class CollectorTests(unittest.TestCase):
    def test_denial_stops_without_retry(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp);out=root/'collection';probe=root/'probe'
            mod.save(probe/'collection_candidates.json',{'pages':[{'page_url':f'https://example.test/{i}'} for i in range(4)]})
            mod.save(probe/'manifest.json',{'records':[]})
            args=SimpleNamespace(delay=1,retries=2,retry_failed=False,limit=None)
            with patch.multiple(mod,ROOT=root,OUT=out,PROBE=probe),patch.object(mod,'guard',return_value={}),patch.object(mod.time,'sleep'),patch.object(mod,'urlopen',side_effect=lambda req,**kw: (_ for _ in ()).throw(HTTPError(req.full_url,403,'denied',{},BytesIO(b'denied')))) as request:
                mod.collect(args)
                m=mod.load(out/'manifest.json');self.assertEqual(request.call_count,3)
                self.assertEqual(len(m['records']),3);self.assertTrue(all(len(r['attempts'])==1 for r in m['records']))
                self.assertIn('stop_reason',m['runs'][0])
    def test_success_cache_and_redirect(self):
        class Response:
            status=200;url='https://example.test/final';headers={}
            def read(self):return b'<html>saved</html>'
            def __enter__(self):return self
            def __exit__(self,*args):pass
        with TemporaryDirectory() as tmp:
            root=Path(tmp);out=root/'collection';probe=root/'probe'
            mod.save(probe/'collection_candidates.json',{'pages':[{'page_url':f'https://example.test/{i}'} for i in range(2)]})
            mod.save(probe/'manifest.json',{'records':[]})
            args=SimpleNamespace(delay=1,retries=1,retry_failed=False,limit=None)
            with patch.multiple(mod,ROOT=root,OUT=out,PROBE=probe),patch.object(mod,'guard',return_value={}),patch.object(mod.time,'sleep'),patch.object(mod,'urlopen',return_value=Response()) as request:
                mod.collect(args);first=mod.load(out/'manifest.json')['records'];mod.collect(args)
                self.assertEqual(request.call_count,2);self.assertEqual(first,mod.load(out/'manifest.json')['records'])
                self.assertEqual(len({r['requested_url'] for r in first}),2);self.assertEqual(len({r['final_url'] for r in first}),1)
if __name__=='__main__':unittest.main()
