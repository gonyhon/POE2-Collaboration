"""저장 한국어 Modifiers 출처 행 조회. 원문/정규화/DB 쓰기와 웹 요청 없음."""
import html
import json
import re
from collections import defaultdict
from functools import lru_cache
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import normalize_modifier_pilot as p

PATH=p.ROOT/'derived/modifier_pages/normalized.json'
NOTICE='저장 한국어 페이지 조회 · AUDITED_PARTIAL · version_unconfirmed. 효과/버전 동일성·레벨 의미·인게임 적용 미확정. 가중치는 제작 확률이 아닙니다. 영어 미수집, 문장별 stat 대응 미확정.'
LABELS={'linked':'정상 연결된 검색 결과','linked_with_errors':'정상 결과와 저장 자료 연결 오류',
        'not_found':'일치하는 저장 자료 없음','filtered_out':'현재 필터에 해당하는 결과 없음',
        'invalid_filter':'잘못된 필터값','link_validation_failed':'저장 자료는 발견했지만 연결 검증 실패'}

class Text(HTMLParser):
    def __init__(self,value):
        super().__init__(convert_charrefs=True);self.parts=[];self.feed(value);self.close()
    def handle_data(self,text):self.parts.append(text)
    def handle_starttag(self,tag,attrs):
        if tag in {'br','p','div','li','tr'}:self.parts.append('\n')
    def handle_endtag(self,tag):
        if tag in {'p','div','li','tr'}:self.parts.append('\n')
def plain(value):
    if isinstance(value,str):return ''.join(Text(value).parts).strip()
    return json.dumps(value,ensure_ascii=False)
def escape(value):
    return re.sub(r'([\\`*_{}\[\]()#+.!|>~-])',r'\\\1',html.escape(str(value),quote=False))
def code(value):
    text=json.dumps(value,ensure_ascii=False,indent=2);fence='`'*(max([len(x) for x in re.findall(r'`+',text)]+[2])+1)
    return fence+'json\n'+text+'\n'+fence
def slug(url):return unquote(urlsplit(url).path.rstrip('/').split('/')[-1])

