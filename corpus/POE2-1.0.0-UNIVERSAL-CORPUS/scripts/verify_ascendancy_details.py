"""저장 전직 상세의 원문·후보·ID/hash 대응을 독립 재계산하는 오프라인 검사."""
import argparse
import copy
import hashlib
import json
import re
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import urljoin
import collect_ascendancy_details as c
from ascendancy_html_audit import AuditHTML

class Text(HTMLParser):
    def __init__(self,html):
        super().__init__(convert_charrefs=True);self.parts=[];self.anchors=[];self.class_counts=Counter();self.feed(html)
    def handle_data(self,x):self.parts.append(x)
    def handle_starttag(self,tag,attrs):
        self.class_counts.update(dict(attrs).get('class','').split())
        if tag=='a':self.anchors.append(dict(attrs))
    def text(self):return ''.join(self.parts)

def require(ok,message):
    if not ok:raise ValueError(message)

def tables_from_html(html):
    result=[]
    for m in re.finditer(r'<table\b[^>]*>.*?</table\s*>',html,re.S|re.I):
        rows=[]
        for tr in re.finditer(r'<tr\b[^>]*>(.*?)</tr\s*>',m.group(),re.S|re.I):
            cells=re.findall(r'<t[dh]\b[^>]*>(.*?)</t[dh]\s*>',tr.group(1),re.S|re.I)
            if len(cells)==2:rows.append((Text(cells[0]).text().strip(),Text(cells[1]).text().strip()))
        if any(k in ('ID','PassiveSkillsHash') for k,v in rows):result.append((m.start(),rows))
    return result

def independent_links(rows,data):
    ids=[v for k,v in rows if k=='ID' and v];hashes=[v for k,v in rows if k=='PassiveSkillsHash' and v]
    id_hits=set();hash_hits=set();candidates=[]
    for area in ['nodes','skillOverrides']:
        for key,node in data[area].items():
            p='/'+area+'/'+key
            im=node.get('id') is not None and any(node['id']==v for v in ids)
            hm='skill' in node and any(str(node['skill'])==v for v in hashes)
            if im:id_hits.add(p)
            if hm:hash_hits.add(p)
            if im or hm:candidates.append((p,im,hm,node.get('id'),node.get('skill'),key,node.get('name')))
    if len(set(ids))>1 or len(set(hashes))>1:status='multiple_candidates'
    elif id_hits and hash_hits and id_hits.isdisjoint(hash_hits):status='id_hash_conflict'
    elif len(id_hits|hash_hits)>1:status='multiple_candidates'
    elif id_hits and hash_hits:status='id_hash_match'
    elif id_hits:status='id_only_match'
    elif hash_hits:status='hash_only_match'
    elif ids or hashes:status='no_official_counterpart'
    else:status='insufficient_evidence'
    spaces={p.split('/')[1] for p,*_ in candidates}
    space='none' if not spaces else 'multiple_spaces' if len(spaces)>1 else 'nodes_candidate' if spaces=={'nodes'} else 'skillOverrides_candidate'
    return ids,hashes,status,space,candidates

