"""저장 인덱스에서 전직 패시브 후보를 생성하고 공개 한국어 원문을 순차 보존한다."""
import argparse
import datetime as dt
import hashlib
import json
import re
import shutil
import time
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path
from urllib.parse import urljoin
import normalize_character as official
from normalize_modifier_pilot import Document, Node

ROOT=official.ROOT
PROBE=official.PROBE
OUT=ROOT/'collections/poe2db_ascendancy_details'
RESEARCH=ROOT/'research/ascendancy_detail_links'
INDEX_URL='https://poe2db.tw/kr/Ascendancy_class'
load=official.load
save=official.save
sha=official.digest

def now():return dt.datetime.now(dt.timezone.utc).isoformat()
def raw(doc,node):return dict(character_start=node.start,character_end=node.end,html=doc.raw(node),text=node.text())
def anchor(doc,node,base):return dict(raw(doc,node),attrs=node.attrs,url=urljoin(base,node.attrs.get('href','')))

def candidates():
    source=next(r for r in load(PROBE/'manifest.json') if r['request_url']==INDEX_URL)
    path=PROBE/source['path']
    if sha(path)!=source['sha256']:raise ValueError('저장 인덱스 해시 불일치')
    doc=Document(path.read_text(encoding='utf-8'))
    heading=next(n for n in doc.nodes('h5') if n.text().startswith('전직 패시브'))
    container=next(n for n in heading.parent.children if isinstance(n,Node) and 'row' in n.classes())
    rows=[]
    for order,col in enumerate(n for n in container.children if isinstance(n,Node) and 'col' in n.classes()):
        info=next(n for n in col.nodes() if 'flex-grow-1' in n.classes())
        title=next(n for n in info.children if isinstance(n,Node) and n.tag=='div')
        links=[n for n in title.children if isinstance(n,Node) and n.tag=='a' and 'PassiveSkills' in n.classes()]
        if len(links)!=1:raise ValueError('제목 직접 자식 링크 구조 미지원')
        a=links[0]
        rows.append(dict(source_row_id=source['sha256'][:16]+':card:'+str(order),card_order=order,
            korean_title=a.text(),detail_url=urljoin(INDEX_URL,a.attrs['href']),hover_url=a.attrs.get('data-hover'),
            title_link=anchor(doc,a,INDEX_URL),card=raw(doc,col),
            context=[dict(raw(doc,p),links=[anchor(doc,x,INDEX_URL) for x in p.nodes() if x.tag=='a' and 'href' in x.attrs])
                     for p in info.children if isinstance(p,Node) and 'property' in p.classes()]))
    return dict(source=dict(source,local_path=path.relative_to(ROOT).as_posix()),rows=rows,
                counts=dict(source_rows=len(rows),distinct_urls=len({r['detail_url'] for r in rows}),distinct_titles=len({r['korean_title'] for r in rows})))

