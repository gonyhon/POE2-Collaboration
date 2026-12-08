"""저장 한국어 전직 원문의 별도 정규화. 네트워크/DB/조회/override 적용 없음."""
import argparse
import hashlib
import json
from collections import Counter,defaultdict
from urllib.parse import urljoin
import collect_ascendancy_details as c
from normalize_modifier_pilot import Document,Node

OUT=c.ROOT/'derived/ascendancy_details'
AREAS=('expressions','popups','effects','other_effect_blocks','hover_links','language_links','svg_elements')
STATUS={'id_hash_conflict':'conflicting_identifiers','no_official_counterpart':'official_target_not_found','insufficient_evidence':'identifier_table_absent'}

def prefix(url):return hashlib.sha256(url.encode()).hexdigest()[:16]
def block(doc,node):return dict(character_start=node.start,character_end=node.end,html=doc.raw(node),text=node.text(),tag=node.tag,attrs=node.attrs)
def ptype(attrs):
    classes=attrs.get('class','').split()
    return next((x for x in classes if x not in ('newItemPopup','item-popup--poe2','p-1','text-center')), 'unclassified')

def normalize(candidate=None,manifest=None,collection=None):
    candidate=c.candidates() if candidate is None else candidate
    collection=c.OUT if collection is None else collection
    manifest=c.load(collection/'manifest.json') if manifest is None else manifest
    official=c.load(c.official.OUT/'normalized.json')
    expected,_=c.official.read_input()
    # 정규화의 공식 레코드 또한 고정 원본과 대조. 신뢰되지 않은 파생 PASS 값에 의존하지 않음.
    if c.official.reconstruct(official)!=expected:raise ValueError('공식 원본 재조립 불일치')
    n=dict(status='AUDITED_PARTIAL',official_source=official['source'],source_rows=candidate['rows'],index_source=candidate['source'],
           scopes={'index_candidates':[],'representative_extras':[],'english_candidates':[]},pages=[],**{a:[] for a in AREAS},official_links=[],followups=[])
    previous={r['request_url']:r for r in c.load(c.PROBE/'manifest.json')}
    for mi,source in enumerate(manifest):
        url=source['request_url'];pid=prefix(url)+':page';path=collection/source['path'];body=path.read_bytes()
        if hashlib.sha256(body).hexdigest()!=source['sha256'] or len(body)!=source['bytes']:raise ValueError('입력 HTML 해시 오류: '+url)
        html=body.decode('utf-8');doc=Document(html);ins=c.inspect_html(body,url)
        scope='index_candidates' if source['role']=='candidate_detail' else 'representative_extras'
        provenance=dict(page_id=pid,source_url=url,collected_at=source['collected_at'],sha256=source['sha256'],version_status='version_unconfirmed',
                        manifest_pointer='/'+str(source.get('original_manifest_index',mi)),manifest_path=(collection/'manifest.json').relative_to(c.ROOT).as_posix(),local_path=path.relative_to(c.ROOT).as_posix(),source_row_ids=source['source_row_ids'],scope=scope)
        page=dict(record_id=pid,source=source,provenance=provenance,structure_status=source['structure_status'],
                  identifier_status='identifier_table_absent' if not ins['attribute_tables'] else 'identifier_table_observed',
                  record_ids={a:[] for a in AREAS},html_parts=[])
        n['scopes'][scope].append(pid)
        tables=ins['attribute_tables'];etable={t['character_start']:t for t in tables}
        elements={x.start:x for x in doc.nodes()}
        popupnodes=[x for x in doc.nodes() if 'newItemPopup' in x.classes()]
        exprids=[t['expression_id'] for t in tables]
        mainpops=[x for x in popupnodes if 'ascendancyPassivePopup' in x.classes()]
        def popupid(x):return prefix(url)+':popup:'+str(x.start)
        def owner(x):
            containing=[p for p in popupnodes if p.start<=x.start and x.end<=p.end]
            p=min(containing,key=lambda p:p.end-p.start) if containing else None
            return p
        def base(area,node,order):
            return dict(record_id=prefix(url)+':'+area+':'+str(node.start),page_id=pid,order=order,source=provenance,raw=block(doc,node))
        for i,t in enumerate(tables):
            node=elements[t['character_start']];r=base('table',node,i);r['record_id']=t['expression_id'];r['expression_id']=t['expression_id']
            r.update(rows=t['rows'],poe2db_ids=[row['value'] for row in t['rows'] if row['label']=='ID'],passive_skills_hashes=[row['value'] for row in t['rows'] if row['label']=='PassiveSkillsHash'],
                main_popup_ids=[popupid(x) for x in mainpops],popup_binding='same_page_unique_ascendancy_class' if len(mainpops)==1 and len(tables)==1 else 'multiple_context_candidates')
            n['expressions'].append(r);page['record_ids']['expressions'].append(r['record_id'])
            l=c.link_expression(t,official['records']);l['status']=STATUS.get(l['status'],l['status'])
            l.update(record_id=t['expression_id']+':official',page_id=pid,source=provenance,effect_equivalence='unconfirmed',version_equivalence='unconfirmed',
                override_pairs=[rel for rel in official['relations'] if rel['kind']=='override' and any(ca['pointer']==x['pointer'] for side in ('original','replacement') for ca in rel[side]['candidates'] for x in l['candidates'])])
            n['official_links'].append(l)
            if l['status']!='id_hash_match':n['followups'].append(dict(kind='link_unconfirmed',page_id=pid,expression_id=t['expression_id'],status=l['status']))
            elif l['candidate_space']=='skillOverrides_candidate':n['followups'].append(dict(kind='representative_scope',page_id=pid,expression_id=t['expression_id'],status='id_hash_match',reason='정상 대체 레코드 후보; 적용/버전은 후속 확인, 연결 실패 아님'))
        for i,node in enumerate(popupnodes):
            r=base('popup',node,i);main='ascendancyPassivePopup' in node.classes();r.update(popup_type=ptype(node.attrs),popup_id=node.attrs.get('id'),
                role='main_ascendancy_popup' if main else 'embedded_additional_popup',expression_ids=exprids if main else [],
                names=[block(doc,x) for x in node.nodes() if 'itemName' in x.classes()],
                properties=[dict(block(doc,x),links=[c.anchor(doc,a,url) for a in x.nodes() if a.tag=='a' and a.attrs.get('href')]) for x in node.nodes() if 'property' in x.classes()])
            n['popups'].append(r);page['record_ids']['popups'].append(r['record_id'])
        svg_nodes=set()
        for svg in doc.nodes('svg'):svg_nodes.update(x.start for x in svg.nodes())
        selections=dict(effects=[x for x in doc.nodes() if 'implicitMod' in x.classes()],
            other_effect_blocks=[x for x in doc.nodes() if any(cls in x.classes() for cls in ('explicitMod','qualityMod'))],
            hover_links=[x for x in doc.nodes('a') if x.attrs.get('data-hover')],
            language_links=[x for x in doc.nodes('a') if 'dropdown-item' in x.classes() and x.attrs.get('href','').startswith(('/us/','/kr/')) and ('English' in x.text() or '한국어' in x.text())],
            svg_elements=[x for x in doc.nodes() if x.start in svg_nodes])
        for area,nodes in selections.items():
            for i,node in enumerate(nodes):
                r=base(area,node,i);p=owner(node);main=p is not None and 'ascendancyPassivePopup' in p.classes()
                r.update(popup_record_id=popupid(p) if p else None,expression_ids=exprids if main else [],
                    context='main_ascendancy_popup' if main else 'embedded_additional_popup' if p else 'page_context')
                if area in ('hover_links','language_links'):r.update(url=urljoin(url,node.attrs.get('href','')),hover_url=node.attrs.get('data-hover'))
                if area=='svg_elements':r['interpretation']='source_drawing_only_not_allocation_rule'
                n[area].append(r);page['record_ids'][area].append(r['record_id'])
                if area=='language_links' and '/us/' in r['url']:
                    n['scopes']['english_candidates'].append(dict(url=r['url'],source_page_id=pid,language_link_id=r['record_id'],status='not_collected',previous_local_source=previous.get(r['url'])))
        if not tables:n['followups'].append(dict(kind='structure_unconfirmed',page_id=pid,status='identifier_table_absent',reason='클래스 맥락; 패시브 상세로 승격하지 않음'))
        # 겹치지 않는 가장 바깥 표/팝업/효과를 참조하고 나머지 HTML 조각을 유지한다.
        spans=[r for area in ('expressions','popups','effects') for r in n[area] if r['page_id']==pid]
        end=0
        for r in sorted(spans,key=lambda r:(r['raw']['character_start'],-r['raw']['character_end'])):
            a,b=r['raw']['character_start'],r['raw']['character_end']
            if a<end:continue
            page['html_parts'].append(dict(literal=html[end:a]));page['html_parts'].append(dict(record_ref=r['record_id']));end=b
        page['html_parts'].append(dict(literal=html[end:]));n['pages'].append(page)
    return n

