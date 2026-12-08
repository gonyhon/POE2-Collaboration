"""저장된 Supported By 관찰 자료의 읽기 전용 조회. DB·수집 파일은 쓰지 않는다."""
from collections import defaultdict
from functools import lru_cache
import json
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
COLLECTION = ROOT / 'collections/poe2db_supported_by'
MEANING = 'PoE2DB의 Supported By 목록에 기재된 지원 관계입니다. 인게임 장착 가능 및 실제 효과는 미검증입니다.'
LIMITATION = '이름·slug 검색은 페이지 수준 후보입니다. source_tab_order는 원문 탭 순서 연결이며 Corpus 내부 효과 동일성이나 인게임 적용 확정이 아닙니다.'
LABELS = {'source_tab_order':'원문 탭 순서 근거만 확보', 'unresolved':'변형 연결 미확정',
          'unconfirmed':'미확정', 'success':'목록 추출 성공', 'list_absent':'해당 변형의 Supported By 목록 없음',
          'explicit_empty':'원문에 명시된 빈 목록', 'parse_failure':'파싱 실패', 'fetch_failure':'수집 실패',
          'not_attempted_circuit_breaker':'오류 중단으로 미수집', 'version_unconfirmed':'버전 미확정'}

def load(path): return json.loads(path.read_text(encoding='utf-8'))
def slug(url): return unquote(urlsplit(url).path.rstrip('/').split('/')[-1]).casefold()

class Store:
    def __init__(self, root=COLLECTION):
        self.root=root
        self.manifest=load(root/'manifest.json')
        self.relations=load(root/'relations.json')['relations']
        self.reverse=load(root/'reverse_index.json')
        self.coverage=load(root/'variant_coverage.json')
        self.by_id={r['relation_id']:r for r in self.relations}
        self.by_section=defaultdict(list)
        reverse_expected=defaultdict(list)
        for r in self.relations:
            self.by_section[(r['page_url'],r['container_id'])].append(r)
            reverse_expected[r['support']['url']].append(r['relation_id'])
        if len(self.by_id)!=len(self.relations) or dict(reverse_expected)!=self.reverse:
            raise ValueError('정방향 관계와 역색인이 일치하지 않습니다. 확정 조회를 중단합니다.')
        self.support_names={r['support']['url']:r['support']['name'] for r in self.relations}

@lru_cache(maxsize=1)
def stored(): return Store()

def matching_groups(ref, text, dataset=None):
    from gem_reference import find
    return find(ref,text,dataset)

def support_urls(store, ref, text, dataset=None):
    from gem_reference import canonical
    groups=matching_groups(ref,text,dataset)
    # 한국어·영문 Corpus 명칭은 기존 검색을 재사용한다. URL 일치는 후보일 뿐이다.
    slugs={g['slug'].casefold() for g in groups if any(r['dataset'] in {'support_gems','lineage_supports'} for r in g['source_rows'])}
    exact=[u for u,n in store.support_names.items() if canonical(text) in {canonical(n),canonical(slug(u)),canonical(u)}]
    return sorted(set(exact or [u for u in store.reverse if slug(u) in slugs]))

def relation_view(r):
    # 역방향도 같은 원본 관계를 읽는다. 기존 상태를 덮어쓰지 않는다.
    unresolved=r['variant_linkage']=='unresolved'
    return {**r, 'meaning_ko':MEANING,
        'status_ko':{'version':LABELS.get(r['version'],r['version']),
            'corpus_link':LABELS.get(r['corpus_link']['status'],r['corpus_link']['status'])+' — 원본 후보 근거만 보존',
            'variant_linkage':LABELS.get(r['variant_linkage'],r['variant_linkage']),
            'equip_verification':'인게임 장착 미검증 ('+r['equip_verification']+')',
            'effect_verification':'인게임 효과 미검증 ('+r['effect_verification']+')'},
        'source_variant_candidate':r['variant'],
        'assigned_variant':None if unresolved else r['variant'],
        'assignment_scope_ko':'특정 변형에 확정 연결하지 않음' if unresolved else '수집 페이지 내부 목록 구분만 적용; Corpus 팝업에 확정 연결하지 않음',
        'corpus_skill_link':{'status':'page_candidate','explanation_ko':LIMITATION}}