def inspect_html(body,url):
    try:text=body.decode('utf-8-sig')
    except UnicodeDecodeError as e:return dict(structure_status='parsing_unsupported',error=str(e))
    doc=Document(text)
    titles=[raw(doc,n) for n in doc.nodes('title')]
    if any(s in ' '.join(n['text'].lower() for n in titles) for s in ('just a moment','access denied','404','not found','attention required')):
        return dict(structure_status='http_success_error_page',titles=titles)
    tables=[]
    for table in doc.nodes('table'):
        rows=[]
        for tr in table.nodes():
            if tr.tag!='tr':continue
            cells=[n for n in tr.children if isinstance(n,Node) and n.tag in ('td','th')]
            if len(cells)==2:
                rows.append(dict(raw(doc,tr),label=cells[0].text().strip(),value=cells[1].text().strip(),
                                 value_html=doc.raw(cells[1]),links=[anchor(doc,a,url) for a in cells[1].nodes() if a.tag=='a' and 'href' in a.attrs]))
        # ID 단독 표를 버리지 않되 노드 Attr 판별과 신뢰를 분리한다.
        if any(r['label'] in ('ID','PassiveSkillsHash') for r in rows):
            tables.append(dict(raw(doc,table),rows=rows,expression_id=hashlib.sha256(url.encode()).hexdigest()[:16]+':table:'+str(table.start),
                               node_attribute_evidence=any(r['label']=='PassiveSkillsHash' for r in rows)))
    languages=[anchor(doc,a,url) for a in doc.nodes('a') if 'dropdown-item' in a.classes() and
               (a.attrs.get('href','').startswith(('/us/','/kr/')) and ('English' in a.text() or '한국어' in a.text()))]
    effects=[raw(doc,n) for n in doc.nodes() if 'implicitMod' in n.classes()]
    popups=[dict(raw(doc,n),attrs=n.attrs) for n in doc.nodes() if 'newItemPopup' in n.classes()]
    names=[raw(doc,n) for n in doc.nodes() if 'itemName' in n.classes()]
    properties=[dict(raw(doc,n),links=[anchor(doc,a,url) for a in n.nodes() if a.tag=='a' and 'href' in a.attrs])
                for n in doc.nodes() if 'property' in n.classes()]
    headings=[raw(doc,n) for n in doc.nodes() if n.tag in ('h1','h2','h3','h4','h5') and 'Sites'!=n.text()]
    connections=[dict(raw(doc,n),attrs=n.attrs) for n in doc.nodes() if n.tag in ('line','path') and n.attrs.get('id','').startswith('c')]
    hover_links=[anchor(doc,a,url) for a in doc.nodes('a') if a.attrs.get('data-hover')]
    node_tables=[t for t in tables if t['node_attribute_evidence']]
    return dict(structure_status='detail_structure_observed' if node_tables else 'structure_unconfirmed',titles=titles,
        headings=headings,names=names,properties=properties,attribute_tables=tables,effects=effects,popups=popups,connections=connections,
        language_links=languages,hover_links=hover_links,
        interpretation=dict(effects='원문 표시 문구; 수치/조건 재해석 안 함',connections='사이트 그림의 연결 표시; 선행/배분 규칙 미확정',
                            internal_stats='Attr 원문 라벨 보존; 내부 stat 대응 전수 해석 미지원',granted_skill='팝업/hover 원문 근거 보존; 부여 관계 자동 확정 안 함'))

def link_expression(table,records):
    ids=[r['value'] for r in table['rows'] if r['label']=='ID' and r['value']]
    hashes=[r['value'] for r in table['rows'] if r['label']=='PassiveSkillsHash' and r['value']]
    matches=[]
    for area in ('nodes','skillOverrides'):
        for r in records[area]:
            item=r['raw']; id_match=item.get('id') is not None and item['id'] in ids
            hash_match='skill' in item and str(item['skill']) in hashes
            if id_match or hash_match:
                matches.append(dict(area=area,record_id=r['record_id'],pointer=r['pointer'],object_key=r['source_key'],
                    internal_id=item.get('id'),skill=item.get('skill'),name=item.get('name'),id_match=id_match,hash_match=hash_match,
                    key_string_also_matches=str(r['source_key']) in hashes))
    idset={r['record_id'] for r in matches if r['id_match']};hashset={r['record_id'] for r in matches if r['hash_match']}
    both=idset&hashset
    if len(set(ids))>1 or len(set(hashes))>1:status='multiple_candidates'
    elif idset and hashset and not both:status='id_hash_conflict'
    elif len(idset|hashset)>1:status='multiple_candidates'
    elif both:status='id_hash_match'
    elif idset:status='id_only_match'
    elif hashset:status='hash_only_match'
    elif not ids and not hashes:status='insufficient_evidence'
    else:status='no_official_counterpart'
    return dict(expression_id=table['expression_id'],ids=ids,hashes=hashes,status=status,
        candidate_space='skillOverrides_candidate' if matches and all(m['area']=='skillOverrides' for m in matches) else 'nodes_candidate' if matches and all(m['area']=='nodes' for m in matches) else 'multiple_spaces' if matches else 'none',
        candidates=matches,site_listed=True,identifier_match_only=True,effect_version_equivalence='unconfirmed',in_game_verification='unverified',
        hash_semantics='공식 skill 숫자의 문자열과 관측 비교; 의미 동일성/게임 적용 확정 아님')

