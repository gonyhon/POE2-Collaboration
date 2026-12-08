"""저장 한국어 트리 최소 정리와 읽기 전용 검색. 번역/게임 규칙 해석 없음."""
import argparse, collections, html, json, re
from pathlib import Path
from korean_passive_materials import ROOT, SNAPSHOT, load, save, digest, folder

def snapshot_path(snapshot):
    if not re.fullmatch(r'[A-Za-z0-9_-]+', snapshot):
        raise ValueError('잘못된 snapshot 이름')
    return ROOT/'derived/korean_passives'/snapshot

def display(value):
    # 출처의 [내부키|표시 문구]만 기계적으로 표시. 자동 번역하지 않는다.
    return html.unescape(re.sub(r'\[([^\[\]|]+)\|([^\[\]]+)\]', r'\2', value))

def escape(value):
    return html.escape(str(value), quote=False).replace('\\','\\\\').replace('|','\\|').replace('*','\\*').replace('_','\\_').replace('[','\\[').replace(']','\\]').replace('`','\\`').replace('#','\\#').replace('\n','<br>')

def build(snapshot=SNAPSHOT):
    manifest=load(folder(snapshot)/'manifest.json')
    sources=[r for r in manifest if '/data/passive-skill-tree/' in r['request_url'] and 'data_kr.json' in r['request_url']]
    if len(sources)!=1: raise ValueError('한국어 트리 원문 한 개를 지정하는 snapshot이 필요합니다.')
    src=sources[0]; blob=(ROOT/src['path']).read_bytes()
    assert len(blob)==src['bytes'] and digest(blob)==src['sha256']
    tree=json.loads(blob)
    official=load(ROOT/'derived/character_system/normalized.json')
    ob=(ROOT/official['source']['local_path']).read_bytes()
    assert digest(ob)==official['source']['sha256']
    original=json.loads(ob)
    index={field:collections.defaultdict(list) for field in ('id','skill')}
    for space in ('nodes','skillOverrides'):
        for key,node in original[space].items():
            for field in index:
                val=node.get(field)
                if val is not None and val!='': index[field][str(val)].append((space,key))
    rows=[]
    for key,node in tree['nodes'].items():
        pointer='/nodes/'+key.replace('~','~0').replace('/','~1')
        matches=collections.defaultdict(list)
        for field in index:
            val=node.get(field)
            if val is not None and val!='':
                for space,target in index[field].get(str(val),[]):
                    matches[(space,target)].append({'source_field':field,'source_value':val,'official_field':field,'comparison':'identifier_string_match'})
        candidates=[]
        for (space,target),evidence in matches.items():
            candidates.append({'space':space,'pointer':f'/{space}/{target}','record_id':official['source']['commit']+f':/{space}/{target}','evidence':evidence,'effect_version_identity':'unconfirmed','in_game_validation':'unverified'})
        if len(candidates)>1: status='multiple_candidates'
        elif candidates: status='id_and_skill_match' if len(candidates[0]['evidence'])==2 else candidates[0]['evidence'][0]['source_field']+'_only_match'
        else: status='no_official_match' if any(node.get(f) is not None for f in index) else 'identifier_absent'
        stats=node.get('stats')
        state='absent' if 'stats' not in node else 'null' if stats is None else 'empty_array' if stats==[] else 'display_strings' if isinstance(stats,list) and all(isinstance(s,str) for s in stats) else 'unsupported_structure'
        texts=[{'index':i,'pointer':pointer+'/stats/'+str(i),'raw':s,'display':display(s)} for i,s in enumerate(stats)] if state=='display_strings' else []
        name=node.get('name')
        rows.append({'source_row_id':f'ko-tree:{snapshot}:{key}','pointer':pointer,'source_key':key,'raw':node,
            'name':name,'effects':texts,'stats_state':state,
            'source_scope':'root' if key=='root' else 'ascendancy' if 'ascendancyName' in node else 'general',
            'korean_name_observed':isinstance(name,str) and bool(re.search('[가-힣]',name)),
            'placeholder_observed':isinstance(name,str) and ('[DNT' in name or '[UNUSED' in name),
            'effect_attribution':'same_source_node_stats' if texts else 'no_display_effects_extracted',
            'official_match_status':status,'official_candidates':candidates})
    counts={'source_nodes':len(rows),'scopes':dict(collections.Counter(r['source_scope'] for r in rows)),
        'match_status':dict(collections.Counter(r['official_match_status'] for r in rows)),
        'stats_states':dict(collections.Counter(r['stats_state'] for r in rows)),
        'korean_name_rows':sum(r['korean_name_observed'] for r in rows),'effect_strings':sum(len(r['effects']) for r in rows),
        'korean_effect_rows':sum(any(re.search('[가-힣]',e['raw']) for e in r['effects']) for r in rows),
        'placeholder_rows':sum(r['placeholder_observed'] for r in rows)}
    covered={c['pointer'] for r in rows for c in r['official_candidates']}
    counts['official_coverage']={s:{'total':len(original[s]),'identifier_candidate_targets':sum(f'/{s}/{k}' in covered for k in original[s])} for s in ('nodes','skillOverrides')}
    result={'status':'AUDITED_PARTIAL','snapshot':snapshot,'source':src,'official_source':official['source'],
        'limitations':['식별 문자열 대응은 효과·버전 동일성이나 인게임 인증이 아님','stats는 출처 표시 문자열이며 내부 stat ID/수치 모델이 아님','공식 대체 레이어를 적용하지 않음','root·빈 효과·DNT를 사용 가능 노드나 효과 0으로 해석하지 않음'],
        'counts':counts,'records':rows}
    out=snapshot_path(snapshot);save(out/'records.json',result)
    save(out/'unresolved.json',{'rows':[{'source_row_id':r['source_row_id'],'match_status':r['official_match_status'],'stats_state':r['stats_state'],'placeholder':r['placeholder_observed']} for r in rows if not r['korean_name_observed'] or not r['effects'] or r['official_match_status'] not in ('id_and_skill_match','skill_only_match','id_only_match')],
        'official_without_candidates':[f'/{s}/{k}' for s in ('nodes','skillOverrides') for k in original[s] if f'/{s}/{k}' not in covered],
        'not_collected':['영어 tree JSON','한국어 별도 skillOverrides/alternate 트리','일반 패시브 개별 상세 페이지'],
        'source_field_absence':['일괄 JSON에 별도 skillOverrides 영역 없음; 대체 효과 미확보 여부는 공식 대상별로 확인 필요']})
    for scope in ('general','ascendancy','root'):
        lines=[f'# 한국어 패시브 색인: {scope}', '', 'AUDITED_PARTIAL · version_unconfirmed · 개별 행은 게임 내 사용 가능 항목 수가 아닙니다.', '', '이름·ID로 `search_corpus.py 검색어 --korean-passives` 조회. 효과와 전체 원문은 records.json에 보존.', '', '|한국어/원문 이름|출처 행 ID|내부 ID|대응 상태|','|---|---|---|---|']
        for r in rows:
            if r['source_scope']==scope:lines.append('|'+ '|'.join(escape(v) for v in (r['name'] if r['name'] is not None else '원문 name 필드 없음',r['source_row_id'],r['raw'].get('id'),r['official_match_status']))+'|')
        p=ROOT/'docs/korean_passives'/snapshot/(scope+'.md');p.parent.mkdir(parents=True,exist_ok=True);p.write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps(counts,ensure_ascii=False,indent=2))
    return result

