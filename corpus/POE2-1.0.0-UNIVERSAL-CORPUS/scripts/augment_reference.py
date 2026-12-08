"""저장 augment 전체 정리와 읽기 전용 최소 조회. 웹/DB/수치 계산 없음."""
import argparse
import collections
import hashlib
import json
from pathlib import Path
from modifier_pages_lookup import plain, escape

ROOT=Path(__file__).resolve().parents[1]
OUTPUT=ROOT/'derived/augment_reference/reference.json'
NOTICE='AUDITED_PARTIAL · version_unconfirmed. 기재 대상은 실제 장착 가능성이 아닙니다. Metadata 문자열 일치는 효과·버전 동일성 인증이 아닙니다. 한국어 문장별 stat 대응·인게임 검증 미확정. baseline 0.5 보충·수치 역산 없음.'
def load(path):return json.loads(path.read_text(encoding='utf-8-sig'))
def save(path,value):
    path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def pointer(*parts):return '/'+ '/'.join(str(p).replace('~','~0').replace('/','~1') for p in parts)
def state(raw,key):
    if key not in raw:return 'field_absent'
    v=raw[key]
    return 'null' if v is None else 'empty_array' if v==[] else 'empty_object' if v=={} else 'empty_string' if v=='' else 'source_present'
def provenance(row,local_path):
    result={'url':row.get('url',row.get('request_url')),'final_url':row.get('final_url'),'local_path':local_path,
        'collected_at':row.get('collected_at',row.get('fetched_at')),'collection_time_status':'recorded' if row.get('collected_at',row.get('fetched_at')) else 'not_recorded',
        'version_status':row.get('version_status','version_unconfirmed'),'sha256':row.get('sha256'),
        'http_status':row.get('http_status',row.get('status')),'bytes':row.get('bytes')}
    result['recording_status']={k:'not_recorded' if v is None else 'recorded' for k,v in result.items() if k not in ('version_status','collection_time_status')}
    result['version_basis']='source_manifest' if 'version_status' in row else '버전 인증 근거 미기록; version_unconfirmed로 분리'
    return result

