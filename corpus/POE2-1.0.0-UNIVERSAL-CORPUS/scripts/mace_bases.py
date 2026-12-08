"""한손 철퇴 저장 카드·상세·RePoE를 분리하는 최소 읽기층."""
import argparse,collections,hashlib,json,re
from pathlib import Path
from urllib.parse import urljoin
from normalize_modifier_pilot import Document,Node
from modifier_pages_lookup import plain,escape
ROOT=Path(__file__).resolve().parents[1]
COLLECTION=ROOT/'collections/poe2db_mace_bases/20260919'
OUTPUT=ROOT/'derived/mace_bases/20260919/records.json'
NOTICE='저장 한손 철퇴 출처 조회 · AUDITED_PARTIAL · version_unconfirmed. 목록→상세는 URL 수준, Metadata는 명시 Type의 페이지 후보입니다. 표현 동일성·계산 조건·버전·게임 적용 미확정. baseline 0.5 보충/수치 환산 없음.'
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def kids(n):return [x for x in n.children if isinstance(x,Node)]
class MaceDocument(Document):
    """표의 생략 종료를 원문 토큰 위치에서 닫는다. 공용 파서는 변경하지 않는다."""
    def close_open(self,tags):
        for i in range(len(self.stack)-1,0,-1):
            if self.stack[i].tag=='table':break
            if self.stack[i].tag in tags:
                for node in self.stack[i:]:node.end=self.pos()
                del self.stack[i:]
                break
    def handle_starttag(self,tag,attrs):
        if tag in ('td','th'):self.close_open({'td','th'})
        elif tag in ('tr','thead','tbody','tfoot'):
            self.close_open({'td','th'});self.close_open({'tr'})
            if tag!='tr':self.close_open({'thead','tbody','tfoot'})
        super().handle_starttag(tag,attrs)
    def handle_endtag(self,tag):
        if tag in ('tr','thead','tbody','tfoot','table'):self.close_open({'td','th'})
        if tag in ('thead','tbody','tfoot','table'):self.close_open({'tr'})
        if tag=='table':self.close_open({'thead','tbody','tfoot'})
        super().handle_endtag(tag)
def loc(n):return {'character_start':n.start,'character_end':n.end}
def block(doc,n):return {'text':plain(doc.raw(n)),'raw_html':doc.raw(n),'location':loc(n),'attributes':n.attrs}
def tab(n):
    p=n.parent
    while p:
        if 'tab-pane' in p.classes():return {'id':p.attrs.get('id'),'location':loc(p)}
        p=p.parent
    return None
def fields(doc,n):
    out={'display_properties':[],'wear_requirements':[],'fixed_effects':[],'granted_skills':[],'unclassified_blocks':[]}
    for x in n.nodes():
        cs=x.classes()
        group='wear_requirements' if 'requirements' in cs else 'fixed_effects' if any(c in cs for c in ('implicitMod','explicitMod')) else 'granted_skills' if 'grantsSkill' in cs else 'display_properties' if 'property' in cs else None
        if group:out[group].append(block(doc,x))
    stats=[x for x in n.nodes() if 'Stats' in x.classes()]
    for st in stats:
        for x in kids(st):
            if not any(c in x.classes() for c in ('property','requirements','implicitMod','explicitMod','grantsSkill','separator')):out['unclassified_blocks'].append(block(doc,x))
    out['requirements_state']='source_present' if out['wear_requirements'] else 'not_recorded'
    out['calculation_conditions']='unconfirmed; 품질·아이템레벨 등의 명시 문구가 있으면 원문 필드 그대로 읽음. 미표기를 0으로 바꾸지 않음'
    return out