def context(page, store):
    coverage=[v for v in store.coverage if v['page_url']==page['requested_url']]
    result={'page_url':page['requested_url'],'page_status':page['status'],
        'response':page.get('response'), 'version':'version_unconfirmed',
        'meaning_ko':MEANING,'corpus_link_status':'page_candidate',
        'corpus_link_explanation_ko':LIMITATION,
        'variants':[{**v,'explanation_ko':'해당 변형의 Supported By 목록이 없습니다. 장착 불가나 관련 정보 전체 부재를 뜻하지 않습니다.' if v['list_status']=='list_absent' else '원문 목록 컨테이너 확보; 내부 효과 동일성·인게임 적용 미확정'} for v in coverage],
        'follow_up_sources':[]}
    if slug(page['requested_url'])=='unleash' and page.get('response'):
        # 저장 HTML만 읽어 제목/위치를 확인한다. Supported Gem 행을 관계로 추출하지 않는다.
        from collect_supported_by import DOM
        path=ROOT/page['response']['local_path']
        for n in DOM(path.read_text(encoding='utf-8')).root.walk():
            if n.tag in {'h4','h5'} and n.text().startswith('Supported Gem /'):
                result['follow_up_sources'].append({'header_original':n.text(),'source_path':page['response']['local_path'],
                    'line':n.line,'url':page['response']['final_url'],'collected_at':page['response']['collected_at'],
                    'version':'version_unconfirmed','status':'not_imported',
                    'explanation_ko':'후속 대조 출처입니다. Supported By와 다른 목록이며 이번 관계에 추가하지 않았습니다.'})
    return result