def verify_page(page,data,manifest):
    source=page['source'];url=source['request_url']
    require(source==manifest[url],'페이지 출처/manifest 불일치')
    if 'path' not in source:return
    path=c.OUT/source['path'];body=path.read_bytes()
    require(hashlib.sha256(body).hexdigest()==source['sha256'] and len(body)==source['bytes'],'원문 바이트 불일치')
    try:html=body.decode('utf-8-sig')
    except UnicodeDecodeError:
        require(page['structure']['structure_status']=='parsing_unsupported','인코딩 미지원 상태 누락');return
    # 공백 strip/collapse 없음. 문자 참조를 해제한 DOM 텍스트 노드의 원래 순서 연결.
    expected_effects=AuditHTML(html).select('implicitMod')
    require(len(expected_effects)==len(page['structure'].get('effects',[])),'effect_count_mismatch')
    for i,(original,effect) in enumerate(zip(expected_effects,page['structure'].get('effects',[]))):
        require((effect['character_start'],effect['character_end'])==(original['start'],original['end']),f'effect_offset_mismatch:{i}')
        require(effect['html']==html[original['start']:original['end']],f'effect_html_mismatch:{i}')
        require(effect['text']==original['text'],f'effect_text_mismatch:{i}')
    for p,v in c.official.walk(page['structure']):
        if isinstance(v,dict) and all(k in v for k in ('html','character_start','character_end')):
            require(html[v['character_start']:v['character_end']]==v['html'],'원문 위치/HTML 불일치: '+p)
    expected=tables_from_html(html);actual=page['structure'].get('attribute_tables',[])
    if page['structure']['structure_status'] not in ('http_success_error_page','parsing_unsupported'):
        counts=Text(html).class_counts
        for field,cls in [('effects','implicitMod'),('popups','newItemPopup'),('names','itemName'),('properties','property')]:
            require(len(page['structure'][field])==counts[cls],'구조 필드/팝업 누락: '+field)
    require(len(expected)==len(actual),'명시 식별 표 누락')
    require(len(page.get('official_links',[]))==len(expected),'공식 연결 조사 누락')
    for (start,rows),table,link in zip(expected,actual,page.get('official_links',[])):
        expected_id=hashlib.sha256(url.encode()).hexdigest()[:16]+':table:'+str(start)
        require(table['expression_id']==expected_id,'table_expression_id_mismatch')
        require(link['expression_id']==expected_id,'link_expression_id_mismatch')
        require(table['expression_id']==link['expression_id'],'table_link_expression_id_mismatch')
        require(start==table['character_start'],'속성 표 위치 불일치')
        require(rows==[(r['label'],r['value']) for r in table['rows']],'속성 표 원문 불일치')
        ids,hashes,status,space,cs=independent_links(rows,data)
        require(link['ids']==ids and link['hashes']==hashes and link['status']==status and link['candidate_space']==space,'독립 ID/hash 상태 불일치')
        got=[(x['pointer'],x['id_match'],x['hash_match'],x['internal_id'],x['skill'],str(x['object_key']),x['name']) for x in link['candidates']]
        require(got==cs,'공식 후보/ID/hash 근거 불일치')
        require(link['expression_id']==hashlib.sha256(url.encode()).hexdigest()[:16]+':table:'+str(start),'표현 출처 ID 불일치')
        for x in link['candidates']:
            require(x['record_id']==c.official.rid(x['pointer']) and x['area']==x['pointer'].split('/')[1],'후보 식별 영역 불일치')
            require(x['key_string_also_matches']==(str(x['object_key']) in hashes),'key 비교 근거 불일치')
        require(link['effect_version_equivalence']=='unconfirmed' and link['in_game_verification']=='unverified','불확실성 소실')
    require(page['version_status']=='version_unconfirmed','live 버전 상태 변경')
    if source['status']=='stored':
        title=' '.join(Text(x).text().lower() for x in re.findall(r'<title[^>]*>(.*?)</title>',html,re.S|re.I))
        require(source['http_status']==200 and any(k=='PassiveSkillsHash' for _,rs in expected for k,v in rs),'정상 상세 구조 미확인')
        require(not any(t in title for t in ('access denied','just a moment','not found','404','attention required')),'HTTP 200 오류 페이지')

