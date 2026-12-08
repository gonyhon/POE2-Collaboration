"""수집기 상태·재사용·재개 검사. 테스트 중 웹 요청 없음."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import collect_modifier_pages as c

class CollectionTests(unittest.TestCase):
    def test_candidate_urls_from_saved_links(self):
        data,urls,source=c.candidate_input()
        self.assertEqual(len(urls),len(set(urls)))
        self.assertTrue(all(u.startswith('https://poe2db.tw/kr/') for u in urls))
        self.assertEqual(source['url'],'https://poe2db.tw/kr/Modifiers')
    def test_http_success_not_data_success(self):
        url='https://poe2db.tw/kr/Rings'
        self.assertEqual(c.inspect_page(b'<html>Denied</html>',403,url)['candidate_status'],'access_failure')
        self.assertEqual(c.inspect_page(b'<html>Login</html>',200,url)['candidate_status'],'response_anomaly')
        body=b'<title>PoE2DB</title><script>const x=`new ModsView({});`;</script>'
        self.assertEqual(c.inspect_page(body,200,url)['data_status'],'parsing_unsupported')
    def test_reuse_and_resume_without_requests(self):
        data,_,source=c.candidate_input();url='https://poe2db.tw/kr/Rings'
        origin=next(r for r in c.pilot.read(c.pilot.INPUT/'manifest.json') if r['url']==url)
        with tempfile.TemporaryDirectory() as tmp,patch.object(c,'candidate_input',return_value=(data,[url],source)),patch('urllib.request.OpenerDirector.open',side_effect=AssertionError('웹 요청 금지')):
            out=Path(tmp)
            self.assertEqual(c.collect(out,max_pages=0)['unprocessed'],1)
            self.assertEqual(c.collect(out)['unprocessed'],0)
            before=(out/'manifest.json').read_bytes()
            c.collect(out)
            self.assertEqual(before,(out/'manifest.json').read_bytes())
            row=c.pilot.read(out/'manifest.json')['records'][0]
            self.assertEqual(row['collected_at'],origin['collected_at']);self.assertEqual(row['sha256'],origin['sha256'])
    def test_outside_redirect_is_not_followed(self):
        url='https://poe2db.tw/kr/Rings';handler=c.RestrictedRedirect([url])
        req=c.urllib.request.Request(url)
        self.assertIsNone(handler.redirect_request(req,None,302,'Found',{},'https://cdn.poe2db.tw/anything'))

if __name__=='__main__':unittest.main(verbosity=2)