def indexes(n):
    result={k:defaultdict(list) for k in ('page_url','source_row','poe2db_id','hash','korean_title','popup_type','official_pointer')}
    for p in n['pages']:
        result['page_url'][p['source']['request_url']].append(p['record_id'])
        for row in p['source']['source_row_ids']:result['source_row'][row].append(p['record_id'])
    for r in n['source_rows']:result['korean_title'][r['korean_title']].append(r['source_row_id'])
    for r in n['expressions']:
        for x in r['poe2db_ids']:result['poe2db_id'][x].append(r['record_id'])
        for x in r['passive_skills_hashes']:result['hash'][x].append(r['record_id'])
    for r in n['popups']:result['popup_type'][r['popup_type']].append(r['record_id'])
    for r in n['official_links']:
        for x in r['candidates']:result['official_pointer'][x['pointer']].append(r['expression_id'])
    return {k:dict(v) for k,v in result.items()}

def write(n,out):
    c.save(out/'normalized.json',n);c.save(out/'index.json',indexes(n));c.save(out/'official_links.json',dict(official_source=n['official_source'],links=n['official_links']))
    c.save(out/'unresolved.json',dict(status='AUDITED_PARTIAL',items=n['followups'],english_candidates=n['scopes']['english_candidates'],
        global_unconfirmed=['효과 동일성','버전 동일성','인게임 검증','SVG 배분 규칙','부여 스킬 Corpus 안정 ID','영어 전수/hover 미수집']))
    lines=['# 저장 한국어 전직 상세 정규화','','AUDITED_PARTIAL · PoE2DB version_unconfirmed · 공식 commit_labeled_0.5.5','',
        '출처 레코드 수이며 게임 노드 수가 아니다. 한국어 원문·본 전직 팝업·추가 팝업을 분리한다.','']
    lines += [f'- {a}: {len(n[a]):,}' for a in ('source_rows','pages',*AREAS,'official_links')]
    lines += ['', '## 분류와 상태','',str(dict(Counter(r['role'] for r in n['popups']))),str(dict(Counter(r['status'] for r in n['official_links']))),'',
              '영어 후보는 not_collected. 기존 영어 원문은 previous_local_source만 참조한다. Abyssal Lich는 structure_unconfirmed, 38813은 hash_only_match다.',
              '본 표현과 추가 팝업의 관계는 HTML 포함 위치와 명시 popup class에 근거한 문서 관계이며 게임 동일성 판정이 아니다.','', '## 인덱스 제목 행','']
    lines += [f"- {r['card_order']}: {r['korean_title']} · {r['detail_url']} · `{r['source_row_id']}`" for r in n['source_rows']]
    (out/'INDEX.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',type=c.Path,default=OUT);a=p.parse_args()
    n=normalize();write(n,a.output);print(json.dumps(dict(status='PASS',counts={k:len(n[k]) for k in ('pages','source_rows',*AREAS)},popup_roles=dict(Counter(r['role'] for r in n['popups'])),links=dict(Counter(r['status'] for r in n['official_links']))),ensure_ascii=False))

if __name__=='__main__':main()
