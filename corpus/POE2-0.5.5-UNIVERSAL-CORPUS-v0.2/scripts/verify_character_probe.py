"""Character 조사 증거·행 집계·원본 보존 검증. 수집/정규화 실행 안 함."""
import json
from collections import Counter
import character_source_probe as c
from normalize_modifier_pilot import Document

def main():
    manifest=c.load(c.OUT/'manifest.json')
    for r in manifest:
        path=c.OUT/r['path'];assert c.sha(path)==r['sha256'] and path.stat().st_size==r['bytes']
    a=c.load(c.OUT/'official_analysis.json');data=c.load(c.OUT/a['source']['path'])
    assert a['commit_metadata']['sha']==a['commit'] and a['commit_metadata']['commit']['message']=='0.5.5'
    assert all(str(n['skill'])==k for k,n in data['nodes'].items() if k!='root')
    assert a['counts']['ordinary_nodes']['rows']+a['counts']['ascendancy_nodes']['rows']+a['counts']['root_records']==len(data['nodes'])
    for i,cl in enumerate(a['classes']):
        assert all(i in data['nodes'][key]['classStartIndex'] for key in cl['start_nodes'])
    evidence=c.load(c.OUT/'representative_evidence.json')
    for page in evidence['pages']:
        doc=Document((c.OUT/page['source']['path']).read_text(encoding='utf-8'))
        if 'passive_index_rows' in page:
            # DOM 클래스 구조를 이용한 분석 결과와 별개로 headline 영역의 name anchor를 확인한다.
            source=doc.source
            for row in page['passive_index_rows']:
                assert source[row['character_start']:row['character_end']]==row['html']
                link=row['primary_name_link'];assert link['href'] in row['html'] and link['text'] in row['html']
            assert page['passive_index_counts']['rows']==len(page['passive_index_rows'])
            assert page['passive_index_counts']['name_link_rows']==len(page['passive_index_rows'])
            assert page['passive_index_counts']['distinct_names']==len({r['primary_name_link']['text'] for r in page['passive_index_rows']})
        for row in page.get('attribute_rows',[]):assert doc.source[row['character_start']:row['character_end']]==row['html']
        for link in page.get('official_id_hash_candidates',[]):
            node=data['nodes'][str(link['skill'])];assert node['id']==page['attributes']['ID'] and str(node['skill'])==page['attributes']['PassiveSkillsHash']
        for effect in page.get('effects',[]):assert doc.source[effect['character_start']:effect['character_end']]==effect['html']
    local=c.load(c.OUT/'local_inventory.json');assert all(v['db_matches_raw'] for v in local.values() if isinstance(v,dict) and 'db_matches_raw' in v)
    preservation=[]
    for name in ['preservation_before.json','additional_preservation_before.json']:
        before=c.load(c.OUT/name);bad=[path for path,digest in before.items() if not (c.ROOT/path).is_file() or c.sha(c.ROOT/path)!=digest]
        preservation.append(dict(baseline=name,checked=len(before),mismatches=bad));assert not bad
    result=dict(status='PASS',scope='대표 출처 조사/기존 재고',responses=len(manifest),response_statuses=dict(Counter(r['http_status'] for r in manifest)),
                original_byte_hashes_checked=True,official_commit_and_blob_checked=a['git_blob_matches_contents'],preservation=preservation,
                limitations=['전체 한국어 전직 상세 미수집','그래프 게임 규칙 미확정','조회/운영 DB 통합 없음'])
    c.save(c.OUT/'validation.json',result);print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':main()