def preflight():
    OUT.mkdir(parents=True,exist_ok=True);RESEARCH.mkdir(parents=True,exist_ok=True)
    path=RESEARCH/'preservation_before.json'
    if not path.exists():
        paths=set()
        for name in ('preservation_before.json','additional_preservation_before.json'):
            paths.update(load(PROBE/name))
            paths.add((PROBE/name).relative_to(ROOT).as_posix())
        for folder in ('derived/character_system','research/character_source_probe','docs/character_system'):
            paths.update(p.relative_to(ROOT).as_posix() for p in (ROOT/folder).rglob('*') if p.is_file())
        save(path,{p:sha(ROOT/p) for p in sorted(paths)})
    # 이전 기준 역시 현재 값과 비교. 새 기준으로 과거 변화를 숨기지 않는다.
    for p in [PROBE/'preservation_before.json',PROBE/'additional_preservation_before.json',path]:
        bad=[k for k,h in load(p).items() if not (ROOT/k).is_file() or sha(ROOT/k)!=h]
        if bad:raise ValueError('보호 기준 불일치: '+str(bad[:5]))
    data,source=official.read_input();norm=load(official.OUT/'normalized.json')
    index=(official.OUT/'INDEX.md').read_text(encoding='utf-8')
    for a,rows in norm['records'].items():
        if f'- {a}: {len(rows):,} 출처 레코드' not in index:raise ValueError('색인 수치 불일치: '+a)
    for pointer in re.findall(r'`(/(?:nodes|skillOverrides|classes)/[^`]+)`',index):
        if pointer not in dict(official.walk(data)):raise ValueError('색인 위치 불일치: '+pointer)
    old=next(p['passive_index_rows'] for p in load(PROBE/'representative_evidence.json')['pages'] if 'passive_index_rows' in p)
    new=candidates();check=[(r['card_order'],r['korean_title'],r['detail_url'],r['hover_url']) for r in new['rows']]
    prior=[(r['source_row'],r['primary_name_link']['text'],urljoin(INDEX_URL,r['primary_name_link']['href']),r['primary_name_link'].get('data-hover')) for r in old]
    save(OUT/'candidates.json',new)
    save(RESEARCH/'preflight.json',dict(status='PASS',counts=new['counts'],representative_evidence_equal=check==prior,
        official_version=source['version_status'],poe2db_version='version_unconfirmed',baseline_version='0.5',
        index_links='Markdown 링크 없음; 인라인 원문 pointer 존재 검사 완료',
        null_display_note='기존 INDEX의 None은 JSON null 표시다. 필드 미존재·빈 문자열과 다르며, 게임상 이름/ID 없음 또는 자료 완성의 의미가 아니다. 기존 산출물은 보존하고 본 조사 문서에서 설명한다.'))
    return new

