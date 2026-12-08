"""저장 HTML 재조립·행·식별·관계·색인 검증. 오프라인 전용."""
import argparse
import json
from collections import defaultdict, Counter
from pathlib import Path
import normalize_modifier_pages as n
import normalize_modifier_pilot as p

def validate(data,collection=n.COLLECTION):
    manifest=p.read(collection/'manifest.json');rows={r['source_row_id']:r for r in data['rows']}
    if len(rows)!=len(data['rows']):raise ValueError('출처 행 ID 중복')
    if data['sources']!=[dict(r,source_id=n.hashlib.sha256(r['request_url'].encode()).hexdigest()[:16],local_path=(collection/r['path']).relative_to(n.ROOT).as_posix(),manifest_pointer=p.pointer('records',i)) for i,r in enumerate(manifest['records'])]:raise ValueError('출처 manifest 불일치')
    expected_indexes={k:defaultdict(list) for k in ('page','category','explicit_mod_id','crafting_item')}
    visited=[];object_count=0;expected_relationships=[];expected_issues=[]
    for src in data['sources']:
        path=n.ROOT/src['local_path'];text=path.read_text(encoding='utf-8')
        if n.sha(path)!=src['sha256'] or path.stat().st_size!=src['bytes']:raise ValueError('원문 해시 불일치')
        originals=p.extract_views(text)
        pages=[v for v in data['pages'] if v['source_id']==src['source_id']]
        if len(pages)!=len(originals):raise ValueError('객체 누락')
        for vi,(page,original) in enumerate(zip(pages,originals)):
            object_count+=1;pid=f'{src["source_id"]}:view:{vi}'
            if page['page_id']!=pid or page['view_index']!=vi or page['url']!=src['request_url']:raise ValueError('페이지 연결 오류')
            if (page['character_start'],page['character_end'])!=(original['character_start'],original['character_end']):raise ValueError('객체 위치 오류')
            # 저장 위치의 엄격 JSON을 직접 재해독한다. 원문 key 순서/자료형 포함 비교.
            raw=json.loads(text[page['character_start']:page['character_end']],object_pairs_hook=p.strict_object,parse_constant=p.reject_constant)
            if page['object_key_order']!=list(raw):raise ValueError('객체 key 순서/중복 오류')
            categories={c['category']:c for c in page['categories']}
            if len(categories)!=len(page['categories']):raise ValueError('분류 중복')
            expected_context={k:x for k,x in raw.items() if k in n.CONTEXT or not isinstance(x,list)}
            if n.fingerprint(page['context'])!=n.fingerprint(expected_context):raise ValueError('맥락 누락/추가/자료형 오류')
            if list(categories)!=[k for k in raw if k not in expected_context]:raise ValueError('category 누락/추가/순서 오류')
            rebuilt={};expected_indexes['page'][pid]
            for key in page['object_key_order']:
                if key in page['context']:
                    rebuilt[key]=page['context'][key]
                    if key not in n.CONTEXT:expected_issues.append(dict(status='interpretation_unsupported',reference=pid,field=key,scope='context'))
                    continue
                cat=categories[key];expected_indexes['category'][key];values=[]
                if key not in n.KNOWN_CATEGORIES:expected_issues.append(dict(status='interpretation_unsupported',reference=pid,category=key,scope='category'))
                if cat['state']!=('source_rows' if cat['source_row_ids'] else 'explicit_empty_array'):raise ValueError('빈 배열 상태 오류')
                for ordinal,rid in enumerate(cat['source_row_ids']):
                    row=rows[rid];visited.append(rid)
                    expected_id=f'{pid}:{p.pointer(key,ordinal)}'
                    loc=dict(source_id=src['source_id'],local_path=src['local_path'],view_index=vi,json_pointer=p.pointer(key,ordinal),character_start=page['character_start'],character_end=page['character_end'])
                    if rid!=expected_id or row['source']!=loc or row['category']!=key or row['page_id']!=pid or row['ordinal']!=ordinal:raise ValueError('출처 행 연결 오류')
                    value=row['raw_value'];values.append(value)
                    expected_indexes['page'][pid].append(rid);expected_indexes['category'][key].append(rid)
                    ident=p.identifiers(value,key,src['request_url']) if isinstance(value,dict) else {'status':'unsupported_row_type','evidence':[],'mod_id':None,'name_links':[]}
                    if row['identification']!=ident:raise ValueError('식별 근거 불일치')
                    if ident['status']!='explicit_id':expected_issues.append(dict(status=ident['status'],reference=rid,scope='identification'))
                    if isinstance(value,dict):
                        for field in value:
                            if field not in n.KNOWN_FIELDS:expected_issues.append(dict(status='interpretation_unsupported',reference=rid,field=field))
                        if ident.get('name_role')=='unclassified_preserved':expected_issues.append(dict(status='interpretation_unsupported',reference=rid,field='Name'))
                    for mid in sorted({e['value'] for e in ident['evidence']}):expected_indexes['explicit_mod_id'][mid].append(rid)
                    urls=sorted({a['url'] for a in ident['name_links']})
                    for url in urls:expected_indexes['crafting_item'][url].append(rid)
                    if key in ('essence','perfect_essence') or urls:
                        if key in ('essence','perfect_essence'):
                            kind=('alloy' if isinstance(value,dict) and value.get('IsAlloy') is True else 'essence')+'_item_class_mod'
                            status='source_listed' if ident['status']=='explicit_id' and len(urls)==1 else 'link_unconfirmed'
                        else:kind='item_link_category_expression';status='source_listed'
                        expected_relationships.append((rid,kind,status,urls,ident,raw.get('baseitem'),loc,key,pid))
                rebuilt[key]=values
            if n.fingerprint(rebuilt)!=n.fingerprint(raw):raise ValueError('객체 재조립 불일치: '+pid)
    if len(visited)!=len(rows) or set(visited)!=set(rows):raise ValueError('행 누락/중복')
    if object_count!=len(data['pages']):raise ValueError('출처 밖 객체')
    for key,values in expected_indexes.items():
        if dict(values)!=data['indexes'][key]:raise ValueError('색인 오류: '+key)
    if len(expected_relationships)!=len(data['relationships']):raise ValueError('관계 누락/추가')
    for i,(rel,expected) in enumerate(zip(data['relationships'],expected_relationships)):
        rid,kind,status,urls,ident,context,loc,cat,pid=expected
        checks=dict(relation_id=f'relation:{i}',source_row_id=rid,type=kind,status=status,item_urls=urls,item_link_evidence=ident['name_links'],explicit_evidence=ident['evidence'],mod_id=ident['mod_id'],class_context=context,source=loc,category=cat,page_id=pid,version_status='version_unconfirmed',effect_equivalence='unconfirmed',in_game_validation='unverified')
        if any(rel.get(k)!=v for k,v in checks.items()):raise ValueError('관계 근거 불일치: '+rid)
    if any(d.get('reason')=='explicit_id_mismatch' for d in data['unresolved']):raise ValueError('한국어 collection에 양언어 진단 혼입')
    if data['unresolved']!=expected_issues:raise ValueError('행/해석 상태 진단 누락/추가/근거 오류')
    expected_groups=[dict(mod_id=mid,source_row_ids=ids,status='multiple_source_rows' if len(ids)>1 else 'single_source_row',identity_status='multiple_candidates' if len(ids)>1 else 'id_string_only') for mid,ids in sorted(expected_indexes['explicit_mod_id'].items())]
    if data['id_groups']!=expected_groups:raise ValueError('ID 후보 그룹 오류')
    counts=dict(source_pages=len(data['sources']),view_objects=object_count,category_occurrences=sum(len(v['categories']) for v in data['pages']),
                distinct_categories=len(expected_indexes['category']),empty_category_arrays=sum(not c['source_row_ids'] for v in data['pages'] for c in v['categories']),
                source_rows=len(rows),distinct_explicit_ids=len(expected_indexes['explicit_mod_id']),
                identification_statuses=dict(Counter(r['identification']['status'] for r in rows.values())),
                relationships=dict(Counter(r['type'] for r in data['relationships'])),diagnostics=dict(Counter(d['status'] for d in expected_issues)))
    if data['counts']!=counts:raise ValueError('집계 불일치')
    for key,value in dict(status='AUDITED_PARTIAL',version_status='version_unconfirmed',english_status='not_collected',effect_equivalence='unconfirmed',in_game_validation='unverified',manifest_sha256=n.sha(collection/'manifest.json')).items():
        if data.get(key)!=value:raise ValueError('전체 상태/출처 오류: '+key)
    return dict(status='PASS',source_pages=len(data['sources']),objects_reassembled=object_count,source_rows=len(rows),relationships_checked=len(expected_relationships))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--input',type=Path,default=n.OUTPUT/'normalized.json')
    args=parser.parse_args();print(json.dumps(validate(p.read(args.input)),ensure_ascii=False))
