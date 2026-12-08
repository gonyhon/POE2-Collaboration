"""검토된 고유 상세 collection을 읽는 페이지 수준 조회 어댑터. 네트워크/DB 쓰기 없음."""
from functools import lru_cache
from urllib.parse import urljoin
import json
from unique_reference import ROOT, load, canon
from collect_supported_by import DOM
COLLECTION=ROOT/'collections/poe2db_unique_details/normalized.json'
NOTICE='저장된 PoE2DB 추가 live 상세 자료. 출처 행과 URL의 페이지 수준 연결이며 표현 동일성·고유 내부 ID·계산 조건·공식 영문명 대조는 미확정입니다. 표기 없음은 게임상 0이 아닙니다.'
FIELD_LABELS={'itemName':'이름','typeLine':'베이스 표기','property':'표시 속성','requirements':'요구사항','implicitMod':'Implicit','explicitMod':'고유 옵션','mutatedMod':'변이 옵션'}

@lru_cache(maxsize=1)
def data():return load(COLLECTION)

class Lookup:
    def __init__(self, corpus=None):
        self.data=data() if corpus is None else corpus
        self.pages={};self.outcomes={}
        for p in self.data['pages']:self.pages.setdefault(p['source']['requested_url'],[]).append(p)
        for o in self.data['candidate_outcomes']:self.outcomes.setdefault(o['candidate']['page_url'],[]).append(o)
    def connect(self,g):
        outcomes=self.outcomes.get(g['page_url'],[])
        if len(outcomes)!=1:return None,None,'후보 URL 연결 없음 또는 복수 후보'
        o=outcomes[0];c=o['candidate']
        if c['group_id']!=g['group_id'] or sorted(c['source_rows'])!=sorted(g['source_row_ids']):return o,None,'출처 행 또는 그룹 식별자 불일치'
        if sorted(x['source_row']['row_id'] for x in o['source_row_links'])!=sorted(g['source_row_ids']):return o,None,'행 연결 근거 불일치'
        if o['normalized_page_url']!=g['page_url']:return o,None,'정규화 페이지 URL 불일치'
        pages=self.pages.get(g['page_url'],[])
        if len(pages)!=1:return o,None,'정규화 페이지 없음 또는 복수 후보'
        p=pages[0]
        if p.get('candidate_source')!=c:return o,None,'정규화 출처 후보 불일치'
        return o,p,None
    @lru_cache(maxsize=None)
    def searchable_pages(self,url):
        # 탐색은 저장 원문의 존재만 확인한다. 정상 연결 반환에는 connect()가 필수다.
        entries=[]
        for p in self.pages.get(url,[]):
            entries.append((p,{'scope':'primary_page','url':url}))
            related=self.related(p)
            entries.extend((x['page'],{'scope':'related_language_page','link':x['link_evidence']}) for x in related['related_language_pages'])
            entries.extend((x['page'],{'scope':'base_source_page','link':x['link_evidence']}) for x in related['base_source_pages'])
        return entries
    def additional_matches(self,ref,text,dataset=None):
        from unique_reference import find
        q=canon(text);is_id=':popup:' in text
        initial={g['group_id'] for g in find(ref,text)} if not is_id else set()
        hits=[];diagnostics=[];evidence={};seen_stored=False;excluded=[];matching_groups=0
        def popups(page):
            return page.get('popups',page.get('unique_displays',[])+page.get('base_displays',[])+page.get('related_source_popups',[]))
        def matched(v):
            if is_id:return text.strip()==v['source_representation_id']
            terms=[v['source_representation_id']]+[x['text'] for x in v.get('unlabelled_footer_text',[])]+[f['text'] for f in v['fields'] if f['field']=='itemName']
            return bool(q) and any(q in canon(t) for t in terms)
        stored=[{'source':p['source'],'popup_id':v['source_representation_id'],'line':v['line']} for ps in self.pages.values() for p in ps for v in p['popups'] if matched(v)]
        for g in ref['groups']:
            found=[];seen=set()
            for p,path in self.searchable_pages(g['page_url']):
                for v in popups(p):
                    key=(p['source']['requested_url'],v['source_representation_id'])
                    if matched(v) and key not in seen:
                        seen.add(key);found.append({'source':p['source'],'popup_id':v['source_representation_id'],'line':v['line'],'search_path':path,'scope':'검색 관련성만 확인. 게임 아이템/표현 동일성 미확정'})
            if g['group_id'] in initial:found.append({'scope':'기존 snapshot 이름/식별자 검색','group_id':g['group_id'],'source_rows':g['source_row_ids']})
            if not found:continue
            seen_stored=True
            matching_groups+=1
            if dataset and dataset not in g['categories']:
                excluded.append({'group_id':g['group_id'],'categories':g['categories'],'status':'filtered_out','connection_validation':'not_evaluated_outside_filter'})
                continue
            _,_,error=self.connect(g)
            if error:diagnostics.append({'group_id':g['group_id'],'page_url':g['page_url'],'error':error,'evidence':found,'status':'link_validation_failed'})
            else:hits.append(g);evidence[g['group_id']]=found
        if stored and not seen_stored:
            diagnostics.append({'status':'link_validation_failed','error':'일치 저장 팝업은 있으나 선택 범위에서 조회 그룹 연결을 검증할 수 없음','evidence':stored})
        status=('linked_with_errors' if diagnostics else 'linked') if hits else ('link_validation_failed' if diagnostics else ('filtered_out' if excluded else 'not_found'))
        return {'matches':hits,'diagnostics':diagnostics,'evidence':evidence,'status':status,
                'filter':{'dataset':dataset,'matching_groups_before_filter':matching_groups,'excluded_groups':excluded,
                    'policy_ko':'분류가 확인된 필터 밖 그룹은 연결 검증하지 않으며 손상 진단도 포함하지 않음. 분류할 그룹이 없는 저장 팝업의 연결 오류는 진단 유지. --limit은 통과 그룹의 표시만 제한.'}}
    def view(self,p):
        result={k:v for k,v in p.items() if k not in ['popups','candidate_source']}
        result['unique_displays']=[v for v in p['popups'] if v['role']=='unique_display']
        result['base_displays']=[v for v in p['popups'] if v['role']=='base_display']
        result['related_source_popups']=[v for v in p['popups'] if v['role'] not in ['unique_display','base_display']]
        result['shown_popup_count']=len(p['popups']);result['total_popup_count']=len(p['popups'])
        result['notice_ko']=NOTICE
        return result
    def get(self,g):
        o,p,error=self.connect(g)
        result={'version':'version_unconfirmed','status':'AUDITED_PARTIAL','notice_ko':NOTICE,
            'page_link_status':'link_unconfirmed' if error else 'page_source_only',
            'page_link_evidence':o,'link_error':error,'representation_link_status':'link_unconfirmed',
            'unique_internal_id_status':'link_unconfirmed','calculation_status':'interpretation_unconfirmed',
            'official_english_status':'link_unconfirmed','primary_page':self.view(p) if p else None,
            'historical_official_english_evidence':self.data.get('official_english_evidence'),
            'related_language_pages':[],'base_source_pages':[]}
        if not p:return result
        result.update(self.related(p))
        return result
    def related(self,p):
        result={'related_language_pages':[],'base_source_pages':[]}
        # A stored page hyperlink is evidence of navigation only, not language/variant equivalence.
        raw=(ROOT/p['source']['path']).read_text(encoding='utf-8')
        linked={}
        for node in DOM(raw).root.walk():
            href=node.a.get('href')
            if node.tag=='a' and href:
                url=urljoin(p['source']['requested_url'],href)
                if '/us/' in url and url in self.pages and len(self.pages[url])==1 and self.pages[url][0].get('candidate_source') is None:
                    linked[url]={'href':href,'line':node.line,'from_source':p['source'],'scope':'실제 저장 페이지 탐색 링크. 언어/표현 동일성 미확정'}
        supplemental=[]
        for url,evidence in linked.items():
            target=self.pages[url][0]
            if not any(x['role']=='unique_display' for x in target['popups']):continue
            supplemental.append(target)
            result['related_language_pages'].append({'link_evidence':evidence,'page':self.view(target)})
        bases={}
        for source in [p]+supplemental:
            for row in source['base_links']:
                for link in row['links']:
                    url=urljoin(source['source']['requested_url'],link.get('href',''))
                    targets=self.pages.get(url,[])
                    if len(targets)!=1 or not targets[0]['base_metadata']:continue
                    entry=bases.setdefault(url,{'page':self.view(targets[0]),'link_evidence':[],'representation_link_status':'link_unconfirmed'})
                    entry['link_evidence'].append({'from_source':source['source'],'table_row':row,'scope':'페이지 BaseType 직접 링크. 모든 고유 팝업에 상속하지 않음.'})
        result['base_source_pages']=list(bases.values())
        result['base_source_status']='직접 링크로 연결된 저장 베이스 자료' if bases else '연결 가능한 저장 베이스 상세 없음; 기본 수치 0이 아님'
        return result