def collect(delay=1.2,retry_failed=False,max_new=None):
    candidate=load(OUT/'candidates.json')
    urls=list(dict.fromkeys(r['detail_url'] for r in candidate['rows']))
    urls+=['https://poe2db.tw/kr/Titan'] # 저장된 시작점 대표 원문만 재사용
    old={r['request_url']:r for r in load(PROBE/'manifest.json')}
    manifest=load(OUT/'manifest.json') if (OUT/'manifest.json').exists() else []
    byurl={r['request_url']:r for r in manifest}
    for url in urls:
        if url not in byurl:
            r=dict(request_url=url,status='not_processed',version_status='version_unconfirmed',
                source_row_ids=[x['source_row_id'] for x in candidate['rows'] if x['detail_url']==url],
                role='candidate_detail' if url in {x['detail_url'] for x in candidate['rows']} else 'representative_start',attempts=[])
            manifest.append(r);byurl[url]=r
    save(OUT/'manifest.json',manifest)
    new_requests=0;reused=0;cached=0;failures=0;consecutive=0
    for r in manifest:
        if r['status']=='stored':
            if sha(OUT/r['path'])!=r['sha256'] or (OUT/r['path']).stat().st_size!=r['bytes']:raise ValueError('재사용 해시 불일치')
            cached+=1;continue
        if r['status']!='not_processed' and not retry_failed:continue
        url=r['request_url'];prior=old.get(url)
        if prior and prior['http_status']==200:
            body=(PROBE/prior['path']).read_bytes()
            if hashlib.sha256(body).hexdigest()!=prior['sha256']:raise ValueError('이전 원문 해시 불일치')
            r.update({k:prior[k] for k in ('final_url','collected_at','http_status','content_type','bytes','sha256')})
            r['reused_from']=(PROBE/prior['path']).relative_to(ROOT).as_posix();reused+=1
        else:
            if r['role']=='representative_start':raise ValueError('대표 시작점은 신규 요청하지 않음')
            if max_new is not None and new_requests>=max_new:break
            body=None
            for attempt in range(2):
                time.sleep(max(0.1,delay)*(attempt+1));stamp=now();new_requests+=1
                try:
                    request=urllib.request.Request(url,headers={'User-Agent':'PoE2-Corpus-Ascendancy-Research/1.0','Accept':'text/html'})
                    try:
                        with urllib.request.urlopen(request,timeout=45) as response:
                            body=response.read();status=response.status;final=response.url;ctype=response.headers.get('Content-Type')
                    except urllib.error.HTTPError as error:
                        body=error.read();status=error.code;final=error.url;ctype=error.headers.get('Content-Type')
                    r.update(final_url=final,collected_at=stamp,http_status=status,content_type=ctype,bytes=len(body),sha256=hashlib.sha256(body).hexdigest())
                    r['attempts'].append(dict(collected_at=stamp,http_status=status,final_url=final,bytes=len(body),sha256=r['sha256']))
                    # 재시도 응답도 원문 보존
                    attempt_path='responses/'+hashlib.sha256(url.encode()).hexdigest()[:20]+f'.{len(r["attempts"])}.html'
                    (OUT/attempt_path).parent.mkdir(parents=True,exist_ok=True);(OUT/attempt_path).write_bytes(body)
                    r['attempts'][-1]['path']=attempt_path
                    if status in (403,401,429) or status<500:break
                except (urllib.error.URLError,TimeoutError,OSError) as e:
                    r['attempts'].append(dict(collected_at=stamp,error=str(e),http_status=None));r['error']=str(e)
                save(OUT/'manifest.json',manifest)
            if body is None:
                r.update(status='request_failed',http_status=None);failures+=1;consecutive+=1
                save(OUT/'manifest.json',manifest)
                if consecutive>=3:break
                continue
        path='html/'+hashlib.sha256(url.encode()).hexdigest()[:20]+'.html'
        (OUT/path).parent.mkdir(parents=True,exist_ok=True);(OUT/path).write_bytes(body);r['path']=path
        structure=inspect_html(body,url);r['structure_status']=structure['structure_status']
        r['status']='stored' if r['http_status']==200 and structure['structure_status']=='detail_structure_observed' else 'access_failed' if r['http_status'] in (401,403,429) else 'http_failed' if r['http_status']!=200 else structure['structure_status']
        if r['status']=='stored':consecutive=0
        else:consecutive+=1;failures+=1
        save(OUT/'manifest.json',manifest)
        print(json.dumps(dict(processed=sum(x['status']!='not_processed' for x in manifest),total=len(manifest),url=url,status=r['status']),ensure_ascii=False),flush=True)
        if consecutive>=3:break
    result=dict(at=now(),network_requests=new_requests,reused_original=reused,cached=cached,failures=failures,statuses=dict(Counter(r['status'] for r in manifest)))
    history=load(OUT/'runs.json') if (OUT/'runs.json').exists() else [];history.append(result);save(OUT/'runs.json',history)
    print(json.dumps(result,ensure_ascii=False));return result