def lookup(ref, text, direction, dataset=None, page_limit=30, relation_limit=20, skill_id=None, support=None, store=None):
    store=store or stored()
    if relation_limit<1 or page_limit<1: raise ValueError('표시 개수는 1 이상이어야 합니다.')
    groups=matching_groups(ref,text,dataset)
    slugs={g['slug'].casefold() for g in groups}
    pages=[p for p in store.manifest['pages'] if slug(p['requested_url']) in slugs or
           any(v['identity'].get('Id')==text for v in p.get('variants',[])) or p['requested_url']==text]
    times=sorted(p['response']['collected_at'] for p in store.manifest['pages'] if p.get('response',{}).get('collected_at'))
    result={'query':text,'direction':direction,'status':'AUDITED_PARTIAL','version':'version_unconfirmed',
        'meaning_ko':MEANING,'limitations_ko':[LIMITATION,'0.5 baseline과 별도 자료입니다. 추천 보조젬 목록은 포함하지 않습니다.',
            '전체 수집·Corpus 연결·변형 연결이 불완전하면 그 상태가 우선입니다. 목록에서 관측되지 않음은 장착 불가가 아닙니다.'],
        'collection_coverage':{'candidate_count':store.manifest['candidate_count'],'recorded_pages':len(store.manifest['pages']),
            'collected_at_range':[times[0],times[-1]] if times else [],
            'manifest_path':'collections/poe2db_supported_by/manifest.json',
            'unresolved_pages':[{'url':p['requested_url'],'status':p['status']} for p in store.manifest['pages'] if p['status']!='success'],
        'corpus_link_status':'unconfirmed','equip_verification':'unconfirmed','effect_verification':'unconfirmed'},
        'filters':{'skill_id':skill_id,'support':support},'pages':[],'total_relations':0,'displayed_relations':0}
    if direction=='forward':
        selected_supports=support_urls(store,ref,support) if support else None
        result['support_filter_candidates']=selected_supports
        result['total_pages']=len(pages);result['displayed_pages']=min(len(pages),page_limit)
        for page in pages:
            p=context(page,store);p['sections']=[];p['page_total_relations']=0;p['page_displayed_relations']=0
            for section in page.get('sections',[]):
                rows=store.by_section[(page['requested_url'],section['container_id'])]
                unknown=section['variant_linkage']=='unresolved'
                if skill_id and not unknown and (section['variant'] or {}).get('identity',{}).get('Id')!=skill_id: continue
                if support: rows=[r for r in rows if r['support']['url'] in selected_supports]
                selected=rows[:relation_limit]
                s={k:v for k,v in section.items() if k!='entries'}
                s.update(assigned_variant=None if unknown else section['variant'],
                    source_variant_candidate=section['variant'],total_relations=len(rows),displayed_relations=len(selected),
                    omitted_relations=len(rows)-len(selected),relations=[relation_view(r) for r in selected],
                    explanation_ko='변형 연결 미확정 관계를 별도 보존합니다. --skill-id의 확정 결과가 아닙니다.' if unknown else '수집 페이지의 내부 식별자별 목록입니다. Corpus 팝업 확정 연결은 아닙니다.')
                if not rows:
                    s['observation_status']='not_observed'
                    s['explanation_ko']='연결 미확정 상태가 우선입니다. 지정 조합은 이 목록에서 관측되지 않음; 장착 불가로 해석하지 마세요.'
                p['sections'].append(s);p['page_total_relations']+=len(rows);p['page_displayed_relations']+=len(selected)
            result['total_relations']+=p['page_total_relations']
            if len(result['pages'])<page_limit:
                result['pages'].append(p);result['displayed_relations']+=p['page_displayed_relations']
        if not pages or (support and not selected_supports): result['query_status']='page_or_support_candidate_unresolved'
        elif not result['total_relations']: result['query_status']='not_observed_with_unconfirmed_linkage'
        else: result['query_status']='source_listed_with_unconfirmed_linkage'
        if skill_id:
            result['skill_id_found']=any(v['identity'].get('Id')==skill_id for p in pages for v in p.get('variants',[]))
    else:
        urls=support_urls(store,ref,text,dataset)
        result['support_page_candidates']=[{'url':u,'name_original':store.support_names[u],'status':'page_candidate'} for u in urls]
        rows=[store.by_id[rid] for u in urls for rid in store.reverse[u]]
        if skill_id: rows=[r for r in rows if r['variant_linkage']=='unresolved' or (r['variant'] or {}).get('identity',{}).get('Id')==skill_id]
        result['relations']=[relation_view(r) for r in rows[:relation_limit]]
        result['total_relations']=len(rows);result['displayed_relations']=len(result['relations'])
        result['pages']=[context(p,store) for p in pages[:page_limit]]
        result['total_pages']=len(pages);result['displayed_pages']=len(result['pages'])
        result['query_status']='source_listed_with_unconfirmed_linkage' if rows else 'not_observed_with_unconfirmed_linkage'
        if not urls: result['query_status']='support_candidate_unresolved'
        result['unresolved_variant_relations']=sum(r['variant_linkage']=='unresolved' for r in rows)
        result['unresolved_variant_notice_ko']='변형 연결 미확정 관계는 --skill-id 지정 시에도 별도 후보로 남습니다. 특정 변형의 확정 결과가 아닙니다.'
    result['omitted_relations']=result['total_relations']-result['displayed_relations']
    result['display_notice_ko']='생략된 관계가 없는 관계를 뜻하지 않습니다. --relation-limit과 --limit을 늘려 확인하세요.'
    return result

