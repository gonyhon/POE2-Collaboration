"""한국어 전직 정규화 독립 검증: 원문 DOM, 고정 공식 원본으로 기대값 산출."""
import argparse
import hashlib
import json
from collections import Counter,defaultdict
from urllib.parse import urljoin
import collect_ascendancy_details as c
from ascendancy_html_audit import AuditHTML
from verify_ascendancy_details import independent_links, require, tables_from_html

OUT=c.ROOT/'derived/ascendancy_details'
AREAS=('expressions','popups','effects','other_effect_blocks','hover_links','language_links','svg_elements')

def value(node,html):return dict(character_start=node['start'],character_end=node['end'],html=html[node['start']:node['end']],text=node['text'],tag=node['tag'],attrs=node['attrs'])
def oldraw(node,html):return {k:v for k,v in value(node,html).items() if k not in ('tag','attrs')}
def classes(node):return node['attrs'].get('class','').split()

def validate(n,collection=None):
    collection=collection or c.OUT
    manifest=c.load(collection/'manifest.json');candidate=c.load(collection/'candidates.json')
    indexhtml=(c.ROOT/candidate['source']['local_path']).read_text(encoding='utf-8');doc=AuditHTML(indexhtml)
    heading=next(x for x in doc.rows if x['tag']=='h5' and x['text'].startswith('전직 패시브'))
    parent=doc.rows[heading['parent']];container=next(doc.rows[i] for i in parent['children'] if 'row' in classes(doc.rows[i]))
    cards=[doc.rows[i] for i in container['children'] if 'col' in classes(doc.rows[i])]
    require(len(n['source_rows'])==len(cards),'source_row_count_mismatch')
    for i,(r,card) in enumerate(zip(n['source_rows'],cards)):
        info=next(x for x in doc.rows if card['start']<=x['start']<card['end'] and 'flex-grow-1' in classes(x))
        title=next(doc.rows[j] for j in info['children'] if doc.rows[j]['tag']=='div')
        links=[doc.rows[j] for j in title['children'] if doc.rows[j]['tag']=='a' and 'PassiveSkills' in classes(doc.rows[j])]
        require(len(links)==1,'title_direct_link_unsupported');a=links[0]
        require((r['card_order'],r['korean_title'],r['detail_url'],r['hover_url'])==(i,a['text'],urljoin(c.INDEX_URL,a['attrs']['href']),a['attrs'].get('data-hover')),'source_row_identity_mismatch')
        require(r['source_row_id']==candidate['source']['sha256'][:16]+':card:'+str(i),'source_row_id_mismatch')
        require(r['card']==oldraw(card,indexhtml),'source_card_mismatch')
    require(n['source_rows']==candidate['rows'] and n['index_source']==candidate['source'],'candidate_fields_mismatch')
    data,official_source=c.official.read_input();require(n['official_source']==official_source,'official_source_mismatch')
    require(n['status']=='AUDITED_PARTIAL','status_mismatch')
    require(len(n['pages'])==len(manifest),'page_count_mismatch')
    allrecords={r['record_id']:r for area in AREAS for r in n[area]}
    require(len(allrecords)==sum(len(n[a]) for a in AREAS),'record_id_duplicate')
    expected_scope={'index_candidates':[],'representative_extras':[],'english_candidates':[]};expected_followups=[]
    expected_index={k:defaultdict(list) for k in ('page_url','source_row','poe2db_id','hash','korean_title','popup_type','official_pointer')}
    for row in n['source_rows']:expected_index['korean_title'][row['korean_title']].append(row['source_row_id'])
    seen={a:[] for a in AREAS};seenlinks=[]
    previous={r['request_url']:r for r in c.load(c.PROBE/'manifest.json')}
    for mi,(page,source) in enumerate(zip(n['pages'],manifest)):
        url=source['request_url'];pre=hashlib.sha256(url.encode()).hexdigest()[:16];pid=pre+':page'
        require(page['record_id']==pid and page['source']==source,'page_source_mismatch')
        body=(collection/source['path']).read_bytes();require(len(body)==source['bytes'] and hashlib.sha256(body).hexdigest()==source['sha256'],'html_hash_mismatch')
        html=body.decode('utf-8');doc=AuditHTML(html);nodes=doc.rows;nodebypos={x['start']:x for x in nodes}
        scope='index_candidates' if source['role']=='candidate_detail' else 'representative_extras';expected_scope[scope].append(pid)
        require(source['source_row_ids']==[x['source_row_id'] for x in n['source_rows'] if x['detail_url']==url],'source_row_page_mismatch')
        provenance=dict(page_id=pid,source_url=url,collected_at=source['collected_at'],sha256=source['sha256'],version_status='version_unconfirmed',manifest_pointer='/'+str(mi),manifest_path=(c.OUT/'manifest.json').relative_to(c.ROOT).as_posix(),local_path=(c.OUT/source['path']).relative_to(c.ROOT).as_posix(),source_row_ids=source['source_row_ids'],scope=scope)
        require(page['provenance']==provenance,'provenance_mismatch')
        tables=tables_from_html(html);popups=doc.select('newItemPopup');main=[x for x in popups if 'ascendancyPassivePopup' in classes(x)]
        exprids=[pre+':table:'+str(pos) for pos,rows in tables]
        require(page['identifier_status']==('identifier_table_observed' if tables else 'identifier_table_absent'),'identifier_status_mismatch')
        require(page['structure_status']==('detail_structure_observed' if tables else 'structure_unconfirmed'),'structure_status_mismatch')
        expected_index['page_url'][url].append(pid)
        for x in source['source_row_ids']:expected_index['source_row'][x].append(pid)
        def within(x,parent):return parent['start']<=x['start'] and x['end']<=parent['end']
        def parent_popup(x):
            matches=[p for p in popups if within(x,p)]
            return min(matches,key=lambda p:p['end']-p['start']) if matches else None
        def check_record(area,x,i):
            kind='table' if area=='expressions' else 'popup' if area=='popups' else area
            rid=pre+':'+kind+':'+str(x['start']);require(rid in allrecords,'missing_record:'+rid);r=allrecords[rid]
            require(r['page_id']==pid and r['order']==i and r['source']==provenance,'record_source_order_mismatch:'+rid)
            require(r['raw']['character_start']==x['start'] and r['raw']['character_end']==x['end'],'record_offset_mismatch:'+rid)
            require(r['raw']['html']==html[x['start']:x['end']],'record_html_mismatch:'+rid)
            require(r['raw']['text']==x['text'],'record_text_mismatch:'+rid)
            require(r['raw']==value(x,html),'record_raw_mismatch:'+rid);seen[area].append(rid);return r
        for i,p in enumerate(popups):
            r=check_record('popups',p,i);is_main='ascendancyPassivePopup' in classes(p)
            typ=next((x for x in classes(p) if x not in ('newItemPopup','item-popup--poe2','p-1','text-center')),'unclassified')
            require(r['popup_type']==typ and r['popup_id']==p['attrs'].get('id'),'popup_type_mismatch')
            require(r['role']==('main_ascendancy_popup' if is_main else 'embedded_additional_popup'),'popup_role_mismatch')
            require(r['expression_ids']==(exprids if is_main else []),'popup_expression_mismatch')
            require(r['names']==[value(x,html) for x in nodes if within(x,p) and 'itemName' in classes(x)],'popup_names_mismatch')
            props=[]
            for x in nodes:
                if within(x,p) and 'property' in classes(x):
                    anchors=[dict(oldraw(a,html),attrs=a['attrs'],url=urljoin(url,a['attrs']['href'])) for a in nodes if within(a,x) and a['tag']=='a' and a['attrs'].get('href')]
                    props.append(dict(value(x,html),links=anchors))
            require(r['properties']==props,'popup_properties_mismatch');expected_index['popup_type'][typ].append(r['record_id'])
        for i,(start,rows) in enumerate(tables):
            x=nodebypos[start];r=check_record('expressions',x,i);eid=exprids[i]
            require(r['expression_id']==eid and r['main_popup_ids']==[pre+':popup:'+str(x['start']) for x in main],'expression_binding_mismatch')
            require(r['popup_binding']==('same_page_unique_ascendancy_class' if len(main)==len(tables)==1 else 'multiple_context_candidates'),'expression_context_mismatch')
            require([(a['label'],a['value']) for a in r['rows']]==rows,'attribute_rows_mismatch')
            # 모든 행 원문/텍스트/순서도 검사한다.
            rawrows=[z for z in nodes if within(z,x) and z['tag']=='tr' and len([j for j in z['children'] if nodes[j]['tag'] in ('td','th')])==2]
            for rr,rawrow in zip(r['rows'],rawrows):
                require(all(rr[k]==v for k,v in oldraw(rawrow,html).items()),'attribute_row_source_mismatch')
                cells=[nodes[j] for j in rawrow['children'] if nodes[j]['tag'] in ('td','th')];cell=cells[1]
                anchors=[dict(oldraw(a,html),attrs=a['attrs'],url=urljoin(url,a['attrs']['href'])) for a in nodes if within(a,cell) and a['tag']=='a' and a['attrs'].get('href')]
                require(rr['value_html']==html[cell['start']:cell['end']] and rr['links']==anchors,'attribute_cell_source_mismatch')
            ids,hashes,status,space,cs=independent_links(rows,data);status={'id_hash_conflict':'conflicting_identifiers','no_official_counterpart':'official_target_not_found','insufficient_evidence':'identifier_table_absent'}.get(status,status)
            require(r['poe2db_ids']==[v for k,v in rows if k=='ID'] and r['passive_skills_hashes']==[v for k,v in rows if k=='PassiveSkillsHash'],'expression_identifier_mismatch')
            links=[l for l in n['official_links'] if l['expression_id']==eid];require(len(links)==1,'official_link_count_mismatch');link=links[0];seenlinks.append(link['record_id'])
            require(link['record_id']==eid+':official' and link['page_id']==pid and link['source']==provenance,'official_link_source_mismatch')
            require((link['ids'],link['hashes'],link['status'],link['candidate_space'])==(ids,hashes,status,space),'official_status_mismatch')
            require([(m['pointer'],m['id_match'],m['hash_match'],m['internal_id'],m['skill'],str(m['object_key']),m['name']) for m in link['candidates']]==cs,'official_candidates_mismatch')
            for m in link['candidates']:
                require(m['area']==m['pointer'].split('/')[1] and m['record_id']==c.official.rid(m['pointer']) and m['key_string_also_matches']==(str(m['object_key']) in hashes),'official_namespace_mismatch')
            require(link['effect_equivalence']==link['version_equivalence']==link['effect_version_equivalence']=='unconfirmed' and link['in_game_verification']=='unverified','uncertainty_lost')
            # 원본 overridePair 범위를 다시 찾고 저장 관계의 소유자/양측 숫자를 대조한다.
            pair_expect=[];targets={m['pointer'] for m in link['candidates']}
            for p,val in c.official.walk(data):
                if p.endswith('/overridePairs') and isinstance(val,dict):
                    for order,(old,new) in enumerate(val.items()):
                        refs={'/'+a+'/'+str(k) for a in ('nodes','skillOverrides') for k in (old,new) if str(k) in data[a]}
                        if refs&targets:pair_expect.append((p+'/'+old,p.rsplit('/',1)[0],order,old,new))
            require([(rel['pointer'],rel['owner_pointer'],rel['order'],rel['original']['reference_value'],rel['replacement']['reference_value']) for rel in link['override_pairs']]==pair_expect,'override_pair_evidence_mismatch')
            for rel,(rp,owner,order,old,new) in zip(link['override_pairs'],pair_expect):
                def side(value):
                    targets=[dict(pointer='/'+area+'/'+str(value),record_id=c.official.rid('/'+area+'/'+str(value)),area=area) for area in ('nodes','skillOverrides') if str(value) in data[area]]
                    return dict(reference_value=value,searched_areas=['nodes','skillOverrides'],candidates=targets,status='resolved_reference' if len(targets)==1 else 'unresolved_reference' if not targets else 'multiple_candidates')
                require(rel==dict(relation_id=c.official.rid(rp)+':override',kind='override',owner_pointer=owner,owner_record_id=c.official.rid(owner),pointer=rp,order=order,original=side(old),replacement=side(new)),'override_target_mismatch')
            for x in r['poe2db_ids']:expected_index['poe2db_id'][x].append(eid)
            for x in r['passive_skills_hashes']:expected_index['hash'][x].append(eid)
            for x in link['candidates']:expected_index['official_pointer'][x['pointer']].append(eid)
            if status!='id_hash_match':expected_followups.append(dict(kind='link_unconfirmed',page_id=pid,expression_id=eid,status=status))
            elif space=='skillOverrides_candidate':expected_followups.append(dict(kind='representative_scope',page_id=pid,expression_id=eid,status=status,reason='정상 대체 레코드 후보; 적용/버전은 후속 확인, 연결 실패 아님'))
        svg=[x for x in nodes if x['tag']=='svg']
        selected=dict(effects=doc.select('implicitMod'),other_effect_blocks=[x for x in nodes if any(k in classes(x) for k in ('explicitMod','qualityMod'))],
            hover_links=[x for x in nodes if x['tag']=='a' and x['attrs'].get('data-hover')],
            language_links=[x for x in nodes if x['tag']=='a' and 'dropdown-item' in classes(x) and x['attrs'].get('href','').startswith(('/us/','/kr/')) and ('English' in x['text'] or '한국어' in x['text'])],
            svg_elements=[x for x in nodes if any(within(x,s) for s in svg)])
        for area,items in selected.items():
            for i,x in enumerate(items):
                r=check_record(area,x,i);pop=parent_popup(x);mainpop=pop is not None and 'ascendancyPassivePopup' in classes(pop)
                require(r['popup_record_id']==(pre+':popup:'+str(pop['start']) if pop else None),'effect_popup_mismatch')
                require(r['expression_ids']==(exprids if mainpop else []),'effect_expression_mismatch')
                require(r['context']==('main_ascendancy_popup' if mainpop else 'embedded_additional_popup' if pop else 'page_context'),'effect_context_mismatch')
                if area in ('hover_links','language_links'):
                    target=urljoin(url,x['attrs'].get('href',''));require(r['url']==target and r['hover_url']==x['attrs'].get('data-hover'),'anchor_link_mismatch')
                    if area=='language_links' and '/us/' in target:expected_scope['english_candidates'].append(dict(url=target,source_page_id=pid,language_link_id=r['record_id'],status='not_collected',previous_local_source=previous.get(target)))
                if area=='svg_elements':require(r['interpretation']=='source_drawing_only_not_allocation_rule','svg_interpretation_mismatch')
        for area in AREAS:require(page['record_ids'][area]==[r for r in seen[area] if allrecords[r]['page_id']==pid],'page_record_binding_mismatch')
        assembled=''.join(x['literal'] if 'literal' in x else allrecords[x['record_ref']]['raw']['html'] for x in page['html_parts'])
        require(assembled.encode('utf-8')==body,'html_reconstruction_mismatch')
        if not tables:expected_followups.append(dict(kind='structure_unconfirmed',page_id=pid,status='identifier_table_absent',reason='클래스 맥락; 패시브 상세로 승격하지 않음'))
    for area in AREAS:require([r['record_id'] for r in n[area]]==seen[area],'missing_or_extra_records:'+area)
    require([l['record_id'] for l in n['official_links']]==seenlinks,'missing_or_extra_official_links')
    require(n['scopes']==expected_scope,'scope_mismatch');require(n['followups']==expected_followups,'diagnostic_mismatch')
    result=dict(status='PASS',counts={a:len(n[a]) for a in ('source_rows','pages',*AREAS)},
        korean_title_count=len({r['korean_title'] for r in n['source_rows']}),popup_roles=dict(Counter(r['role'] for r in n['popups'])),
        popup_types=dict(Counter(r['popup_type'] for r in n['popups'])),official_statuses=dict(Counter(l['status'] for l in n['official_links'])),
        full_html_bytes_reconstructed=True,effect_text_independently_extracted=True)
    return result,{k:dict(v) for k,v in expected_index.items()}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--input',type=c.Path,default=OUT/'normalized.json');p.add_argument('--output',type=c.Path);a=p.parse_args()
    try:
        n=c.load(a.input);result,index=validate(n)
        if a.input.name=='normalized.json':
            require(c.load(a.input.parent/'index.json')==index,'index_mismatch')
            require(c.load(a.input.parent/'official_links.json')==dict(official_source=n['official_source'],links=n['official_links']),'official_links_file_mismatch')
            un=c.load(a.input.parent/'unresolved.json');require(un['items']==n['followups'] and un['english_candidates']==n['scopes']['english_candidates'],'unresolved_file_mismatch')
        if a.output:c.save(a.output,result)
        print(json.dumps(result,ensure_ascii=False))
    except (ValueError,KeyError,TypeError,IndexError,OSError) as e:
        print(json.dumps(dict(status='FAIL',error=str(e)),ensure_ascii=False));raise SystemExit(1)

if __name__=='__main__':main()