def search(query,snapshot=SNAPSHOT,limit=30):
    data=load(snapshot_path(snapshot)/'records.json'); q=query.casefold(); found=[]
    for row in data['records']:
        evidence=[]
        fields=[('source_row_id',row['source_row_id']),('pointer',row['pointer']),('source_key',row['source_key']),('name',row['name']),('id',row['raw'].get('id')),('skill',row['raw'].get('skill'))]
        for field,val in fields:
            if val is not None and q in str(val).casefold():evidence.append({'field':field,'raw':val,'mode':'exact_casefold' if q==str(val).casefold() else 'substring_casefold'})
        for e in row['effects']:
            if q in e['raw'].casefold() or q in e['display'].casefold():evidence.append({'field':'stats','index':e['index'],'raw':e['raw'],'mode':'substring_casefold_raw_or_display','pointer':e['pointer']})
        if evidence:found.append(dict(row,search_evidence=evidence))
    return {'status':'found' if found else 'not_found','query':query,'snapshot':snapshot,'total':len(found),'shown':len(found[:limit]),'omitted':max(0,len(found)-limit),'source':data['source'],'official_source':data['official_source'],'limitations':data['limitations'],'results':found[:limit]}

def markdown(result):
    src=result['source'];lines=['# 저장 한국어 패시브 조회',f"상태: {result['status']} · 전체 {result['total']} / 표시 {result['shown']} / 생략 {result['omitted']}",f"출처: {src['request_url']} · {src['collected_at_utc']} · {src['version_status']}",f"원문: {src['path']} · SHA-256 {src['sha256']}",f"공식 대응 원본: {result['official_source']['commit']} · commit_labeled_0.5.5",'식별자 대응은 효과·버전 동일성 인증이 아니며 인게임 미검증입니다. 전체 자료: derived/korean_passives/'+result['snapshot']+'/records.json','']
    for r in result['results']:
        lines += ['## '+escape(r['name'] if r['name'] is not None else '원문 이름 필드 없음'),f"- 출처 행: {escape(r['source_row_id'])} · 위치: {escape(r['pointer'])}",f"- 분류: {r['source_scope']} · ID: {escape(r['raw'].get('id'))} · skill: {r['raw'].get('skill')}",f"- 효과 상태: {r['stats_state']} · 귀속: {r['effect_attribution']} · placeholder: {r['placeholder_observed']}"]
        for e in r['effects']:
            lines.append('- 효과 표시 ['+str(e['index'])+']: '+escape(e['display']))
            lines.append('  - 원문: '+escape(e['raw']))
        lines += ['- 공식 대응: '+r['official_match_status']]
        for c in r['official_candidates']:lines.append('- '+escape(c['record_id'])+' · '+escape(json.dumps(c['evidence'],ensure_ascii=False)))
        lines += ['- 검색 근거: '+escape(json.dumps(r['search_evidence'],ensure_ascii=False)),'']
    return '\n'.join(lines)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--snapshot',default=SNAPSHOT);a=ap.parse_args();build(a.snapshot)