def build():
    probe=ROOT/'research/modifier_source_probe'
    manifest=load(probe/'manifest.json')
    src=next(r for r in manifest if r['url']=='https://repoe-fork.github.io/poe2/augments.min.json')
    path=probe/src['path'];blob=path.read_bytes()
    if hashlib.sha256(blob).hexdigest()!=src['sha256']:raise ValueError('augment 원문 해시 불일치')
    original=json.loads(blob);sources={'augment':provenance(src,path.relative_to(ROOT).as_posix())}
    basepath=ROOT/'raw/repoe/base_items.min.json';bases=load(basepath)
    base_manifest=next(r for r in load(ROOT/'snapshot_manifest.json')['records'] if r['path'].replace('\\','/')=='raw/repoe/base_items.min.json')
    if hashlib.sha256(basepath.read_bytes()).hexdigest()!=base_manifest['sha256']:raise ValueError('base 원문 해시 불일치')
    sources['base']=provenance(base_manifest,'raw/repoe/base_items.min.json')
    pilot=load(ROOT/'research/modifier_normalization_pilot/pilot.json')
    pages=load(ROOT/'derived/modifier_pages/normalized.json')
    rows={r['source_row_id']:r for r in pages['rows']};pageidx={p['page_id']:p for p in pages['pages']}
    for s in pages['sources']:sources[s['source_id']]=provenance(s,s['local_path'])
    for s in pilot['sources']:sources['pilot:'+s['source_id']]=provenance(s,s['local_path'])
    # 상세 페이지의 Type Metadata와 class 행의 정확 URL만 연결한다.
    bridges=collections.defaultdict(list);unresolved=[]
    for p in pilot['item_pages']:
        if '/kr/' not in p['url']:continue
        ids=list(dict.fromkeys(r['metadata'] for r in p['metadata_rows']))
        if not ids:continue
        for mid in ids:
            if mid in original:
                bridges[p['url']].append({'metadata':mid,'status':'metadata_string_match' if len(ids)==1 else 'multiple_candidates',
                    'source_id':'pilot:'+p['source']['source_id'],'page_id':p['page_id'],'url':p['url'],
                    'metadata_rows':p['metadata_rows'],'all_metadata_candidates':ids,'effect_version_equivalence':'unconfirmed'})
    linked=collections.defaultdict(list)
    for rel in pages['relationships']:
        if rel['type']!='item_link_category_expression':continue
        matched=[b for url in rel['item_urls'] for b in bridges.get(url,[])]
        for mid in dict.fromkeys(b['metadata'] for b in matched):
            r=rows[rel['source_row_id']];pg=pageidx[r['page_id']]
            proof=[b for b in matched if b['metadata']==mid]
            ambiguity=any(b['status']=='multiple_candidates' for b in proof) or len({b['metadata'] for b in matched})>1 or len(rel['item_urls'])>1
            linked[mid].append({'source_row_id':r['source_row_id'],'source':r['source'],'page_url':pg['url'],
                'page_context':pg['context'],'raw_value':r['raw_value'],'category':r['category'],
                'effect_channel':'ordinary' if r['category']=='socketable' else 'bonded' if r['category']=='bonded' else 'unclassified_preserved',
                'effect_text':plain(r['raw_value']['str']) if isinstance(r['raw_value'].get('str'),str) else None,
                'effect_text_state':state(r['raw_value'],'str'),'relationship':rel,'metadata_evidence':proof,
                'status':'multiple_candidates' if ambiguity else 'metadata_and_exact_url_candidate',
                'sentence_stat_mapping':'unconfirmed','effect_version_equivalence':'unconfirmed','in_game_validation':'unverified'})
    records=[]
    for mid,raw in original.items():
        loc=pointer(mid);names=[];diagnostics=[]
        if mid in bases:
            name=bases[mid].get('name')
            if isinstance(name,str) and name:
                names.append({'value':name,'language':'en','source_id':'base','pointer':pointer(mid,'name'),
                    'status':'metadata_string_match','evidence':{'augment_metadata':mid,'base_metadata':mid},'effect_version_equivalence':'unconfirmed'})
            else:diagnostics.append({'status':'name_not_available','source_id':'base','pointer':pointer(mid,'name')})
        else:diagnostics.append({'status':'base_metadata_not_found','metadata':mid})
        for r in linked[mid]:
            urls={b['url'] for b in r['metadata_evidence']}
            for anchor in r['relationship']['item_link_evidence']:
                if anchor['url'] in urls and anchor['text'].strip():
                    names.append({'value':anchor['text'].strip(),'language':'ko','source_id':r['source']['source_id'],
                        'source_row_id':r['source_row_id'],'source':r['source'],'anchor':anchor,'status':r['status'],
                        'evidence':r['metadata_evidence'],'effect_version_equivalence':'unconfirmed'})
        cats=[]
        for cat,fields in raw.get('categories',{}).items():
            channels=[]
            for channel,prefix in (('ordinary',''),('bonded','bonded_')):
                sk,tk=prefix+'stats',prefix+'stat_text'
                channels.append({'channel':channel,'pointer':pointer(mid,'categories',cat),
                    'stats':fields.get(sk),'stats_state':state(fields,sk),'stats_pointer':pointer(mid,'categories',cat,sk),
                    'stat_text':fields.get(tk),'stat_text_state':state(fields,tk),'stat_text_pointer':pointer(mid,'categories',cat,tk),
                    'sentence_stat_mapping':'unconfirmed','raw_numeric_values_status':'field_absent',
                    'interpretation':'internal_stat_only' if fields.get(sk) and not fields.get(tk) else 'source_display_uninterpreted'})
            unknown={k:v for k,v in fields.items() if k not in ('stats','stat_text','bonded_stats','bonded_stat_text','target')}
            cats.append({'category':cat,'pointer':pointer(mid,'categories',cat),'target':fields.get('target'),'target_state':state(fields,'target'),
                'channels':channels,'uninterpreted_fields':unknown,'raw_value':fields})
        ko_status='multiple_candidates' if any(r['status']=='multiple_candidates' for r in linked[mid]) else 'source_candidates' if linked[mid] else 'no_confirmed_identity_bridge'
        if not linked[mid]:diagnostics.append({'status':'no_confirmed_identity_bridge','note':'한국어 class 행이 없다는 뜻이 아니라 Metadata 연결 근거 미확보'})
        for c in cats:
            for ch in c['channels']:
                if ch['interpretation']=='internal_stat_only':diagnostics.append({'status':'display_text_absent_internal_stat_only','pointer':ch['stats_pointer']})
        records.append({'record_id':src['sha256'][:16]+':'+loc,'metadata':mid,'source':{'source_id':'augment','json_pointer':loc},
            'raw_value':raw,'categories':cats,'names':names,'name_status':'source_names' if names else 'name_unavailable',
            'required_level_state':state(raw,'required_level'),'limit_state':state(raw,'limit'),
            'uninterpreted_fields':{k:v for k,v in raw.items() if k not in ('categories','type_id','type_name','required_level','limit')},
            'korean':{'status':ko_status,'rows':linked[mid]},'diagnostics':diagnostics,
            'raw_numeric_values_status':'field_absent','in_game_validation':'unverified'})
        unresolved.extend({'metadata':mid,**d} for d in diagnostics)
    counts={'records':len(records),'types':dict(collections.Counter(r['raw_value'].get('type_id') for r in records)),
        'categories':sum(len(r['categories']) for r in records),'present_channels':sum(any(c[f+'_state']!='field_absent' for f in ('stats','stat_text')) for r in records for cat in r['categories'] for c in cat['channels']),
        'english_named_records':sum(any(n['language']=='en' for n in r['names']) for r in records),
        'korean_named_records':sum(any(n['language']=='ko' for n in r['names']) for r in records),
        'korean_linked_records':sum(bool(r['korean']['rows']) for r in records),'korean_unlinked_records':sum(not r['korean']['rows'] for r in records),
        'korean_source_rows':sum(len(r['korean']['rows']) for r in records),'internal_stat_only_channels':sum(c['interpretation']=='internal_stat_only' for r in records for cat in r['categories'] for c in cat['channels']),
        'ambiguous_korean_records':sum(r['korean']['status']=='multiple_candidates' for r in records)}
    data={'status':'AUDITED_PARTIAL','notice':NOTICE,'sources':sources,'records':records,'counts':counts}
    save(OUTPUT,data);save(OUTPUT.parent/'unresolved.json',{'items':unresolved,'global_gaps':['원시 StatsValues/BondedStatsValues 배열 미제공','한국어 문장별 stat 대응 미확정','동일 Metadata의 출처별 효과·버전 동일성 미확정','미지 필드는 raw_value와 uninterpreted_fields에 유지']})
    lines=['# 저장 augment 전체 색인','','AUDITED_PARTIAL · version_unconfirmed · [사용법](README.md) · Metadata 단위, 게임 장착 인증 아님.','','|Metadata|확보 이름|유형|category 수|한국어 연결|','|---|---|---|---:|---|']
    for r in records:
        ns=list(dict.fromkeys(n['value'] for n in r['names']))
        lines.append('|'+ '|'.join(escape(v) for v in (r['metadata'],' / '.join(ns),r['raw_value'].get('type_id'),len(r['categories']),r['korean']['status']))+'|')
    idx=ROOT/'docs/augment_reference/INDEX.md';idx.parent.mkdir(parents=True,exist_ok=True);idx.write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps(counts,ensure_ascii=False,indent=2));return data