def analyze():
    norm=load(official.OUT/'normalized.json');pages=[];english=[]
    previous={r['request_url']:r for r in load(PROBE/'manifest.json')}
    for r in load(OUT/'manifest.json'):
        page=dict(source=r,version_status='version_unconfirmed')
        if 'path' in r:
            page['structure']=inspect_html((OUT/r['path']).read_bytes(),r['request_url'])
            page['official_links']=[link_expression(t,norm['records']) for t in page['structure'].get('attribute_tables',[])]
            st=page['structure'];labels={r['label'] for t in st.get('attribute_tables',[]) for r in t['rows']}
            page['field_inventory']={k:('observed' if present else 'not_observed_in_saved_html') for k,present in {
                'korean_display_name':bool(st.get('names')), 'class_ascendancy_labels':bool(st.get('properties')),
                'effect_text':bool(st.get('effects')), 'ID':'ID' in labels,'PassiveSkillsHash':'PassiveSkillsHash' in labels,
                'connection_graph':bool(st.get('connections')), 'embedded_popup':bool(st.get('popups')),
                'language_switch':bool(st.get('language_links'))}.items()}
            page['field_inventory'].update(internal_stat_mapping='interpretation_unsupported',prerequisite_rule='unconfirmed',
                granted_skill_relation='hover_and_effect_evidence_only')
            for a in page['structure'].get('language_links',[]):
                if '/us/' in a['url']:
                    english.append(dict(url=a['url'],from_url=r['request_url'],anchor=a,status='not_collected',
                        reason='한국어 원문·연결 근거 우선; 영어 전수 요청은 후속 단계',previous_local_source=previous.get(a['url'])))
        pages.append(page)
    save(RESEARCH/'pages.json',dict(status='AUDITED_PARTIAL',official_source=norm['source'],pages=pages))
    save(RESEARCH/'official_link_candidates.json',dict(official_source=norm['source'],pages=[dict(
        request_url=p['source']['request_url'],source_row_ids=p['source']['source_row_ids'],local_path=p['source'].get('path'),
        collected_at=p['source'].get('collected_at'),version_status='version_unconfirmed',links=p.get('official_links',[])) for p in pages]))
    save(RESEARCH/'english_candidates.json',english)
    unresolved=[]
    for p in pages:
        if p['source']['status']!='stored':unresolved.append(dict(url=p['source']['request_url'],kind=p['source']['status']))
        if not p.get('official_links'):unresolved.append(dict(url=p['source']['request_url'],kind='insufficient_evidence'))
        for link in p.get('official_links',[]):
            if link['status']!='id_hash_match' or link['candidate_space']!='nodes_candidate':unresolved.append(dict(url=p['source']['request_url'],link=link))
    save(RESEARCH/'unresolved.json',dict(items=unresolved,english_not_collected=len(english),global_gaps=['live 버전 미확정','효과/버전 동일성 및 인게임 미검증','한국어 전수 정규화/조회 연결 미실시']))
    print(json.dumps(dict(pages=len(pages),link_statuses=dict(Counter(x['status'] for p in pages for x in p.get('official_links',[]))),english_candidates=len(english)),ensure_ascii=False))

def add_representative(url):
    """요청된 override 대표 조사만: 이미 저장된 실제 href로 출처를 증명한다."""
    if not url.startswith('https://poe2db.tw/kr/'):raise ValueError('한국어 공개 페이지 URL만 허용')
    sources=[(PROBE/r['path'],r['request_url']) for r in load(PROBE/'manifest.json') if 'poe2db.tw' in r['request_url']]
    manifest=load(OUT/'manifest.json')
    if any(r['request_url']==url for r in manifest):return
    sources += [(OUT/r['path'],r['request_url']) for r in manifest if 'path' in r]
    evidence=[]
    for path,base in sources:
        doc=Document(path.read_text(encoding='utf-8'))
        for a in doc.nodes('a'):
            if a.attrs.get('href') and urljoin(base,a.attrs['href'])==url:
                evidence.append(dict(local_path=path.relative_to(ROOT).as_posix(),source_url=base,link=anchor(doc,a,base)))
    if not evidence:raise ValueError('저장 원문의 실제 링크 근거 없음; 이름에서 URL 생성 금지')
    manifest.append(dict(request_url=url,status='not_processed',version_status='version_unconfirmed',source_row_ids=[],
                         role='representative_override',discovery_links=evidence,attempts=[]))
    save(OUT/'manifest.json',manifest)
    print(json.dumps(dict(url=url,discovery_links=len(evidence)),ensure_ascii=False))

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('action',choices=['prepare','collect','analyze','add-representative']);p.add_argument('--delay',type=float,default=1.2);p.add_argument('--retry-failed',action='store_true');p.add_argument('--max-new',type=int);p.add_argument('--url');a=p.parse_args()
    if a.action=='prepare':print(json.dumps(preflight()['counts'],ensure_ascii=False))
    elif a.action=='collect':collect(a.delay,a.retry_failed,a.max_new)
    elif a.action=='analyze':analyze()
    else:add_representative(a.url)

if __name__=='__main__':main()