class Store:
    def __init__(self,data=None):
        self.data=p.read(PATH) if data is None else data
        self.pages={};self.sources={};self.members=defaultdict(list);self.byid=defaultdict(list)
        self.rels=defaultdict(list);self.issues=defaultdict(list);self.exact=defaultdict(set);self.texts=[];self.cache={}
        self.id_groups={g['mod_id']:g for g in self.data.get('id_groups',[])};self.id_members=defaultdict(list)
        self.duplicate_pages=set();self.duplicate_sources=set();self.page_values=defaultdict(set);self.categories=set()
        for src in self.data['sources']:
            sid=src['source_id']
            if sid in self.sources:self.duplicate_sources.add(sid)
            self.sources[sid]=src
        for page in self.data['pages']:
            pid=page['page_id']
            if pid in self.pages:self.duplicate_pages.add(pid)
            self.pages[pid]=page
            for value in (pid,page['url'],slug(page['url'])):self.page_values[value.casefold()].add(pid)
            for cat in page['categories']:
                self.categories.add(cat['category'])
                for ordinal,rid in enumerate(cat['source_row_ids']):self.members[rid].append((pid,cat['category'],ordinal))
        for rel in self.data['relationships']:self.rels[rel['source_row_id']].append(rel)
        for issue in self.data['unresolved']:
            ref=issue.get('reference')
            if isinstance(ref,str):self.issues[ref].append(issue)
        self.rows=list(self.data['rows'])
        # 페이지 배열에 존재하지만 본문이 없는 출처 행도 검색 시 오류로 설명한다.
        present={r['source_row_id'] for r in self.rows}
        for rid in self.members:
            if rid not in present:self.rows.append({'source_row_id':rid,'raw_value':{},'_missing':True})
        for i,row in enumerate(self.rows):
            rid=row['source_row_id'];self.byid[rid].append(i)
            contexts=self.contexts(row);terms={rid};raw=row.get('raw_value',{});ident=row.get('identification',{})
            terms.update(e['value'] for e in ident.get('evidence',[]) if isinstance(e.get('value'),str))
            for mid in sorted({e['value'] for e in ident.get('evidence',[])}):self.id_members[mid].append(rid)
            if isinstance(raw,dict) and isinstance(raw.get('Code'),str):terms.add(raw['Code'])
            terms.update(a['url'] for a in ident.get('name_links',[]) if a.get('url'))
            for rel in self.rels[rid]:terms.update(rel.get('item_urls',[]))
            for pid,_,_ in contexts:
                page=self.pages.get(pid)
                if page:terms.update((pid,page['url'],slug(page['url'])))
            for term in terms:self.exact[term.casefold()].add(i)
            name=plain(raw.get('Name','')) if isinstance(raw,dict) else ''
            effect=plain(raw.get('str','')) if isinstance(raw,dict) else ''
            self.texts.append((name.casefold(),effect.casefold()))
        self.counts={'source_rows':len(self.data['rows']),'pages':len(self.pages),'categories':len(self.categories),
                     'distinct_explicit_ids':len({e['value'] for row in self.data['rows'] for e in row.get('identification',{}).get('evidence',[])})}

    def contexts(self,row):
        found=self.members.get(row['source_row_id'],[])
        return found or [(row.get('page_id'),row.get('category'),row.get('ordinal'))]

    def errors(self,i):
        if i in self.cache:return self.cache[i]
        row=self.rows[i];rid=row['source_row_id'];errors=[]
        def check(ok,message):
            if not ok:errors.append(message)
        try:
            check(not row.get('_missing'),'페이지에 기재된 출처 행 본문 없음')
            check(len(self.byid[rid])==1,'출처 행 ID 중복')
            members=self.members.get(rid,[]);check(len(members)==1,'출처 행의 페이지/category 연결 없음 또는 중복')
            if not members:raise ValueError('원래 페이지 배열 위치 없음')
            pid,cat,ordinal=members[0];page=self.pages[pid];src=self.sources[page['source_id']]
            check(isinstance(page.get('context'),dict),'페이지 맥락 객체 누락')
            check(all(isinstance(src.get(k),str) and src[k] for k in ('request_url','final_url','collected_at','local_path')),'출처 URL/수집 시각/로컬 경로 누락')
            check(pid not in self.duplicate_pages and src['source_id'] not in self.duplicate_sources,'페이지/출처 ID 중복')
            check(row['page_id']==pid and row['category']==cat and row['ordinal']==ordinal,'행과 페이지/category/순번 불일치')
            expected=f'{pid}:{p.pointer(cat,ordinal)}';check(rid==expected,'출처 행 ID와 JSON 위치 불일치')
            location=dict(source_id=page['source_id'],local_path=src['local_path'],view_index=page['view_index'],json_pointer=p.pointer(cat,ordinal),character_start=page['character_start'],character_end=page['character_end'])
            check(row['source']==location,'출처 행 원문 위치 불일치')
            check(page['url']==src['request_url'],'페이지와 출처 URL 불일치')
            raw=row['raw_value'];ident=p.identifiers(raw,cat,page['url']) if isinstance(raw,dict) else {'status':'unsupported_row_type','evidence':[],'mod_id':None,'name_links':[]}
            check(row['identification']==ident,'명시 ID/Name 링크 근거 불일치')
            for mid in {e['value'] for e in ident['evidence']}:
                ids=self.id_members[mid]
                expected_group=dict(mod_id=mid,source_row_ids=ids,status='multiple_source_rows' if len(ids)>1 else 'single_source_row',identity_status='multiple_candidates' if len(ids)>1 else 'id_string_only')
                check(self.id_groups.get(mid)==expected_group,'명시 ID의 출처 행 후보 그룹 연결 불일치')
            urls=sorted({a['url'] for a in ident['name_links']});rels=self.rels[rid]
            required=cat in ('essence','perfect_essence') or bool(urls)
            check(len(rels)==int(required),'같은 행의 아이템 링크 관계 누락/중복/추가')
            for rel in rels:
                if cat in ('essence','perfect_essence'):
                    kind=('alloy' if raw.get('IsAlloy') is True else 'essence')+'_item_class_mod'
                    status='source_listed' if ident['status']=='explicit_id' and len(urls)==1 else 'link_unconfirmed'
                else:kind='item_link_category_expression';status='source_listed'
                expected=dict(source_row_id=rid,page_id=pid,category=cat,source=location,type=kind,status=status,
                              item_urls=urls,item_link_evidence=ident['name_links'],explicit_evidence=ident['evidence'],mod_id=ident['mod_id'],class_context=page['context'].get('baseitem'),
                              version_status='version_unconfirmed',effect_equivalence='unconfirmed',in_game_validation='unverified')
                check(all(rel.get(k)==v for k,v in expected.items()),'관계 근거/타입/class/상태 불일치')
            check(src.get('version_status')=='version_unconfirmed' and bool(src.get('collected_at')),'출처 버전/수집 시각 누락 또는 불일치')
        except (KeyError,TypeError,ValueError,IndexError) as exc:errors.append('연결 구조 확인 실패: '+str(exc))
        self.cache[i]=errors;return errors

    def search(self,text,page=None,category=None,limit=30):
        result=dict(query=text,status='AUDITED_PARTIAL',search_status='not_found',notice_ko=NOTICE,
                    version_status='version_unconfirmed',english_status='not_collected',counts=self.counts,
                    filters=dict(page=page,category=category,policy='같은 출처 행에서 AND. 필터 밖 진단 제외. 범위 식별 불가 진단은 별도 보존. limit은 표시만 제한.'),
                    matched_before_filters=0,matched_in_scope=0,total=0,returned=0,omitted=0,results=[],diagnostics=[],diagnostics_omitted=0)
        invalid=[]
        if page is not None and page.casefold() not in self.page_values:invalid.append({'filter':'page','value':page,'message_ko':'저장 페이지 URL/slug/page_id가 아닙니다.'})
        if category is not None and category not in self.categories:invalid.append({'filter':'category','value':category,'message_ko':'저장 category가 아닙니다.'})
        if not isinstance(limit,int) or limit<1:invalid.append({'filter':'limit','value':limit,'message_ko':'양수가 필요합니다.'})
        if invalid:result.update(search_status='invalid_filter',filter_errors=invalid);return result
        q=text.casefold();exact_rows=self.byid.get(text)
        if exact_rows is not None:matches=list(exact_rows)
        elif text=='*':matches=list(range(len(self.rows)))
        else:matches=sorted(self.exact.get(q,set())|{i for i,parts in enumerate(self.texts) if q and any(q in part for part in parts)})
        result['matched_before_filters']=len(matches);selected=[]
        for i in matches:
            row=self.rows[i];contexts=self.contexts(row)
            scope_known=all(pid in self.pages and cat in self.categories for pid,cat,_ in contexts)
            passed=any((page is None or pid in self.page_values[page.casefold()]) and (category is None or cat==category) for pid,cat,_ in contexts)
            if not passed and scope_known:continue
            result['matched_in_scope']+=int(passed)
            errors=self.errors(i)
            if not scope_known:errors=errors+['필터 범위 연결을 식별할 수 없음']
            if errors:
                result['diagnostics'].append(dict(status='link_validation_failed',source_row_id=row['source_row_id'],
                    scope='in_filter' if scope_known else 'scope_unconfirmed',messages_ko=errors,
                    stored_source=row.get('source'),stored_contexts=contexts));continue
            selected.append(i)
        result['total']=len(selected)
        for i in selected[:limit]:
            row=self.rows[i];page_record=self.pages[row['page_id']];src=self.sources[page_record['source_id']]
            related_issues=self.issues[row['source_row_id']]+[x for x in self.issues[page_record['page_id']] if 'category' not in x or x['category']==row['category']]
            result['results'].append(dict(row,
                source_record={k:v for k,v in src.items() if k not in ('language_links','source_links','page_contexts')},
                page_context={k:v for k,v in page_record.items() if k!='categories'},
                relationships=self.rels[row['source_row_id']],interpretation_diagnostics=related_issues,
                explicit_id_groups=[self.id_groups[mid] for mid in sorted({e['value'] for e in row['identification']['evidence']})],
                display={'name':plain(row['raw_value']['Name']) if isinstance(row['raw_value'],dict) and 'Name' in row['raw_value'] else None,
                         'effect':plain(row['raw_value']['str']) if isinstance(row['raw_value'],dict) and 'str' in row['raw_value'] else None},
                linkage_status='linked',version_status='version_unconfirmed',effect_equivalence='unconfirmed',in_game_validation='unverified',
                effect_channel='bonded' if row['category']=='bonded' else ('ordinary' if row['category']=='socketable' else 'source_category'),
                relationship_notice_ko='관계는 사이트 행 기재 또는 단순 링크입니다. 부여·장착·효과 동일성을 확정하지 않습니다.',
                interpretation_notice_ko=NOTICE))
        result['returned']=len(result['results']);result['omitted']=result['total']-result['returned']
        result['search_status']=('linked_with_errors' if result['diagnostics'] else 'linked') if selected else ('link_validation_failed' if result['diagnostics'] else ('filtered_out' if matches else 'not_found'))
        return result

