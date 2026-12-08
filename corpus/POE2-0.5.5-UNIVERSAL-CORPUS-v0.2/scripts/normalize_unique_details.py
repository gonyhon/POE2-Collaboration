"""저장된 고유 상세 HTML만 정규화/검증한다. 기존 조회 및 DB에 연결하지 않는다."""
from collections import Counter, defaultdict
import subprocess
import sys
from collect_unique_details import OUT, PROBE, ROOT, DOM, sha, load, save, parse, guard, now

def main():
    manifest=load(OUT/'manifest.json');candidates=load(OUT/'candidates.json')['pages'];known={r['requested_url']:r for r in manifest['records']}
    pages=[];unresolved=[];coverage=Counter({k:0 for k in ['itemName','typeLine','property','requirements','implicitMod','explicitMod','base_metadata','embedded_item_examples','cultivated_rows','unique_internal_id_verified','calculation_fully_verified','official_english_verified']});checks=[]
    for r in manifest['records']:
        body=(ROOT/r['path']).read_bytes()
        checks.append(sha(body)==r['sha256'] and len(body)==r['bytes'])
        if r['response_status']!=200:continue
        html=body.decode('utf-8',errors='replace');p=parse(html,r['requested_url']);p['source']=r
        p['candidate_source']=next((c for c in candidates if c['page_url']==r['requested_url']),None)
        p['source_row_linkage']='페이지 수준 출처 연결. 팝업별 게임 표현 확정 연결 아님.'
        # Retain source classes that have not yet been semantically classified.
        p['all_popup_source_text_preserved']=True
        dom=DOM(html).root
        raw_popups=[n for n in dom.walk() if n.cls('newItemPopup')]
        checks.append(len(raw_popups)==len(p['popups']))
        for original,extracted in zip(raw_popups,p['popups']):
            checks.append(original.text()==extracted['text'])
            for field in extracted['fields']:
                if field['field']=='property':
                    field['display_kind']='base_display' if extracted['role']=='base_display' else ('source_marked_augmented_display' if 'colourAugmented' in field['colour_markers'] else 'context_unconfirmed')
            for cls in ['property','requirements','implicitMod','explicitMod','mutatedMod']:
                checks.append([n.text() for n in original.walk() if n.cls(cls)]==[f['text'] for f in extracted['fields'] if f['field']==cls])
            extracted['unclassified_blocks']=[{'line':n.line,'class':n.a.get('class',''),'text':n.text()} for n in original.walk() if n.tag=='div' and n.a.get('class') and not any(hasattr(c,'tag') and c.tag=='div' for c in n.children) and not any(n.cls(c) for c in ['itemName','typeLine','property','requirements','implicitMod','explicitMod','mutatedMod'])]
        checks.append(sum(1 for n in dom.walk() if n.cls('mutatedMod'))==sum(1 for c in p['cultivated_rows']+p['mutation_comparison_rows'] for f in c['fields'] if f['field']=='mutatedMod')+len(p['unclassified_mutated_blocks']))
        p['field_status']={}
        unique=[v for v in p['popups'] if v['role']=='unique_display']
        for field in ['itemName','typeLine','property','requirements','implicitMod','explicitMod']:
            present=any(f['field']==field for v in unique for f in v['fields'])
            p['field_status'][field]='원문 확보' if present else ('정상 페이지에 해당 블록 표기 없음' if p['status']=='success' else '파싱 실패로 확인 불가')
            if p['candidate_source'] and present:coverage[field]+=1
        p['field_status'].update(base_metadata='직접 표기 확보' if p['base_metadata'] else '베이스 상세 추가 확인 필요',unique_internal_id=p['unique_internal_id']['status'],calculation_context='추출/해석 미확정',game_representation='연결 미확정',official_english='공식 대조 미완료',embedded_example='원문 확보' if p['embedded_item_examples'] else '표기 없음')
        if p['candidate_source']:
            for key in ['base_metadata','embedded_item_examples','cultivated_rows']:
                if p[key]:coverage[key]+=1
        pages.append(p)
    page_by_url={p['source']['requested_url']:p for p in pages}
    outcomes=[]
    for c in candidates:
        r=known.get(c['page_url']);p=page_by_url.get(c['page_url'])
        state='not_attempted' if not r else ('collection_failure' if r['response_status']!=200 else (p['status'] if p else 'parse_failure'))
        outcome={'candidate':c,'collection_status':state,'response':r,'representation_linkage':'연결 미확정','normalized_page_url':p['source']['requested_url'] if p else None}
        outcome['source_row_links']=[{'source_row':v,'linkage':'page_source_only',
            'candidate_popup_ids':[x['source_representation_id'] for x in p['popups'] if x['role']=='unique_display'] if p else [],
            'observed_cultivated_row_lines':[x['line'] for x in p['cultivated_rows']] if p else [],
            'limit':'이전 snapshot 행에서 상세 URL로의 연결만 확정. 현재 팝업/일반/Cultivated의 게임 동일성 미확정.'} for v in c['representations']]
        outcomes.append(outcome)
        unresolved.append({'page_url':c['page_url'],'source_rows':c['source_rows'],'collection_status':state,
            'issues':(['수집/파싱 미해결'] if state!='success' else [])+['고유 내부 ID 및 게임 표현 확정 연결 미완료','버전 인증 미완료','기본/표시 수치의 계산 조건 미확정','공식 영문명/언어 연결 추가 대조 필요'],
            'unclassified_popup_locations':[{'id':x['source_representation_id'],'line':x['line'],'class':x['class']} for x in p['popups'] if x['role']=='context_unconfirmed'] if p else [],
            'parsing_errors':p['errors'] if p else [],
            'field_status':p['field_status'] if p else {},'evidence_path':r['path'] if r else None})
    finals=defaultdict(list)
    for c in candidates:
        r=known.get(c['page_url'])
        if r and r.get('final_url'):finals[r['final_url']].append(c['page_url'])
    refs=load(ROOT/'derived/unique_reference/reference.json')
    allrows=[row for c in candidates for row in c['source_rows']]
    checks.append(sorted(allrows)==sorted(r['row_id'] for r in refs['rows']))
    checks.append(len(outcomes)==len(candidates)==len({c['page_url'] for c in candidates}))
    checks.append(all(r['collected_at']==next(x for x in load(PROBE/'manifest.json')['records'] if x['path']==r['reused_from'])['collected_at'] for r in manifest['records'] if r.get('reused_from')))
    before=load(OUT/'protected_before.json');after=guard();save(OUT/'protected_after.json',after)
    checks.append(before==after)
    normal={'status':'AUDITED_PARTIAL','version':'version_unconfirmed','pages':pages,'candidate_outcomes':outcomes,
        'redirect_groups':[{'final_url':k,'requested_urls':v} for k,v in finals.items() if len(v)>1],
        'official_english_evidence':{'path':'research/unique_detail_probe/official_english_note.md','names':["Brynhand\'s Mark",'Bramblejack'],'scope':'과거 공식 패치노트 영문 사용 확인. 현행 레코드/표현 확정 연결 아님.'}}
    old=load(OUT/'normalized.json') if (OUT/'normalized.json').exists() else None
    stable=old==normal if old else None
    save(OUT/'normalized.json',normal);save(OUT/'unresolved.json',unresolved)
    candidate_pages=[p for p in pages if p['candidate_source']]
    summary={'candidate_urls':len(candidates),'source_rows':len(allrows),'collection_outcomes':dict(Counter(x['collection_status'] for x in outcomes)),
        'saved_response_records':len(manifest['records']),'reused_records':sum(bool(r.get('reused_from')) for r in manifest['records']),
        'candidate_unique_popups':sum(v['role']=='unique_display' for p in candidate_pages for v in p['popups']),
        'candidate_cultivated_rows':sum(len(p['cultivated_rows']) for p in candidate_pages),
        'candidate_embedded_examples':sum(len(p['embedded_item_examples']) for p in candidate_pages),
        'field_coverage_pages':{k:{'pages':v,'denominator':len(candidates),'percent':round(v/len(candidates)*100,2)} for k,v in coverage.items()},
        'protected_files':len(before),'protected_unchanged':before==after,'all_evidence_checks_pass':all(checks),'deterministic_repeat':stable}
    save(OUT/'validation.json',dict(summary,python=sys.executable,command=sys.argv,status='PASS' if all(checks) else 'FAIL'))
    save(OUT/'field_coverage.json',summary['field_coverage_pages'])
    print(__import__('json').dumps(summary,ensure_ascii=False),flush=True)
    if not all(checks):raise SystemExit(1)
if __name__=='__main__':main()
