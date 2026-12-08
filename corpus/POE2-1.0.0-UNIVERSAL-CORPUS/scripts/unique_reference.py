"""저장 고유 아이템 HTML의 원문 경계를 복원하는 읽기 전용 레퍼런스."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import unquote, urljoin, urlsplit
from collect_supported_by import DOM, Node

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'derived/unique_reference'
HUMAN=ROOT/'human_corpus/unique_reference'
SOURCE='raw/poe2db_kr/unique_items.html'
BASELINE='raw/gemling_table/uniques.json'
FIELDS={'uniqueName':'name','uniqueTypeLine':'base','requirements':'requirements',
        'implicitMod':'implicit','explicitMod':'explicit','mutatedMod':'cultivated_options',
        'property':'base_stats','corrupted':'corruption'}
LABELS={'name':'이름','base':'베이스','requirements':'요구 레벨·속성 원문','implicit':'Implicit',
        'explicit':'고유 옵션','cultivated_options':'Cultivated 추가 옵션','base_stats':'기본 수치',
        'corruption':'타락 표기','unclassified':'미분류 원문'}
STATUS={'not_stated':'원문 표기 없음 (게임상 없음/0이 아님)',
        'extraction_unsupported':'추출·해석 미지원','available':'원문 확보',
        'link_unconfirmed':'연결 미확정'}
def load(path): return json.loads(Path(path).read_text(encoding='utf-8'))
def sha(data): return hashlib.sha256(data).hexdigest()
def save(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf-8')
def canon(text): return ''.join(c for c in unicodedata.normalize('NFKC',unquote(text)).casefold() if c.isalnum())
def slug(url): return unquote(urlsplit(url).path.rsplit('/',1)[-1])
def protected():
    return {p.relative_to(ROOT).as_posix():sha(p.read_bytes()) for name in ['raw','db','derived','collections','human_corpus'] for p in (ROOT/name).rglob('*')
            if p.is_file() and OUT not in p.parents and HUMAN not in p.parents and not p.name.endswith(('-shm','-wal'))}

def requirements(text):
    """완전한 단순 표기만 숫자로 해석한다. 범위/잔여 문구는 원문과 함께 미지원."""
    result={'raw':text,'level':None,'attributes':{},'status':'not_stated' if not text else 'extraction_unsupported',
            'level_status':'extraction_unsupported' if '레벨' in text else 'not_stated',
            'attribute_status':'extraction_unsupported' if re.search('힘|민첩|지능',text) else 'not_stated',
            'notice_ko':'원문 숫자만 보존합니다. 표기 없음은 요구치 0이 아니며 소수값의 인게임 반올림 규칙은 미검증입니다.'}
    if not text or re.search(r'[()—~]',text): return result
    remaining=re.sub(r'^요구\s*사항\s*:\s*','',text)
    pattern=r'레벨\s*(\d+)|(힘|민첩|지능)\s*(\d+(?:\.\d+)?)|(\d+(?:\.\d+)?)\s*(힘|민첩|지능)'
    for m in re.finditer(pattern,remaining):
        if m[1]: result['level']=int(m[1]);result['level_status']='available'
        else:
            value=m[3] or m[4]
            result['attributes'][m[2] or m[5]]=float(value) if '.' in value else int(value)
    leftover=re.sub(pattern,'',remaining)
    result['unparsed']=leftover.strip(' ,')
    if not result['unparsed'] and (result['level'] is not None or result['attributes']):
        result['status']='available'
        if result['attributes']:result['attribute_status']='available'
    return result

def blocks(row):
    """최상위 필드만 캡처하며 자식의 링크·조건·수치 순서를 그대로 유지한다."""
    output=[]
    def emit(n,field,path,text=None):
        value=n.text() if text is None else ' '.join(text.split())
        if not value:return
        output.append({'order':len(output),'field':field,'text':value,'line':n.line,'dom_path':path,
            'classes':n.a.get('class',''),'numeric_tokens':[x.text() for x in n.walk() if x.cls('mod-value')] if text is None else [],
            'range_tokens':re.findall(r'\([^)]*\d[^)]*(?:—|–|-)\s*\d[^)]*\)',value),
            'numeric_interpretation':'extraction_unsupported',
            'links':[{'text':a.text(),'href':a.a.get('href'),'keyword':a.a.get('data-keyword')} for a in n.walk() if a.tag=='a'] if text is None else []})
    def visit(n,path):
        field=next((field for cls,field in FIELDS.items() if n.cls(cls)),None)
        if field: emit(n,field,path);return
        if n.tag=='a' and 'Poe_Data_UniqueItems_hover' in n.a.get('data-hover','') and n.text() and not any(x.cls('uniqueName') for x in n.walk()):
            emit(n,'name',path);return
        if n.tag in {'script','style'}:return
        for i,c in enumerate(n.children):
            if isinstance(c,Node): visit(c,path+f'/{c.tag}[{i}]')
            elif c.strip(): emit(n,'unclassified',path+f'/text()[{i}]',c)
    visit(row,'row')
    return output

def extract(html,provenance):
    dom=DOM(html).root;rows=[];cards=[]
    for h in dom.walk():
        if h.tag!='h5' or not ('고유 /' in h.text() or 'Cultivated Uniques /' in h.text()):continue
        category=h.text().split()[0].lower()
        members=[n for n in h.parent.walk() if n.cls('col')]
        cards.append({'header':h.text(),'line':h.line,'rows':len(members),'declared_count':int(h.text().rsplit('/',1)[1])})
        for index,row in enumerate(members):
            anchors=[a for a in row.walk() if a.tag=='a' and 'Poe_Data_UniqueItems_hover' in a.a.get('data-hover','')]
            identities=sorted({(urljoin(provenance['url'],a.a.get('href','')),a.a['data-hover']) for a in anchors})
            rid=f'{category}:{index}'
            bs=blocks(row)
            rows.append({'row_id':rid,'category':category,'card_header':h.text(),'row_index':index,'line':row.line,
                'source':provenance,'identities':[{'page_url':u,'hover_url':v} for u,v in identities],
                'identity_status':'available' if len(identities)==1 else 'link_unconfirmed',
                'original_text':row.text(),'blocks':bs,'raw_anchor_count':len(anchors),
                'text_coverage_equal':' '.join(b['text'] for b in bs)==row.text()})
    return rows,cards

def build_reference():
    raw=(ROOT/SOURCE).read_bytes()
    manifest=load(ROOT/'snapshot_manifest.json')
    source=next(r for r in manifest['records'] if r['path'].replace('\\','/')==SOURCE)
    if sha(raw)!=source['sha256']: raise ValueError('원문 SHA-256과 manifest가 다릅니다.')
    provenance={'path':SOURCE,'url':source['url'],'collected_at':source['fetched_at'],'sha256':sha(raw),
                'version':'version_unconfirmed','snapshot_target':manifest['snapshot_target']}
    rows,cards=extract(raw.decode('utf-8'),provenance)
    baseline=load(ROOT/BASELINE)
    groups={};variants={};unresolved=[]
    for row in rows:
        # 그룹은 원문 페이지 단위이며 게임 항목 동일성을 뜻하지 않는다.
        url=row['identities'][0]['page_url'] if len(row['identities'])==1 else row['row_id']
        gid=sha(url.encode())[:20];vid=row['row_id']
        g=groups.setdefault(gid,{'group_id':gid,'page_url':url,'slug':slug(url),'names_ko':[],
            'english_name_candidates':[],'categories':[],'variant_ids':[],'source_row_ids':[],
            'identity_scope':'source_page','game_item_link':'link_unconfirmed'})
        field_values={f:[b for b in row['blocks'] if b['field']==f] for f in LABELS}
        availability={f:('available' if bs else 'not_stated') for f,bs in field_values.items()}
        if field_values['unclassified']: availability['unclassified']='extraction_unsupported'
        v={'variant_id':vid,'representation':'cultivated_listing' if row['category']=='cultivated' else 'standard_listing',
            'game_variant_status':'link_unconfirmed','source_row_id':vid,'source':row['source'],'line':row['line'],
            'page_url':url,'hover_url':row['identities'][0]['hover_url'] if len(row['identities'])==1 else None,
            'fields':field_values,'field_status':availability,'ordered_blocks':row['blocks'],
            'requirements':requirements(' '.join(b['text'] for b in field_values['requirements'])),
            'internal_id':{'status':'not_stated','value':None},'baseline_link_status':'link_unconfirmed'}
        variants[vid]=v;g['variant_ids'].append(vid);g['source_row_ids'].append(vid)
        for b in field_values['name']:
            if b['text'] not in g['names_ko']: g['names_ko'].append(b['text'])
        if row['category'] not in g['categories']:g['categories'].append(row['category'])
    for g in groups.values():
        g['english_name_candidates']=[{'name':b['name'],'source_path':BASELINE,'pointer':f'/items/{i}','version':baseline['version'],
            'status':'link_unconfirmed','basis_ko':'영문명과 페이지 slug 정규화 일치; 검색 후보이며 효과/변형 동일성 미확정'}
            for i,b in enumerate(baseline['items']) if canon(b['name'])==canon(g['slug'])]
        for vid in g['variant_ids']:
            v=variants[vid]
            if v['representation']=='cultivated_listing':
                matches=[other for other in g['variant_ids'] if variants[other]['representation']=='standard_listing' and variants[other]['hover_url']==v['hover_url']]
                v['related_standard_rows']=matches
                v['relation_evidence']='same_page_and_hover' if matches else 'link_unconfirmed'
            gaps=[{'field':f,'status':status} for f,status in v['field_status'].items() if status!='available']
            unresolved.append({'group_id':g['group_id'],'variant_id':vid,'gaps':gaps,
                'follow_up_ko':['상세 기본 수치·내부 ID·게임 변형 확인','수치 범위·조건의 기계적 해석','내용 버전 인증 및 baseline 확정 대응']})
    counts={'source_rows':len(rows),'cards':[{k:v for k,v in c.items()} for c in cards], 'query_groups':len(groups),
        'representation_variants':len(variants),'standard_rows':sum(v['representation']=='standard_listing' for v in variants.values()),
        'cultivated_rows':sum(v['representation']=='cultivated_listing' for v in variants.values()),
        'blocks':dict(Counter(b['field'] for r in rows for b in r['blocks'])),
        'unclassified_blocks':sum(b['field']=='unclassified' for r in rows for b in r['blocks']),
        'requirements_unsupported':sum(v['requirements']['status']=='extraction_unsupported' for v in variants.values())}
    return {'schema_version':1,'status':'AUDITED_PARTIAL','version':'version_unconfirmed','source':provenance,'counts':counts,
        'rows':rows,'groups':list(groups.values()),'variants':variants,'unresolved':unresolved,
        'count_notice_ko':'조회 그룹·표현 변형·문서 수는 고유 게임 아이템 수가 아닙니다.'}

def find(ref,text,dataset=None):
    q=canon(text);exact=[];partial=[]
    for g in ref['groups']:
        if dataset and dataset not in g['categories']:continue
        names=[g['group_id'],g['slug'],g['page_url'],*g['names_ko'],*g['variant_ids'],*(a['name'] for a in g['english_name_candidates'])]
        terms=[canon(n) for n in names]
        if q and q in terms:exact.append(g)
        elif q and any(q in n for n in terms):partial.append(g)
    return exact or partial

def baseline_supplement(text,groups):
    b=load(ROOT/BASELINE);ids={int(a['pointer'].split('/')[-1]) for g in groups for a in g['english_name_candidates']}
    ids.update(i for i,r in enumerate(b['items']) if canon(text) in {canon(r['name']),canon(f'uniques:{i}')})
    return {'version':b['version'],'source':b['source'],'status':'link_unconfirmed',
        'notice_ko':'0.5 과거 원문 보충. 현재 값으로 채우지 않으며 이름 후보의 동일성·패치 변경을 확정하지 않습니다.',
        'records':[{'pointer':f'/items/{i}','path':BASELINE,'value':b['items'][i]} for i in sorted(ids)]}

def render_group(g,ref):
    out=['# '+' / '.join(g['names_ko']), '',f'페이지: {g["page_url"]} · 그룹 ID: {g["group_id"]}',
        'AUDITED_PARTIAL · version_unconfirmed · 게임 아이템/변형 동일성 연결 미확정',
        '원문 페이지별 조회 그룹입니다. 문서 수는 고유 게임 아이템 수가 아닙니다. 범위를 특정 레벨·고정값으로 해석하지 않습니다.',
        '영문 검색 후보(0.5 이름, 연결 미확정): '+(', '.join(a['name'] for a in g['english_name_candidates']) or '표기 없음; slug에서 영문명을 만들어내지 않음')]
    for vid in g['variant_ids']:
        v=ref['variants'][vid];s=v['source']
        out+=['',f'## 원문 표현 {vid} — '+('Cultivated 목록' if v['representation']=='cultivated_listing' else '일반 목록'),
            f'출처: {v["page_url"]} · [로컬 원문]({(ROOT/s["path"]).as_posix()}:{v["line"]})',
            f'수집: {s["collected_at"]} · SHA-256: {s["sha256"]} · version_unconfirmed',
            f'hover 식별 근거: {v["hover_url"]} (상세 내용 추가 수집은 하지 않음)',
            '요구 해석: '+STATUS[v['requirements']['status']]+' · '+json.dumps(v['requirements'],ensure_ascii=False),
            '기본 수치: '+STATUS[v['field_status']['base_stats']]+'; 옵션 수치를 기본값으로 대입하지 않습니다.',
            '내부 ID: 원문 표기 없음 · 게임 변형 및 baseline 연결: 미확정']
        if v['representation']=='cultivated_listing': out+=['일반 행과의 페이지·hover 대조: '+str(v.get('related_standard_rows',[]))+'; 추가 옵션을 일반 옵션에 합치지 않습니다.']
        out+=['','### 원문 순서대로 보존한 필드']
        for b in v['ordered_blocks']:
            out += [f'- **{LABELS[b["field"]]}**: {b["text"]}',f'  근거: 행 {b["line"]}, `{b["dom_path"]}` · class=`{b["classes"]}`']
            if b['range_tokens']: out+=['  범위 원문(해석 미지원): '+', '.join(b['range_tokens'])]
        out+=['','표기 없음: '+', '.join(LABELS[f] for f,status in v['field_status'].items() if status=='not_stated')+' (게임상 없음/0을 뜻하지 않음)']
    return '\n'.join(out)+'\n'

def query(text,dataset=None,limit=30,json_output=False,baseline=False,details=False):
    ref=load(OUT/'reference.json') if (OUT/'reference.json').exists() else build_reference()
    all_matches=find(ref,text,dataset)
    if details:
        from unique_details_lookup import Lookup, render as render_details
        lookup=Lookup()
        search=lookup.additional_matches(ref,text,dataset)
        all_matches=search['matches']
    matches=all_matches[:limit]
    result={'query':text,'status':'AUDITED_PARTIAL','version':'version_unconfirmed','total_matches':len(all_matches),'returned':len(matches),
        'count_notice_ko':ref['count_notice_ko'],'results':[{'current_snapshot':g,'variants':[ref['variants'][v] for v in g['variant_ids']]} for g in matches]}
    if details:
        result['details_search']={'status':search['status'],'diagnostics':search['diagnostics'],'diagnostic_count':len(search['diagnostics']),'diagnostics_omitted':0,'notice_ko':'검색 관련성은 게임 동일성이 아님. 오류 진단은 --limit과 무관하게 모두 표시.'}
        result['details_search']['filter']=search['filter']
        result['details_search']['message_ko']='현재 필터에 해당하는 결과 없음' if search['status']=='filtered_out' else None
        for record,g in zip(result['results'],matches):
            record['additional_live_details']=lookup.get(g)
            record['details_search_evidence']=search['evidence'][g['group_id']]
    if baseline:result['baseline_0_5']=baseline_supplement(text,matches)
    if json_output:return json.dumps(result,ensure_ascii=False,indent=2)
    rendered=[]
    for i,g in enumerate(matches):
        text_group=render_group(g,ref)
        if details:
            text_group=text_group.replace('(상세 내용 추가 수집은 하지 않음)','(기존 목록 snapshot의 hover 근거; 추가 live 상세는 아래 별도 영역)')
            text_group+='\n'+render_details(result['results'][i]['additional_live_details'])
        rendered.append(text_group)
    out=f'현재 snapshot: {len(all_matches)}개 조회 그룹 중 {len(matches)}개 표시 (생략 {len(all_matches)-len(matches)}개)\n\n'+ '\n---\n'.join(rendered)
    if details:
        labels={'not_found':'일치하는 저장 자료 없음','link_validation_failed':'저장 자료는 발견했지만 연결 검증 실패','linked':'정상 연결된 검색 결과','linked_with_errors':'정상 연결 결과와 연결 검증 실패가 함께 있음'}
        labels['filtered_out']='현재 필터에 해당하는 결과 없음'
        out+='\n상세 검색 상태: '+labels[search['status']]+'\n'
        out+='분류 필터: '+json.dumps(search['filter'],ensure_ascii=False)+'\n'
        for g in matches:out+='\n검색 근거: '+json.dumps(search['evidence'][g['group_id']],ensure_ascii=False)+'\n'
        out+=f"\n연결 오류 진단 {len(search['diagnostics'])}개 / 모두 표시 (--limit 적용 안 함)\n"
        for diagnostic in search['diagnostics']:out+=json.dumps(diagnostic,ensure_ascii=False,indent=2)+'\n'
    elif not matches:out+='현재 목록에서 검색 후보를 찾지 못했습니다. 아이템 부재나 삭제를 뜻하지 않습니다.\n'
    if baseline:
        out+='\n## 0.5 baseline — 현재 자료와 별도\n'+result['baseline_0_5']['notice_ko']+'\n'
        for r in result['baseline_0_5']['records']:
            out+=f'\n원문: {r["path"]}#{r["pointer"]}\n```json\n'+json.dumps(r['value'],ensure_ascii=False,indent=2)+'\n```\n'
    return out

def build_outputs():
    before=protected();OUT.mkdir(parents=True,exist_ok=True)
    guard=OUT/'protected_before.json'
    if guard.exists() and load(guard)!=before:raise ValueError('보호 자료가 최초 생성 시점과 다릅니다.')
    save(guard,before)
    ref=build_reference()
    if not all(r['text_coverage_equal'] for r in ref['rows']):raise ValueError('원문 텍스트 누락 감지')
    save(OUT/'reference.json',ref);save(OUT/'unresolved.json',ref['unresolved'])
    (HUMAN/'items').mkdir(parents=True,exist_ok=True)
    md=['# 현재 snapshot 고유 아이템 색인','',ref['count_notice_ko'],'','AUDITED_PARTIAL · version_unconfirmed','', '| 이름 | 분류 | 원문 표현 수 |','|---|---|---:|']
    for g in ref['groups']:
        path=HUMAN/'items'/f'{g["group_id"]}.md';path.write_text(render_group(g,ref),encoding='utf-8')
        md.append(f'| [{" / ".join(g["names_ko"])}](items/{path.name}) | {", ".join(g["categories"])} | {len(g["variant_ids"])} |')
    (HUMAN/'INDEX.md').write_text('\n'.join(md)+'\n',encoding='utf-8')
    after=protected();save(OUT/'protected_after.json',after)
    save(OUT/'build_report.json',{'counts':ref['counts'],'protected_files':len(before),'protected_unchanged':before==after})
    if before!=after:raise ValueError('보호 자료 변경 감지')
    print(json.dumps(ref['counts'],ensure_ascii=False))

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--build',action='store_true');args=parser.parse_args()
    if args.build:build_outputs()
