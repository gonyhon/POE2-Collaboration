"""여러 Base Items 분류의 출처별 읽기층. 원문 수치 해석/표현 병합 없음."""
import argparse,collections,hashlib,json,re
from urllib.parse import urljoin
from mace_bases import ROOT,load,save,MaceDocument,Node,kids,block,loc,tab,plain,fields,escape,markdown as mace_markdown
from collect_base_items import OUT,identity
DERIVED=ROOT/'derived/base_items/20260919'
def configure(snapshot):
    global DERIVED,OUT
    if not re.fullmatch(r'[A-Za-z0-9_-]+',snapshot):raise ValueError('잘못된 snapshot 이름')
    DERIVED=ROOT/'derived/base_items'/snapshot;OUT=ROOT/'collections/poe2db_base_items'/snapshot
NOTICE='저장 Base Items 출처 조회 · AUDITED_PARTIAL · PoE2DB/RePoE version_unconfirmed. 목록→상세 URL 수준, Type Metadata 페이지 후보. 표현 귀속·계산 조건·버전·게임 적용 미확정. baseline 0.5 자동 보충·override·수치 환산 없음.'
def extract_fields(d,n,url):
    f=fields(d,n);grants=[];seen=set()
    for x in n.nodes():
        if 'grantsSkill' not in x.classes():continue
        owner=x.parent if x.tag=='img' else x
        if owner.start in seen:continue
        seen.add(owner.start)
        grants.append({**block(d,owner),'links':[{'href':a.attrs['href'],'url':urljoin(url,a.attrs['href']),'name':plain(d.raw(a)),'hover':a.attrs.get('data-hover')} for a in owner.nodes() if a.tag=='a' and 'href' in a.attrs],'corpus_link':'not_asserted'})
    f['granted_skills']=grants
    f['utility_effects']=[block(d,x) for x in n.nodes() if 'utilityMod' in x.classes()]
    f['unclassified_blocks']=[b for b in f['unclassified_blocks'] if 'utilityMod' not in b['attributes'].get('class','').split()]
    f['source_notices']=[block(d,x) for x in n.nodes() if 'default' in x.classes() and 'fst-italic' in x.classes()]
    return f