def render(result):
    lines=['# 저장 한국어 Modifiers 조회','',NOTICE,'',LABELS[result['search_status']],
           f"전체 정상 결과 {result['total']} / 표시 {result['returned']} / 생략 {result['omitted']}",
           f"검색 일치 {result['matched_before_filters']} / 필터 안 일치 {result['matched_in_scope']} / 연결 오류 {len(result['diagnostics'])} (진단 생략 0)"]
    for error in result.get('filter_errors',[]):lines+=['',escape(error['message_ko']),code(error)]
    for entry in result['results']:
        lines+=['','## 출처 행',escape(entry['source_row_id']),
                '원문 이름: '+('표기 없음' if entry['display']['name'] is None else escape(entry['display']['name']) or '빈 문자열'),
                '효과: '+('표기 없음' if entry['display']['effect'] is None else escape(entry['display']['effect']) or '빈 문자열'),
                '원래 category: '+escape(entry['category'])+' / 효과 채널: '+{'bonded':'Bonded 효과','ordinary':'일반 효과','source_category':'원래 분류 유지'}[entry['effect_channel']],
                '명시 ID 및 근거 (Name과 구분):',code(entry['identification'])]
        lines+=['같은 ID의 출처 행 후보 그룹 (표현 동일성 미확정):',code(entry['explicit_id_groups'])]
        raw=entry['raw_value']
        for key in ('Level','reqlvl'):
            lines+=['원래 '+key+' (의미 미확정):',code(raw[key]) if isinstance(raw,dict) and key in raw else '표기 없음 (0으로 해석하지 않음)']
        lines+=['class/attr/tags 맥락 (전체 context는 JSON에 보존):',code({k:v for k,v in entry['page_context']['context'].items() if k in ('baseitem','opt')}),
                '출처 URL: '+escape(entry['source_record']['request_url']),
                '최종 URL: '+escape(entry['source_record']['final_url']),
                '수집 시각: '+escape(entry['source_record']['collected_at']),
                '버전: version_unconfirmed · 효과 동일성 미확정 · 인게임 적용 미검증',
                '로컬 원문 위치:',code(entry['source']),
                '원문 필드 전체 (빈 값/원문 순서 유지):',code(raw),
                '관계 타입과 원문 근거 (단순 링크는 부여 확정 아님):',code(entry['relationships']),
                '해석 미확정 상태:',code(entry['interpretation_diagnostics'])]
    if result['diagnostics']:lines+=['','## 연결 오류 — 표시 제한과 무관하게 전부 표시',code(result['diagnostics'])]
    return '\n\n'.join(lines)+'\n'

@lru_cache(maxsize=1)
def stored():return Store()
def query(text,page=None,category=None,limit=30,json_output=False):
    try:result=stored().search(text,page,category,limit)
    except (OSError,ValueError,KeyError,TypeError) as exc:
        result=dict(query=text,status='AUDITED_PARTIAL',search_status='link_validation_failed',notice_ko=NOTICE,version_status='version_unconfirmed',
                    matched_before_filters=0,matched_in_scope=0,total=0,returned=0,omitted=0,results=[],diagnostics=[dict(status='link_validation_failed',scope='dataset',message_ko='저장 자료 읽기/구조 검증 실패: '+str(exc))],diagnostics_omitted=0)
    return json.dumps(result,ensure_ascii=False,indent=2) if json_output else render(result)