def render(detail):
    out=['','## 추가 live 상세 자료 — 기존 snapshot·0.5 baseline과 별도','',NOTICE,
         'AUDITED_PARTIAL · version_unconfirmed',
         '페이지 연결: '+detail['page_link_status']+' · 표현 연결: 미확정 · 고유 내부 ID: 미확정 · 계산 조건: 미확정 · 공식 영문명 대조: 미확정']
    if detail['link_error']:return '\n'.join(out+['연결 실패: '+detail['link_error']])+'\n'
    out+=['연결 근거: 저장 source row '+', '.join(detail['page_link_evidence']['candidate']['source_rows'])+' 및 정확한 요청 URL·그룹 ID 일치.']
    out+=['과거 공식 영문 사용 확인(현행 표현 연결과 별도): '+json.dumps(detail['historical_official_english_evidence'],ensure_ascii=False)]
    def page(p,title):
        s=p['source'];path=(ROOT/s['path']).as_posix()
        out.extend(['',f'### {title}',f'요청 URL: {s["requested_url"]}',f'최종 URL: {s["final_url"]}',
            f'수집: {s["collected_at"]} · 응답: {s["response_status"]} · version_unconfirmed',
            f'원문: [{s["path"]}]({path}) · SHA-256: {s["sha256"]}',
            '추출 상태: '+p['status']+' · '+p['source_row_linkage'],
            f'팝업 전체 {p["total_popup_count"]}개 / 표시 {p["shown_popup_count"]}개. 생략 없음.',
            '필드 상태: '+json.dumps(p['field_status'],ensure_ascii=False),
            '영문 표기: '+json.dumps(p['english_name'],ensure_ascii=False),
            '고유 내부 ID: '+json.dumps(p['unique_internal_id'],ensure_ascii=False)])
        for key,label in [('unique_displays','고유 표시 원문 — 게임 표현 동일성 미확정'),('base_displays','베이스 기본 표시 원문'),('related_source_popups','관련 원문 — 고유 아이템 표현에 합산하지 않음')]:
            out.extend(['',f'#### {label} ({len(p[key])}개)',''])
            for v in p[key]:
                out.extend([f'출처 표현 `{v["source_representation_id"]}` · 역할 `{v["role"]}` · [원문 {v["line"]}행]({path}:{v["line"]})',
                    v['calculation_status'],v['quality_context'],''])
                for f in v['fields']:
                    out.append(f'- **{FIELD_LABELS.get(f["field"],f["field"])}**: {f["text"]} (원문 {f["line"]}행)')
                    if f['field']=='property':out.append('  표시 성격: '+f.get('display_kind',v['role'])+' · '+f.get('calculation_context','해석 미확정'))
                out.extend(['','전체 팝업 원문(조건·미분류 문구 포함): '+v['text'],''])
        for key,label in [('cultivated_rows','Cultivated 출처 행'),('mutation_comparison_rows','별도 변이 옵션 비교 행'),('unclassified_mutated_blocks','미분류 변이 블록')]:
            out.extend(['',f'#### {label} ({len(p[key])}개)',''])
            for row in p[key]:out.append(f'- [원문 {row["line"]}행]({path}:{row["line"]}): {row["text"]}')
        out.extend(['','#### 개별 아이템 예시 — 일반 수치에 복사하지 않음',''])
        for e in p['embedded_item_examples']:
            out.extend([f'[원문 {e["line"]}행]({path}:{e["line"]}) · '+e['limit'],'```json',json.dumps(e['value'],ensure_ascii=False,indent=2),'```'])
        if not p['embedded_item_examples']:out.append('저장 페이지에 개별 예시 표기 없음. 0을 뜻하지 않음.')
    page(detail['primary_page'],'후보 URL에 연결된 상세 페이지')
    for related in detail['related_language_pages']:
        out.extend(['','언어 보충 근거: '+json.dumps(related['link_evidence'],ensure_ascii=False)])
        page(related['page'],'관련 영문 원문 — 동일 표현으로 합치지 않음')
    out.extend(['','### 별도 베이스 자료',detail['base_source_status']])
    for base in detail['base_source_pages']:
        out.extend(['','베이스 연결 근거: '+json.dumps(base['link_evidence'],ensure_ascii=False),
            '베이스 Metadata (고유 내부 ID가 아님): '+json.dumps(base['page']['base_metadata'],ensure_ascii=False)])
        page(base['page'],'저장 베이스 페이지 — 고유/개별 예시와 분리')
    return '\n'.join(out)+'\n'