def verify(pages=None,manifest=None,protect=True):
    candidate=c.load(c.OUT/'candidates.json');source=candidate['source'];html=(c.ROOT/source['local_path']).read_text(encoding='utf-8')
    # 제목 래퍼의 직접 자식 a만 검사: 효과 div 안의 PassiveSkills 링크는 이 패턴 밖이다.
    section=html[html.index('전직 패시브'):]
    matches=list(re.finditer(r'<div class="flex-grow-1 ms-2"><div>(<a\b[^>]*class="PassiveSkills"[^>]*>.*?</a>)</div>',section,re.S))
    independent=[]
    for m in matches:
        text=Text(m.group(1));a=text.anchors[0]
        independent.append((text.text(),urljoin(c.INDEX_URL,a['href']),a.get('data-hover')))
    require(independent==[(r['korean_title'],r['detail_url'],r['hover_url']) for r in candidate['rows']],'제목 직접 링크 후보 집합 불일치')
    for i,r in enumerate(candidate['rows']):
        require(r['card_order']==i and r['source_row_id']==source['sha256'][:16]+':card:'+str(i),'후보 순서/ID 오류')
        for _,v in c.official.walk(r):
            if isinstance(v,dict) and all(k in v for k in ('html','character_start','character_end')):
                require(html[v['character_start']:v['character_end']]==v['html'],'후보 원문 위치 오류')
    manifest=manifest if manifest is not None else c.load(c.OUT/'manifest.json');byurl={r['request_url']:r for r in manifest}
    require(len(byurl)==len(manifest),'manifest URL 중복')
    require(set(r['detail_url'] for r in candidate['rows'])=={r['request_url'] for r in manifest if r['role']=='candidate_detail'},'후보 처리 누락/추가')
    files=set()
    for r in manifest:
        require(r['source_row_ids']==[x['source_row_id'] for x in candidate['rows'] if x['detail_url']==r['request_url']],'출처 행 연결 오류')
        for record in [r,*r.get('attempts',[])]:
            if 'path' in record:
                path=c.OUT/record['path'];require(path.stat().st_size==record['bytes'] and c.sha(path)==record['sha256'],'manifest 해시/바이트 오류')
                files.add(record['path'])
        if 'reused_from' in r:
            previous=next(x for x in c.load(c.PROBE/'manifest.json') if x['request_url']==r['request_url'])
            require(all(r[k]==previous[k] for k in ('sha256','collected_at','bytes','final_url')),'기존 수집 시각/해시 훼손')
        for e in r.get('discovery_links',[]):
            original=(c.ROOT/e['local_path']).read_text(encoding='utf-8');a=e['link']
            require(original[a['character_start']:a['character_end']]==a['html'],'대표 발견 링크 원문 불일치')
            anchors=Text(a['html']).anchors
            require(len(anchors)==1 and urljoin(e['source_url'],anchors[0]['href'])==r['request_url'],'대표 URL 발견 근거 오류')
    require(files=={p.relative_to(c.OUT).as_posix() for folder in ('html','responses') for p in (c.OUT/folder).glob('*.html')},'manifest 미기재 응답 파일')
    dataset=c.load(c.RESEARCH/'pages.json') if pages is None else pages
    require({p['source']['request_url'] for p in dataset['pages']}==set(byurl) and len(dataset['pages'])==len(manifest),'구조 조사 페이지 누락/중복')
    data,official_source=c.official.read_input();require(dataset['official_source']==official_source,'공식 출처 오류')
    for page in dataset['pages']:verify_page(page,data,byurl)
    preservation=[]
    if protect:
        for baseline in [c.PROBE/'preservation_before.json',c.PROBE/'additional_preservation_before.json',c.RESEARCH/'preservation_before.json']:
            values=c.load(baseline);bad=[p for p,h in values.items() if not (c.ROOT/p).is_file() or c.sha(c.ROOT/p)!=h]
            require(not bad,'보호 파일 변경: '+str(bad[:3]));preservation.append(dict(baseline=baseline.relative_to(c.ROOT).as_posix(),checked=len(values),changed=bad))
    links=[l for p in dataset['pages'] for l in p.get('official_links',[])]
    return dict(status='PASS',index_source_rows=len(candidate['rows']),distinct_detail_urls=len(independent),
        manifest_pages=len(manifest),saved_pages=sum('path' in r for r in manifest),stored_files=len(files),
        candidate_statuses=dict(Counter(r['status'] for r in manifest if r['role']=='candidate_detail')),
        attribute_expressions=len(links),embedded_popups=sum(len(p.get('structure',{}).get('popups',[])) for p in dataset['pages']),
        distinct_ids=len({x for l in links for x in l['ids']}),distinct_hashes=len({x for l in links for x in l['hashes']}),
        linking_statuses=dict(Counter(l['status'] for l in links)),candidate_spaces=dict(Counter(l['candidate_space'] for l in links)),preservation=preservation)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pages',type=c.Path,help='격리 검사할 pages JSON; 원문/manifest는 기존 저장본')
    parser.add_argument('--output',type=c.Path,help='검증 결과 별도 경로; 기존 조사 검증 파일을 자동 덮어쓰지 않음')
    args=parser.parse_args()
    try:
        result=verify(pages=c.load(args.pages) if args.pages else None)
        if args.output:c.save(args.output,result)
        print(json.dumps(result,ensure_ascii=False))
    except (ValueError,KeyError,TypeError,IndexError) as e:
        print(json.dumps(dict(status='FAIL',error=str(e)),ensure_ascii=False));raise SystemExit(1)

if __name__=='__main__':main()
