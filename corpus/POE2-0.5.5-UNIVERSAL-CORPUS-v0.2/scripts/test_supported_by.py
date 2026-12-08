import unittest
from unittest.mock import patch
from tempfile import TemporaryDirectory
from pathlib import Path
from urllib.error import HTTPError
from io import BytesIO
import collect_supported_by as collector
from collect_supported_by import parse, OUT, ROOT, load, sha

def variant(id):
    return f'<div id="tab_{id}" class="tab-pane"><table><tr><td>Id</td><td>{id}</td></tr><tr><td>ActiveSkillsCode</td><td>code_{id}</td></tr></table></div>'
def row(name='Support'):
    return f'<div class="col"><a href="/us/{name}" data-hover="https://cdn/Poe_Data_GemEffects_hover/{name}"><img></a><a href="/us/{name}" data-hover="https://cdn/Poe_Data_GemEffects_hover/{name}">{name}</a><div>Original condition</div></div>'
def section(id='SupportedBy',count=1,body=None):
    return f'<div id="{id}" class="tab-pane"><div class="card"><h5>Supported By /{count}</h5>{row() if body is None else body}</div></div>'

class ParserTests(unittest.TestCase):
    def test_duplicate_anchors_and_recommendations(self):
        html=variant('A')+section()+'<div class="card"><h5>Recommended Support Gems /1</h5>'+row('RecommendedOnly')+'</div>'
        p=parse(html,'https://poe2db.tw/us/Test')
        self.assertEqual(len(p['sections'][0]['entries']),1)
        self.assertEqual(p['sections'][0]['entries'][0]['anchor_count'],2)
        self.assertEqual(len(p['recommended_support_gems']),1)
        self.assertNotIn('RecommendedOnly',str(p['sections']))
    def test_same_name_variants_separate(self):
        p=parse(variant('A')+section()+variant('B')+section('SupportedBy_second'),'https://poe2db.tw/us/Same')
        self.assertEqual([s['variant']['identity']['Id'] for s in p['sections']],['A','B'])
        self.assertEqual(len(p['sections']),2)
    def test_empty_absent_malformed(self):
        self.assertEqual(parse(variant('A'),'x')['status'],'list_absent')
        self.assertEqual(parse(variant('A')+section(count=0,body=''),'x')['sections'][0]['status'],'explicit_empty')
        self.assertEqual(parse(variant('A')+section(count=2),'x')['status'],'parse_failure')
        self.assertEqual(parse(variant('A')+section(body='<div class="col">unparsed</div>'),'x')['status'],'parse_failure')
    def test_unresolved_variant(self):
        self.assertEqual(parse(section(),'x')['sections'][0]['variant_linkage'],'unresolved')
        p=parse(variant('A')+'<div class="tab-pane" id="unrelated"></div>'+section(),'x')
        self.assertEqual(p['sections'][0]['variant_linkage'],'unresolved')
    def test_success_cache_and_corruption(self):
        class Response:
            status=200; url='https://poe2db.tw/us/Final'; headers={'Content-Type':'text/html'}
            def __enter__(self): return self
            def __exit__(self,*args): pass
            def read(self): return b'<html>retained</html>'
        with TemporaryDirectory(dir=OUT) as temp, patch.object(collector,'OUT',Path(temp)), patch.object(collector,'urlopen',return_value=Response()) as network:
            page={'requested_url':'https://poe2db.tw/us/Requested'}
            m,_=collector.fetch(page,0); again,_=collector.fetch(page,0)
            self.assertEqual(network.call_count,1)
            self.assertEqual(m,again)
            self.assertEqual(m['final_url'],Response.url)
            (ROOT/m['local_path']).write_bytes(b'corrupted')
            collector.fetch(page,0)
            self.assertEqual(network.call_count,2)
    def test_http_failure_is_preserved_not_empty(self):
        failure=HTTPError('https://poe2db.tw/us/Test',503,'unavailable',{},BytesIO(b'upstream failure'))
        with TemporaryDirectory(dir=OUT) as temp, patch.object(collector,'OUT',Path(temp)), patch.object(collector,'urlopen',side_effect=failure):
            m,html=collector.fetch({'requested_url':'https://poe2db.tw/us/Test'},0)
            self.assertEqual(m['response_status'],503)
            self.assertEqual(html,'upstream failure')
            self.assertEqual((ROOT/m['local_path']).read_bytes(),b'upstream failure')
    def test_pilot_raw_replay(self):
        manifest=load(OUT/'pilot_manifest.json')
        for page in manifest['pages']:
            raw=(ROOT/page['response']['local_path']).read_bytes()
            self.assertEqual(sha(raw),page['response']['sha256'])
            p=parse(raw.decode('utf8'),page['response']['final_url'])
            self.assertEqual(p['sections'],page['sections'])
            for s in p['sections']:
                self.assertFalse(s['errors'])
                self.assertEqual(s['declared_count'],len(s['entries']))
        spark=next(p for p in manifest['pages'] if p['slug']=='Spark')
        ids=[s['variant']['identity']['Id'] for s in spark['sections']]
        self.assertEqual(len(ids),len(set(ids)))
        self.assertIn('UniqueEarthboundTriggeredSpark',ids)
        shield=next(p for p in manifest['pages'] if p['slug']=='Raise_Shield')
        self.assertTrue(any(e['support']['url'].endswith('/Styrns_Mountain') for s in shield['sections'] for e in s['entries']))
        meta=next(p for p in manifest['pages'] if p['slug']=='Cast_on_Critical')
        self.assertTrue(meta['sections'])
        self.assertTrue(meta['recommended_support_gems'])
        lineage=next(p for p in manifest['pages'] if p['slug']=='Styrns_Mountain')
        self.assertEqual(lineage['status'],'list_absent')

if __name__=='__main__': unittest.main()