def build():
    proposal=load(ROOT/'research/base_source_probe/candidates.json');lp=ROOT/proposal['local_path'];blob=lp.read_bytes()
    assert hashlib.sha256(blob).hexdigest()==proposal['source']['sha256']
    doc=Document(blob.decode('utf-8'));sec=next(n for n in doc.nodes() if n.attrs.get('id')=='한손철퇴아이템');grid=next(n for n in sec.nodes() if 'row-cols-1' in n.classes())
    cards=[]
    for i,n in enumerate(kids(grid)):
        body=next(x for x in n.nodes() if 'flex-grow-1' in x.classes());anchors=[a for a in kids(body) if a.tag=='a' and 'href' in a.attrs]
        links=[{'name':plain(doc.raw(a)),'href':a.attrs['href'],'url':urljoin(proposal['source']['url'],a.attrs['href']),'hover':a.attrs.get('data-hover'),'location':loc(a)} for a in anchors]
        old=proposal['cards'][i];assert [(x['name'],x['url'],x['hover']) for x in links]==[(x['name'],x['url'],x['hover']) for x in old['name_links']]
        cards.append({'source_row_id':old['source_row_id'],'ordinal':i,'links':links,**block(doc,n),'fields':fields(doc,n),'detail_link_status':'exact_source_url_page_candidate','expression_link_status':'unconfirmed_not_matched_by_name_order_or_values'})
    assert len(cards)==len(proposal['cards'])
    manifest=load(COLLECTION/'manifest.json');assert set(r['request_url'] for r in manifest['records'])==set(proposal['distinct_urls'])
    bases=load(ROOT/'raw/repoe/base_items.min.json');bs=next(r for r in load(ROOT/'snapshot_manifest.json')['records'] if r['path'].replace('\\','/')=='raw/repoe/base_items.min.json')
    pages=[]
    for r in manifest['records']:
        key=hashlib.sha256(r['request_url'].encode()).hexdigest()[:16];ps=[];tables=[];evidence=[];related=[]
        if r['status']=='base_detail_observed':
            b=(ROOT/r['local_path']).read_bytes();assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256'];d=MaceDocument(b.decode('utf-8'))
            for i,n in enumerate([x for x in d.nodes() if 'newItemPopup' in x.classes()]):
                role='base_expression' if 'NormalPopup' in n.classes() else 'related_unique' if 'UniquePopup' in n.classes() else 'related_passive' if 'notablePopup' in n.classes() else 'unclassified_related'
                names=[plain(d.raw(x)) for x in n.nodes() if 'itemName' in x.classes()]
                ps.append({'record_id':key+':popup:'+str(i),'role':role,'names':names,'tab_context':tab(n),**block(d,n),'fields':fields(d,n),'metadata_attribution':'page_candidate_only; 페이지 Type를 이 표현에 배정하지 않음'})
            for i,t in enumerate(d.nodes('table')):
                rows=[]
                for ri,tr in enumerate(x for x in t.nodes() if x.tag=='tr'):
                    cell_nodes=[c for c in kids(tr) if c.tag in ('td','th')]
                    cells=[plain(d.raw(c)) for c in cell_nodes];rows.append({'ordinal':ri,'cells':cells,'cell_sources':[{'tag':c.tag,**block(d,c)} for c in cell_nodes],**block(d,tr)})
                    if len(cells)>=2 and cells[0]=='Type' and cells[1].startswith('Metadata/'):
                        evidence.append({'metadata':cells[1],'table_id':key+':table:'+str(i),'row_index':ri,'location':loc(tr),'tab_context':tab(tr),'basis':'explicit_Type_Metadata','level':'page_candidate','repoe_match':cells[1] in bases})
                role='identity_table' if any(x['cells'] and x['cells'][0]=='Type' for x in rows) else 'inheritance_parameters' if any(x['cells'] and re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*\.[^\s]+',x['cells'][0]) for x in rows) else 'modifier_or_other_context'
                tables.append({'record_id':key+':table:'+str(i),'role':role,'tab_context':tab(t),'rows':rows,**block(d,t)})
        mids=list(dict.fromkeys(x['metadata'] for x in evidence))
        pages.append({'record_id':key+':page','url':r['request_url'],'source':r,'status':r['status'],'list_cards':[c for c in cards if any(a['url']==r['request_url'] for a in c['links'])],
            'detail_expressions':ps,'context_tables':tables,'metadata_evidence':evidence,
            'repoe_candidates':[{'metadata':mid,'status':'explicit_metadata_string_match_page_level','pointer':'/'+mid.replace('~','~0').replace('/','~1'),'raw_value':bases[mid]} for mid in mids if mid in bases],
            'unmatched_metadata':[mid for mid in mids if mid not in bases],'link_limit':'페이지 Type와 표현의 귀속·목록카드와 상세팝업 동일성 미확정; 이름/순서/수치로 확정하지 않음'})
    counts={'list_cards':len(cards),'candidate_urls':len(pages),'collection_status':dict(collections.Counter(p['status'] for p in pages)), 'origins':dict(collections.Counter(p['source']['origin'] for p in pages)),
        'base_expressions':sum(x['role']=='base_expression' for p in pages for x in p['detail_expressions']),'related_expressions':sum(x['role']!='base_expression' for p in pages for x in p['detail_expressions']),
        'distinct_metadata_candidates':len({e['metadata'] for p in pages for e in p['metadata_evidence']}),'metadata_evidence_rows':sum(len(p['metadata_evidence']) for p in pages),'unmatched_metadata':sum(len(p['unmatched_metadata']) for p in pages),
        'unclassified_popup_blocks':sum(len(x['fields']['unclassified_blocks']) for p in pages for x in p['detail_expressions'])}
    data={'status':'AUDITED_PARTIAL','notice':NOTICE,'list_source':{**proposal['source'],'local_path':proposal['local_path']},'repoe_source':{**bs,'version_status':'version_unconfirmed'},'pages':pages,'counts':counts}
    save(OUTPUT,data);save(OUTPUT.parent/'unresolved.json',{'global':['페이지/표현/카드 귀속 미확정','품질·아이템레벨·계산식 미확정','버전·게임 적용 미인증'],'pages':[{'record_id':p['record_id'],'url':p['url'],'status':p['status'],'unmatched_metadata':p['unmatched_metadata'],'expression_attribution':'unconfirmed'} for p in pages]})
    lines=['# 한손 철퇴 출처 색인','','[사용법](README.md) · AUDITED_PARTIAL · version_unconfirmed','','|카드 ID|한국어 이름|상세 페이지|','|---|---|---|']
    for c in cards:lines.append('|'+ '|'.join(escape(x) for x in (c['source_row_id'],' / '.join(a['name'] for a in c['links']),' / '.join(a['url'] for a in c['links'])))+'|')
    out=ROOT/'docs/mace_bases/INDEX.md';out.write_text('\n'.join(lines)+'\n',encoding='utf-8');print(json.dumps(counts,ensure_ascii=False));return data

def search(q,limit=30):
    d=load(OUTPUT);found=[];reasons={}
    for p in d['pages']:
        why=[]
        if q.startswith('Metadata/'):
            why=[{'kind':'explicit_Type_Metadata_page_candidate','evidence':e} for e in p['metadata_evidence'] if e['metadata']==q]
        else:
            ids=[p['record_id']]+[c['source_row_id'] for c in p['list_cards']]+[x['record_id'] for x in p['detail_expressions']+p['context_tables']]
            if q in ids:why=[{'kind':'exact_local_record_id','value':q}]
            elif q==p['url']:why=[{'kind':'exact_page_url','value':q}]
            elif not q.startswith(('base-probe:','http')) and ':popup:' not in q and ':page' not in q and ':table:' not in q:
                names=[a['name'] for c in p['list_cards'] for a in c['links']]+[n for x in p['detail_expressions'] for n in x['names']]+[r['cells'][1] for t in p['context_tables'] for r in t['rows'] if len(r['cells'])>1 and r['cells'][0]=='BaseType']
                why=[{'kind':'name_exact' if n.casefold()==q.casefold() else 'name_substring','value':n} for n in dict.fromkeys(names) if q.casefold() in n.casefold()]
        if why:found.append(p);reasons[p['record_id']]=why
    return {'status':'found' if found else 'not_found','notice':NOTICE,'query':q,'unit':'상세 URL 출처 묶음; 카드/표현은 내부에서 모두 유지','total':len(found),'shown':len(found[:limit]),'omitted':max(0,len(found)-limit),'list_source':d['list_source'],'repoe_source':d['repoe_source'],'results':[{'match_evidence':reasons[p['record_id']],**p} for p in found[:limit]]}

def markdown(d):
    lines=['# 저장 한손 철퇴 조회','',d['notice'],f"상태 {d['status']} · 전체 {d['total']} / 표시 {d['shown']} / 생략 {d['omitted']} 페이지 묶음",'목록 출처: '+escape(json.dumps(d['list_source'],ensure_ascii=False)),'RePoE 별도 출처: '+escape(json.dumps(d['repoe_source'],ensure_ascii=False))]
    def show_fields(f):
        for k in ('display_properties','wear_requirements','fixed_effects','granted_skills','unclassified_blocks'):
            lines.append('- '+{'display_properties':'표시 수치·분류','wear_requirements':'착용 요구 원문','fixed_effects':'고정·부가 효과','granted_skills':'부여 스킬','unclassified_blocks':'미해석 블록'}[k]+': '+('원문 표기 없음(0/불가 아님)' if not f[k] else ''))
            lines.extend('  - '+escape(x['text']).replace('\n','<br>') for x in f[k])
        lines.append('- 계산 조건: '+f['calculation_conditions'])
    for p in d['results']:
        lines+=['','## '+escape(p['url']),'- '+p['record_id']+' · '+p['status'],'- 검색 근거: '+escape(json.dumps(p['match_evidence'],ensure_ascii=False)),'- 상세 출처: '+escape(json.dumps(p['source'],ensure_ascii=False)),'- '+p['link_limit']]
        for c in p['list_cards']:
            lines+=['','### 목록 카드 '+escape(c['source_row_id']),escape(json.dumps(c['location'])),escape(' / '.join(a['name'] for a in c['links']))];show_fields(c['fields']);lines.append('- 카드 전체 원문 텍스트: '+escape(c['text']).replace('\n','<br>'))
        for x in p['detail_expressions']:
            lines+=['','### 상세 표현 '+x['record_id']+' · '+x['role'],escape(' / '.join(x['names'])),'- '+x['metadata_attribution']];show_fields(x['fields']);lines.append('- 표현 전체 원문 텍스트: '+escape(x['text']).replace('\n','<br>'))
        lines+=['','### 명시 Metadata와 RePoE 별도 원문',escape(json.dumps(p['metadata_evidence'],ensure_ascii=False))]
        for r in p['repoe_candidates']:lines.append('- '+escape(json.dumps(r,ensure_ascii=False)))
        lines+=['','### 상속 파라미터·mod 요구레벨 등 별도 표(착용 요구와 혼합하지 않음)']
        for t in p['context_tables']:
            lines.append('- '+t['record_id']+' · '+t['role'])
            lines.extend('  - '+escape(' | '.join(r['cells'])).replace('\n','<br>') for r in t['rows'])
    return '\n'.join(lines)
def query(q,limit=30,json_output=False):
    d=search(q,limit);return json.dumps(d,ensure_ascii=False,indent=2) if json_output else markdown(d)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--build',action='store_true',required=True);ap.parse_args();build()
