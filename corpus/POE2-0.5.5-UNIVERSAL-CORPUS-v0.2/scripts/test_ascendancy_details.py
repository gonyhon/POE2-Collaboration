"""ID/hash 대응, 출처 연결, 오류 페이지 및 무요청 재개 집중 회귀."""
import copy
import hashlib
import json
import tempfile
import unittest
from unittest.mock import patch
import collect_ascendancy_details as c
import verify_ascendancy_details as v

class DetailsTests(unittest.TestCase):
    def fixture(self,identifier='A',skill='2',duplicate=False):
        data={'nodes':{'1':{'id':'A','skill':1,'name':'하나'},'2':{'id':'B','skill':2,'name':'둘'}},'skillOverrides':{}}
        if duplicate:data['skillOverrides']['1']={'id':'A','skill':1,'name':'대체'}
        records={area:[dict(pointer='/'+area+'/'+key,record_id=c.official.rid('/'+area+'/'+key),source_key=key,raw=raw) for key,raw in rows.items()] for area,rows in data.items()}
        html=f'<html><title>대표</title><table><tr><td>ID</td><td>{identifier}</td></tr><tr><td>PassiveSkillsHash</td><td>{skill}</td></tr></table></html>'.encode()
        structure=c.inspect_html(html,'https://poe2db.tw/kr/Fixture')
        link=c.link_expression(structure['attribute_tables'][0],records)
        return data,html,structure,link

    def verify_fixture(self,data,html,structure,link):
        with tempfile.TemporaryDirectory() as tmp:
            root=c.Path(tmp);(root/'x.html').write_bytes(html)
            source=dict(request_url='https://poe2db.tw/kr/Fixture',path='x.html',bytes=len(html),sha256=hashlib.sha256(html).hexdigest(),http_status=200,status='stored')
            page=dict(source=source,version_status='version_unconfirmed',structure=structure,official_links=[link])
            with patch.object(c,'OUT',root):v.verify_page(page,data,{source['request_url']:source})

    def test_id_hash_conflict_is_preserved(self):
        data,html,structure,link=self.fixture()
        self.assertEqual(link['status'],'id_hash_conflict');self.verify_fixture(data,html,structure,link)
        link['status']='id_hash_match'
        with self.assertRaises(ValueError):self.verify_fixture(data,html,structure,link)

    def test_separate_namespaces_multiple_candidates(self):
        data,html,structure,link=self.fixture(skill='1',duplicate=True)
        self.assertEqual(link['status'],'multiple_candidates');self.assertEqual(link['candidate_space'],'multiple_spaces')
        self.verify_fixture(data,html,structure,link)
        link['candidates'].pop()
        with self.assertRaises(ValueError):self.verify_fixture(data,html,structure,link)

    def test_partial_absent_unknown_ids(self):
        for identifier,skill,status in [('A','','id_only_match'),('', '1','hash_only_match'),('','','insufficient_evidence'),('X','999','no_official_counterpart')]:
            data,html,structure,link=self.fixture(identifier,skill)
            self.assertEqual(link['status'],status);self.verify_fixture(data,html,structure,link)

    def test_wrong_source_row_connection(self):
        manifest=c.load(c.OUT/'manifest.json');manifest[0]['source_row_ids']=['Fabricated:card:0']
        with self.assertRaisesRegex(ValueError,'출처 행 연결 오류'):v.verify(manifest=manifest,protect=False)

    def test_wrong_page_url_and_raw_location(self):
        data,html,structure,link=self.fixture(skill='1')
        link['expression_id']='otherpage:table:0'
        with self.assertRaises(ValueError):self.verify_fixture(data,html,structure,link)
        data,html,structure,link=self.fixture(skill='1');structure['attribute_tables'][0]['character_start']+=1
        with self.assertRaises(ValueError):self.verify_fixture(data,html,structure,link)

    def test_http_200_error_and_unsupported(self):
        self.assertEqual(c.inspect_html(b'<html><title>404 Not Found</title></html>','https://example.test')['structure_status'],'http_success_error_page')
        self.assertEqual(c.inspect_html(b'\xff','https://example.test')['structure_status'],'parsing_unsupported')
        self.assertEqual(c.inspect_html(b'<html><title>Empty</title></html>','https://example.test')['structure_status'],'structure_unconfirmed')

    def test_resume_without_any_network_request(self):
        before=c.sha(c.OUT/'manifest.json')
        # 기존 collection/runs.json도 보호하므로 이 회귀의 저장은 격리한다.
        with patch.object(c,'save'), patch.object(c.urllib.request,'urlopen',side_effect=AssertionError('재개에서 요청하면 실패')) as call:
            result=c.collect();self.assertEqual(result['network_requests'],0);call.assert_not_called()
        self.assertEqual(before,c.sha(c.OUT/'manifest.json'))

    def test_independent_current_full_population(self):
        self.assertEqual(v.verify(protect=False)['status'],'PASS')

if __name__=='__main__':unittest.main(verbosity=2)