def extract_page(r,source_cards,bases):
    key=identity(r['request_url']);p={'record_id':key+':page','url':r['request_url'],'source':r,'list_cards':source_cards,'detail_expressions':[],'context_tables':[],'metadata_evidence':[],'repoe_candidates':[],'unmatched_metadata':[],'diagnostics':[],'link_limit':'출처 카드와 상세는 URL 수준. 표의 명시 Type는 페이지 후보이며 모든 팝업에 배정하지 않음.'}
    if r.get('status')!='html_observed':p['status']=r.get('status','unprocessed');return p
    b=(ROOT/r['local_path']).read_bytes();assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256']
    d=MaceDocument(b.decode('utf-8'))
    for i,n in enumerate(x for x in d.nodes() if 'newItemPopup' in x.classes()):
        flask_display='NecropolisPopup' in n.classes() and any('LifeFlask' in a['classes'] for c in source_cards for a in c['links']) and any('property' in x.classes() and plain(d.raw(x))=='생명력 플라스크' for x in n.nodes())
        role='base_expression' if (any(c in n.classes() for c in ('NormalPopup','RunicNormalPopup')) or flask_display) else 'related_item' if 'CurrencyPopup' in n.classes() else 'related_unique' if 'UniquePopup' in n.classes() else 'related_skill_or_passive'
        p['detail_expressions'].append({'record_id':key+':popup:'+str(i),'role':role,'names':[plain(d.raw(x)) for x in n.nodes() if 'itemName' in x.classes()],'tab_context':tab(n),**block(d,n),'fields':extract_fields(d,n,r['request_url']),'metadata_attribution':'page_candidate_only; 표현 귀속 미확정'})
    for i,t in enumerate(d.nodes('table')):
        rows=[]
        for ri,tr in enumerate(x for x in t.nodes() if x.tag=='tr'):
            cs=[c for c in kids(tr) if c.tag in ('th','td')];cells=[plain(d.raw(c)) for c in cs]
            rows.append({'ordinal':ri,'cells':cells,'cell_sources':[{'tag':c.tag,**block(d,c)} for c in cs],**block(d,tr)})
            if len(cells)>=2 and cells[0]=='Type' and cells[1].startswith('Metadata/'):
                p['metadata_evidence'].append({'metadata':cells[1],'table_id':key+':table:'+str(i),'row_index':ri,'location':loc(tr),'tab_context':tab(tr),'basis':'explicit_Type_Metadata','level':'page_candidate','repoe_match':cells[1] in bases})
        role='identity_table' if any(x['cells'] and x['cells'][0]=='Type' for x in rows) else 'inheritance_parameters' if any(x['cells'] and re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*\.[^\s]+',x['cells'][0]) for x in rows) else 'modifier_or_other_context'
        p['context_tables'].append({'record_id':key+':table:'+str(i),'role':role,'tab_context':tab(t),'rows':rows,**block(d,t)})
    for mid in dict.fromkeys(x['metadata'] for x in p['metadata_evidence']):
        if mid in bases:p['repoe_candidates'].append({'metadata':mid,'status':'explicit_metadata_string_match_page_level','pointer':'/'+mid.replace('~','~0').replace('/','~1'),'raw_value':bases[mid]})
        else:p['unmatched_metadata'].append(mid)
    p['structure_evidence']={'title':next((plain(d.raw(n)) for n in d.nodes('title')),None),'base_popups':sum(x['role']=='base_expression' for x in p['detail_expressions']),'Type_Metadata_rows':len(p['metadata_evidence'])}
    p['status']='base_detail_observed' if any(x['role']=='base_expression' for x in p['detail_expressions']) and p['metadata_evidence'] else 'structure_unconfirmed'
    if p['status']=='structure_unconfirmed' and p['metadata_evidence'] and any(x['role']=='related_item' for x in p['detail_expressions']) and all(c['role']=='related_reference_card' for c in source_cards):p['status']='related_item_detail_observed'
    if p['status']=='structure_unconfirmed':p['diagnostics'].append('HTTP 본문은 저장했으나 NormalPopup/Type 조합 미확인. 남아 있는 표현·표는 원문으로 제공.')
    return p
def build():
    c=load(OUT/'candidates.json');manifest={r['request_url']:r for r in load(OUT/'manifest.json')['records']};bases=load(ROOT/'raw/repoe/base_items.min.json')
    docs={};cards=[]
    for old in c['cards']:
        row=dict(old);url=row['source']['request_url']
        if url not in docs:
            doc=MaceDocument((ROOT/row['source']['local_path']).read_bytes().decode('utf-8'));docs[url]=(doc,{n.start:n for n in doc.nodes()})
        doc,nodes=docs[url];n=nodes[row['location']['character_start']];assert doc.raw(n)==row['raw_html']
        row['fields']=extract_fields(doc,n,url);row['container_context']=tab(n)
        tid=(row['container_context'] or {}).get('id','')
        row['role']='base_list_card' if tid.endswith(('아이템','BaseItem')) else 'related_reference_card'
        row['detail_link_status']='exact_source_url_page_candidate';row['expression_link_status']='unconfirmed_not_matched_by_name_order_or_values';cards.append(row)
    pages=[];unresolved=[]
    for url in c['detail_urls']:
        rows=[x for x in cards if any(a['url']==url for a in x['links'])]
        r=manifest.get(url,{'request_url':url,'status':'unprocessed','version_status':'version_unconfirmed'})
        p=extract_page(r,rows,bases);fp=DERIVED/'pages'/(identity(url)+'.json');save(fp,p)
        names=list(dict.fromkeys([a['name'] for x in rows for a in x['links']]+[n for x in p['detail_expressions'] for n in x['names']]+[x['cells'][1] for t in p['context_tables'] for x in t['rows'] if len(x['cells'])>1 and x['cells'][0]=='BaseType']+[x['raw_value']['name'] for x in p['repoe_candidates'] if isinstance(x['raw_value'].get('name'),str)]))
        pages.append({'record_id':p['record_id'],'url':url,'path':fp.relative_to(ROOT).as_posix(),'categories':list(dict.fromkeys(x['category'] for x in rows)),'names':names,'ids':[p['record_id']]+[x['source_row_id'] for x in rows]+[x['record_id'] for x in p['detail_expressions']+p['context_tables']],'metadata':list(dict.fromkeys(e['metadata'] for e in p['metadata_evidence'])),'status':p['status'],'base_expressions':sum(x['role']=='base_expression' for x in p['detail_expressions']),'related_expressions':sum(x['role']!='base_expression' for x in p['detail_expressions']),'unclassified_blocks':sum(len(x['fields']['unclassified_blocks']) for x in p['detail_expressions'])})
        if p['status']!='base_detail_observed' or p['unmatched_metadata'] or pages[-1]['unclassified_blocks']:unresolved.append({'url':url,'status':p['status'],'unmatched_metadata':p['unmatched_metadata'],'unclassified_blocks':pages[-1]['unclassified_blocks'],'diagnostics':p['diagnostics']})
    src=next(x for x in load(ROOT/'snapshot_manifest.json')['records'] if x['path'].replace('\\','/')=='raw/repoe/base_items.min.json')
    for cat in c['registry']:
        cc=[x for x in cards if x['category']==cat['category']];pp=[p for p in pages if cat['category'] in p['categories']]
        cat['counts']={'cards':len(cc),'base_cards':sum(x['role']=='base_list_card' for x in cc),'related_cards':sum(x['role']!='base_list_card' for x in cc),'urls':len(pp),'states':dict(collections.Counter(p['status'] for p in pp)),'origins':dict(collections.Counter(manifest.get(p['url'],{}).get('origin','unprocessed') for p in pp)),'base_expressions':sum(p['base_expressions'] for p in pp),'unclassified_blocks':sum(p['unclassified_blocks'] for p in pp)}
        if cat['scope']!='include':cat['counts']={k:None for k in cat['counts']}
        cat['inventory_state']='counted_saved_lists' if cat['lists'] else 'not_counted_not_zero'
    data={'status':'AUDITED_PARTIAL','notice':NOTICE,'registry':c['registry'],'repoe_source':{**src,'version_status':'version_unconfirmed'},'pages':pages,'counts':{'cards':len(cards),'base_cards':sum(x['role']=='base_list_card' for x in cards),'related_cards':sum(x['role']!='base_list_card' for x in cards),'detail_urls':len(pages),'states':dict(collections.Counter(p['status'] for p in pages)),'base_expressions':sum(p['base_expressions'] for p in pages),'related_expressions':sum(p['related_expressions'] for p in pages),'metadata':len({m for p in pages for m in p['metadata']})}}
    save(DERIVED/'index.json',data);save(DERIVED/'unresolved.json',{'global':['표현 귀속 미확정','표시 조건·수치 환산 미확정','버전/게임 적용 미인증'],'pages':unresolved})
    dest=ROOT/'docs/base_items';dest.mkdir(exist_ok=True)
    lines=['# Base Items 분류별 확보 색인','','AUDITED_PARTIAL · 실제 집계·검증은 REPORT 참조. 카드/URL/Metadata는 다른 단위. 미집계는 0이 아님.','','|분류|출처|범위·근거|기초/관련 카드|URL|상태|','|---|---|---|---:|---:|---|']
    for cat in c['registry']:
        k=cat['counts'];name=escape(cat['name']);name=f"[{name}]({cat['category']}.md)" if cat['scope']=='include' else name
        values=[cat['scope']+' · '+cat.get('scope_reason',''),(f"{k['base_cards']}/{k['related_cards']}" if k['cards'] is not None else None),k['urls'],k['states']]
        lines.append('|'+name+'|[원문]('+cat['url']+')|'+'|'.join(escape('미집계' if v is None else str(v)) for v in values)+'|')
        if cat['scope']=='include':
            rows=[x for x in cards if x['category']==cat['category']];body=['# '+cat['name'],'',cat['url'],'','|출처 행 ID|역할|이름|URL|','|---|---|---|---|']
            for row in rows:body.append('|'+ '|'.join(escape(str(v)) for v in (row['source_row_id'],row['role'],' / '.join(a['name'] for a in row['links']),' / '.join(a['url'] for a in row['links'])))+'|')
            (dest/(cat['category']+'.md')).write_text('\n'.join(body)+'\n',encoding='utf-8')
    (dest/'INDEX.md').write_text('\n'.join(lines)+'\n',encoding='utf-8');print(json.dumps(data['counts'],ensure_ascii=False))
def search(q,limit=30,category=None):
    d=load(DERIVED/'index.json');valid={x['category'] for x in d['registry'] if x['scope']=='include'};matched=[];reasons={}
    for p in d['pages']:
        why=[]
        if q.startswith('Metadata/'):
            if q in p['metadata']:why=[{'kind':'explicit_Type_Metadata_page_candidate','value':q}]
        elif q in p['ids']:why=[{'kind':'exact_local_id','value':q}]
        elif q==p['url']:why=[{'kind':'exact_url','value':q}]
        else:why=[{'kind':'name_exact' if q.casefold()==n.casefold() else 'name_substring','value':n} for n in p['names'] if q.casefold() in n.casefold()]
        if why:matched.append(p);reasons[p['record_id']]=why
    filtered=[p for p in matched if category is None or category in p['categories']]
    status='invalid_filter' if category is not None and category not in valid else 'not_found' if not matched else 'filtered_out' if not filtered else 'found'
    if status=='invalid_filter':filtered=[]
    results=[]
    for p in filtered[:limit]:results.append({**load(ROOT/p['path']),'match_evidence':reasons[p['record_id']]})
    return {'status':status,'notice':NOTICE,'query':q,'category':category,'total':len(filtered),'shown':len(results),'omitted':max(0,len(filtered)-len(results)),'unit':'요청 URL 묶음. 같은 URL의 카드/표현은 별도 유지','list_source':{'access':'각 list_cards.source에 원문 경로/시각/해시 제공'},'repoe_source':d['repoe_source'],'results':results}
def query(q,limit=30,json_output=False,category=None,snapshot='20260919'):
    configure(snapshot)
    d=search(q,limit,category)
    if json_output:return json.dumps(d,ensure_ascii=False,indent=2)
    text=mace_markdown(d).replace('# 저장 한손 철퇴 조회','# 저장 Base Items 조회')
    text+='\n'+{'found':'저장 출처 검색 결과','not_found':'일치하는 저장 자료 없음','filtered_out':'현재 분류 필터에 해당하는 결과 없음','invalid_filter':'알 수 없는 분류 필터'}[d['status']]
    for page in d['results']:
        for card in page['list_cards']:
            heading='### 목록 카드 '+escape(card['source_row_id']);text=text.replace(heading,heading+' · '+card['role'])
    sources='\n'.join('- 목록 출처 '+escape(json.dumps({'id':c['source_row_id'],'role':c['role'],'source':c['source'],'container_context':c['container_context']},ensure_ascii=False)) for p in d['results'] for c in p['list_cards'])
    notices='\n'.join('- '+x.get('record_id',x.get('source_row_id',''))+' · '+escape(n['text']).replace('\n','<br>') for p in d['results'] for x in p['list_cards']+p['detail_expressions'] for n in x['fields'].get('source_notices',[]))
    utility='\n'.join('- '+x.get('record_id',x.get('source_row_id',''))+' · '+escape(n['text']).replace('\n','<br>') for p in d['results'] for x in p['list_cards']+p['detail_expressions'] for n in x['fields'].get('utility_effects',[]))
    text+='\n### utilityMod 효과 (발동 조건과 구분)\n'+(utility or '해당 효과 블록 미표기')
    return text+'\n'+sources+'\n### 원문 사용 안내·조건 (다른 수치에 합산하지 않음)\n'+(notices or '해당 안내 블록 미표기')
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--build',action='store_true',required=True);ap.add_argument('--snapshot',default='20260919');args=ap.parse_args();configure(args.snapshot);build()