def render(data):
    md=[f'# 젬 지원 목록 {"정방향" if data["direction"]=="forward" else "역방향"} 조회: {data["query"]}', '',
        data['meaning_ko'], '', '**AUDITED_PARTIAL · version_unconfirmed · 인게임 장착·효과 미검증**', '',
        *data['limitations_ko'], '',
        f'필터에 해당하는 저장 관측 관계 {data["total_relations"]:,}개 / 표시 {data["displayed_relations"]:,}개 / 생략 {data["omitted_relations"]:,}개',
        data['display_notice_ko'],f'페이지 후보 {data["total_pages"]}개 중 {data["displayed_pages"]}개 표시',
        '조회 상태: '+{'page_or_support_candidate_unresolved':'페이지 또는 보조젬 후보 연결 미확정',
            'support_candidate_unresolved':'보조젬 후보 연결 미확정',
            'not_observed_with_unconfirmed_linkage':'연결 미확정; 목록에서 관측되지 않음',
            'source_listed_with_unconfirmed_linkage':'목록 관측; Corpus 연결 미확정'}[data['query_status']]]
    md += ['수집 전체 시각 범위: '+' ~ '.join(data['collection_coverage']['collected_at_range']),
           '검색 후보를 찾지 못한 경우 해당 항목의 출처 URL·변형 연결은 미확정입니다. 원문 요청 URL은 수집 manifest에 보존되어 있습니다.']
    if data['collection_coverage']['unresolved_pages']:
        md+=['수집 미해결 페이지가 있습니다: '+json.dumps(data['collection_coverage']['unresolved_pages'],ensure_ascii=False)]
    if data.get('skill_id_found') is False: md+=['요청한 내부 ID를 확인하지 못했습니다. 미확정 후보가 표시되더라도 확정 연결이 아닙니다.']
    if data.get('unresolved_variant_relations'):
        md += [f'변형 연결 미확정 관계: {data["unresolved_variant_relations"]}개. '+data['unresolved_variant_notice_ko']]
    for p in data['pages']:
        response=p.get('response') or {}
        md += ['', '## 페이지 후보: '+p['page_url'],p['corpus_link_explanation_ko'],
            f'수집: {response.get("collected_at","수집 시각 미확보")} · 출처: {response.get("final_url",p["page_url"])} · version_unconfirmed',
            '수집 상태: '+LABELS.get(p['page_status'],p['page_status'])]
        for v in p['variants']:
            if v['list_status']=='list_absent': md += [f'목록 없음: {v["variant"]["identity"]} — {v["explanation_ko"]}']
        for f in p['follow_up_sources']: md += [f'후속 대조: {f["header_original"]} — {f["explanation_ko"]} 원문: {f["source_path"]}:{f["line"]}']
        for s in p.get('sections',[]):
            candidate=s['source_variant_candidate'] or {}
            title='변형 연결 미확정 — 별도 목록' if s['variant_linkage']=='unresolved' else '원문 변형 목록'
            md += ['',f'### {title}: {candidate.get("identity",{})}',f'탭: {candidate.get("tab_id")} · 컨테이너: {s["container_id"]}',
                s['explanation_ko'],f'전체 {s["total_relations"]} / 표시 {s["displayed_relations"]} / 생략 {s["omitted_relations"]}']
            for r in s['relations']: md += render_relation(r)
    for r in data.get('relations',[]): md+=render_relation(r)
    return '\n'.join(md)+'\n'

def render_relation(r):
    v=r['source_variant_candidate'] or {}
    return ['',f'- 보조젬 원문명: {r["support"]["name"]} · 스킬 원문 식별자: {v.get("identity",{})}',
        f'  {r["meaning_ko"]}',f'  출처: {r["final_url"]} · 보조젬: {r["support"]["url"]} · 수집: {r["collected_at"]}',
        f'  version_unconfirmed · Corpus 연결: {r["status_ko"]["corpus_link"]} · 스킬 변형 연결: {r["status_ko"]["variant_linkage"]} ({r["variant_linkage"]})',
        f'  {r["status_ko"]["equip_verification"]} · {r["status_ko"]["effect_verification"]} · {r["assignment_scope_ko"]}',
        f'  원문: {r["source_path"]}:{r["line"]} · 목록: {r["container_id"]} · 행: {r["source_rows"]} · 관계 ID: {r["relation_id"]}']

def add_arguments(ap):
    group=ap.add_mutually_exclusive_group()
    group.add_argument('--supported-by',action='store_true',help='스킬 페이지의 변형별 PoE2DB 지원 목록 조회')
    group.add_argument('--supports-skills',action='store_true',help='보조젬이 등장하는 스킬 변형 목록 역방향 조회')
    ap.add_argument('--relation-limit',type=int,default=20,help='목록별 표시 관계 수(역방향은 전체 표시 수), 기본 20')
    ap.add_argument('--skill-id',help='수집 페이지의 정확한 내부 Id 필터; Corpus 동일성 확정이 아님')
    ap.add_argument('--support',help='정방향에서 보조젬 이름으로 관측 조합 필터')

def validate_arguments(ap,args):
    enabled=args.supported_by or args.supports_skills
    if args.relation_limit<1: ap.error('--relation-limit은 1 이상이어야 합니다.')
    if (args.skill_id or args.support or args.relation_limit!=20) and not enabled:
        ap.error('관계 필터는 --supported-by 또는 --supports-skills와 함께 사용하세요.')
    if args.support and not args.supported_by: ap.error('--support는 --supported-by와 함께 사용하세요.')
    return 'forward' if args.supported_by else ('reverse' if args.supports_skills else None)