def search(text,limit=30):
    data=load(OUTPUT);exact_metadata=text.startswith('Metadata/')
    exact=[r for r in data['records'] if r['metadata']==text]
    if exact_metadata:found=exact;mode='exact_metadata'
    else:
        found=[r for r in data['records'] if any(n['value'].casefold()==text.casefold() for n in r['names'])];mode='exact_name_casefold'
        if not found:
            found=[r for r in data['records'] if any(text.casefold() in n['value'].casefold() for n in r['names'])];mode='substring_name_casefold'
    selected=found[:limit];sids={'augment','base'}
    for r in selected:
        sids.update(n['source_id'] for n in r['names'])
        for row in r['korean']['rows']:
            sids.add(row['source']['source_id']);sids.update(p['source_id'] for p in row['metadata_evidence'])
    return {'status':'found' if found else 'not_found','notice':NOTICE,'query':text,'search_mode':mode,'total':len(found),'shown':len(selected),'omitted':max(0,len(found)-limit),
        'sources':{sid:data['sources'][sid] for sid in sorted(sids)},'results':selected}

def markdown(data):
    lines=['# 저장 augment 아이템 조회','',data['notice'],f"상태 {data['status']} · 전체 {data['total']} / 표시 {data['shown']} / 생략 {data['omitted']} · 검색 {data['search_mode']}",'']
    for sid,s in data['sources'].items():lines.append('- 출처 '+escape(sid)+': '+escape(json.dumps(s,ensure_ascii=False)))
    for r in data['results']:
        lines.extend(['','## '+escape(r['metadata']),'','- 원문 위치: '+escape(r['source']['json_pointer']),'- 원시 수치 배열: '+r['raw_numeric_values_status'],
            '- required_level/limit 원문 및 상태: '+escape(json.dumps({k:{'value':r['raw_value'].get(k),'state':r[k+'_state']} for k in ('required_level','limit')},ensure_ascii=False))])
        # 같은 이름의 반복 출처는 묶어 제시하되 모든 출처 행 근거를 유지.
        names=collections.defaultdict(list)
        for n in r['names']:names[(n['language'],n['value'])].append({k:v for k,v in n.items() if k not in ('value','language','anchor','evidence')})
        for (lang,name),evidence in names.items():lines.append('- 이름 ['+lang+']: '+escape(name)+' · 근거 '+escape(json.dumps(evidence,ensure_ascii=False)))
        for c in r['categories']:
            lines.extend(['','### 기재 category: '+escape(c['category']),'','- target 원문/상태: '+escape(json.dumps(c['target'],ensure_ascii=False))+' / '+c['target_state']])
            for ch in c['channels']:
                lines.append('- '+('일반' if ch['channel']=='ordinary' else 'Bonded')+' · stats='+ch['stats_state']+' · 문구='+ch['stat_text_state']+' · '+ch['interpretation'])
                text=ch['stat_text']
                if isinstance(text,list):lines.extend('  - 문구['+str(i)+']: '+escape(t).replace('\n','<br>') for i,t in enumerate(text))
                elif text is not None:lines.append('  - 미해석 문구 원문: '+escape(json.dumps(text,ensure_ascii=False)))
                lines.append('  - 내부 stat 원문: '+escape(json.dumps(ch['stats'],ensure_ascii=False)))
            if c['uninterpreted_fields']:lines.append('- 미해석 필드: '+escape(json.dumps(c['uninterpreted_fields'],ensure_ascii=False)))
        lines.extend(['','### 한국어 class별 별도 출처 영역','',r['korean']['status']+' · 전체 '+str(len(r['korean']['rows']))+'행 모두 표시. 문장별 stat/효과·버전 동일성 미확정.'])
        for row in r['korean']['rows']:
            lines.extend(['- '+escape(row['source_row_id'])+' · '+escape(row['page_url'])+' · '+row['effect_channel'],
                '  - 효과: '+escape(row['effect_text'] if row['effect_text'] is not None else '미기재/해석 미지원').replace('\n','<br>'),
                '  - 원문 위치: '+escape(json.dumps(row['source'],ensure_ascii=False)),
                '  - 연결 상태·Type 근거: '+row['status']+' · '+escape(json.dumps(row['metadata_evidence'],ensure_ascii=False))])
            lines.append('  - 기재 class 맥락: '+escape(json.dumps(row['page_context'],ensure_ascii=False)))
            lines.append('  - 나머지 원문 필드(레벨 등의 의미 미확정): '+escape(json.dumps({k:v for k,v in row['raw_value'].items() if k!='str'},ensure_ascii=False)))
        if r['uninterpreted_fields']:lines.append('- 항목 미해석 필드: '+escape(json.dumps(r['uninterpreted_fields'],ensure_ascii=False)))
        lines.append('- 미확정/자료 공백: '+escape(json.dumps(r['diagnostics'],ensure_ascii=False)))
    return '\n'.join(lines)

def query(text,limit=30,json_output=False):
    result=search(text,limit)
    return json.dumps(result,ensure_ascii=False,indent=2) if json_output else markdown(result)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--build',action='store_true',required=True);ap.parse_args();build()
