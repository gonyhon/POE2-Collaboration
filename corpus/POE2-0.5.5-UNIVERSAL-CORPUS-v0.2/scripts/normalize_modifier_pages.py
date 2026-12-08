"""저장 ModsView 전수 정규화. 네트워크/DB/기존 조회에 쓰지 않는다."""
import argparse
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
import normalize_modifier_pilot as p

ROOT=p.ROOT
COLLECTION=ROOT/'collections/poe2db_modifier_pages'
OUTPUT=ROOT/'derived/modifier_pages'
CONTEXT={'ids','baseitem','config','gen','opt'}
KNOWN_CATEGORIES={'normal','corrupted','corruption_upgrade','essence','perfect_essence','socketable','bonded'}
KNOWN_FIELDS={'Name','Code','hover','str','Level','reqlvl','ModGenerationTypeID','ModFamilyList','DropChance','fossil_no','adds_no','spawn_no','mod_no','mod_fossil_item','type','IsPerfect','IsAlloy','Removes','ModTypeID','ModDomainsID','TagsList','WeightList','ID'}

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def fingerprint(value):
    # 객체 key 순서와 bool/int/float 자료형까지 비교한다.
    return json.dumps(value,ensure_ascii=False,separators=(',',':'),allow_nan=False)

def build(collection=COLLECTION):
    manifest=p.read(collection/'manifest.json')
    data={'schema_version':'1.0','status':'AUDITED_PARTIAL','version_status':'version_unconfirmed',
          'english_status':'not_collected','effect_equivalence':'unconfirmed','in_game_validation':'unverified',
          'manifest_path':(collection/'manifest.json').relative_to(ROOT).as_posix(),
          'manifest_sha256':sha(collection/'manifest.json'),'sources':[],'pages':[],'rows':[],'relationships':[],'unresolved':[]}
    ix={key:defaultdict(list) for key in ('page','category','explicit_mod_id','crafting_item')}
    def issue(status,ref,**kw):data['unresolved'].append(dict(status=status,reference=ref,**kw))
    def relation(kind,row,**kw):
        data['relationships'].append(dict(relation_id=f'relation:{len(data["relationships"])}',type=kind,
            source_row_id=row['source_row_id'],source=row['source'],page_id=row['page_id'],category=row['category'],
            version_status='version_unconfirmed',effect_equivalence='unconfirmed',in_game_validation='unverified',**kw))
    for mi,record in enumerate(manifest['records']):
        path=collection/record['path'];sid=hashlib.sha256(record['request_url'].encode()).hexdigest()[:16]
        if sha(path)!=record['sha256'] or path.stat().st_size!=record['bytes']:raise ValueError('원문 해시/바이트 불일치 '+str(path))
        source=dict(record,source_id=sid,local_path=path.relative_to(ROOT).as_posix(),manifest_pointer=p.pointer('records',mi))
        data['sources'].append(source)
        try:views=p.extract_views(path.read_text(encoding='utf-8'))
        except ValueError as exc:
            issue('parsing_unsupported' if isinstance(exc,p.ParsingUnsupported) else 'parsing_failed',sid,message=str(exc));continue
        for vi,parsed in enumerate(views):
            value=parsed['value'];pid=f'{sid}:view:{vi}'
            page={'page_id':pid,'source_id':sid,'url':record['request_url'],'view_index':vi,'language':'kr',
                  'character_start':parsed['character_start'],'character_end':parsed['character_end'],
                  'object_key_order':list(value),'context':{},'categories':[]}
            data['pages'].append(page);ix['page'][pid] # 빈 페이지도 색인에 유지
            for cat,raws in value.items():
                if cat in CONTEXT or not isinstance(raws,list):
                    page['context'][cat]=raws
                    if cat not in CONTEXT:issue('interpretation_unsupported',pid,field=cat,scope='context')
                    continue
                category={'category':cat,'source_row_ids':[],'state':'source_rows' if raws else 'explicit_empty_array',
                          'interpretation_status':'source_category_preserved' if cat in KNOWN_CATEGORIES else 'interpretation_unsupported'}
                page['categories'].append(category);ix['category'][cat]
                if cat not in KNOWN_CATEGORIES:issue('interpretation_unsupported',pid,category=cat,scope='category')
                for ordinal,raw in enumerate(raws):
                    rid=f'{pid}:{p.pointer(cat,ordinal)}'
                    loc={'source_id':sid,'local_path':source['local_path'],'view_index':vi,'json_pointer':p.pointer(cat,ordinal),
                         'character_start':parsed['character_start'],'character_end':parsed['character_end']}
                    ident=p.identifiers(raw,cat,record['request_url']) if isinstance(raw,dict) else {'status':'unsupported_row_type','evidence':[],'mod_id':None,'name_links':[]}
                    row=dict(source_row_id=rid,page_id=pid,category=cat,ordinal=ordinal,source=loc,raw_value=raw,identification=ident)
                    data['rows'].append(row);category['source_row_ids'].append(rid)
                    ix['page'][pid].append(rid);ix['category'][cat].append(rid)
                    for mid in sorted({e['value'] for e in ident['evidence']}):ix['explicit_mod_id'][mid].append(rid)
                    if ident['status']!='explicit_id':issue(ident['status'],rid,scope='identification')
                    if isinstance(raw,dict):
                        for key in raw:
                            if key not in KNOWN_FIELDS:issue('interpretation_unsupported',rid,field=key)
                        if ident.get('name_role')=='unclassified_preserved':issue('interpretation_unsupported',rid,field='Name')
                    links=ident['name_links'];urls=sorted({a['url'] for a in links})
                    if cat in ('essence','perfect_essence'):
                        for url in urls:ix['crafting_item'][url].append(rid)
                        system='alloy' if isinstance(raw,dict) and raw.get('IsAlloy') is True else 'essence'
                        relation(system+'_item_class_mod',row,status='source_listed' if ident['status']=='explicit_id' and len(urls)==1 else 'link_unconfirmed',
                                 item_urls=urls,item_link_evidence=links,explicit_evidence=ident['evidence'],mod_id=ident['mod_id'],
                                 class_context=page['context'].get('baseitem',value.get('baseitem')),
                                 basis='같은 출처 행의 제작 아이템 링크·명시 ID·해당 페이지 class 맥락')
                    elif urls:
                        for url in urls:ix['crafting_item'][url].append(rid)
                        relation('item_link_category_expression',row,status='source_listed',item_urls=urls,item_link_evidence=links,
                                 mod_id=ident['mod_id'],explicit_evidence=ident['evidence'],
                                 class_context=value.get('baseitem'),basis='같은 행 Name 링크와 표시 원문. 제작/장착 의미 및 stat 연결 미확정')
    data['indexes']={key:dict(sorted(values.items())) for key,values in ix.items()}
    data['id_groups']=[{'mod_id':mid,'source_row_ids':ids,'status':'multiple_source_rows' if len(ids)>1 else 'single_source_row',
                       'identity_status':'multiple_candidates' if len(ids)>1 else 'id_string_only'} for mid,ids in data['indexes']['explicit_mod_id'].items()]
    data['counts']={'source_pages':len(data['sources']),'view_objects':len(data['pages']),
        'category_occurrences':sum(len(v['categories']) for v in data['pages']),
        'distinct_categories':len(ix['category']),'empty_category_arrays':sum(c['state']=='explicit_empty_array' for v in data['pages'] for c in v['categories']),
        'source_rows':len(data['rows']),'distinct_explicit_ids':len(ix['explicit_mod_id']),
        'identification_statuses':dict(Counter(r['identification']['status'] for r in data['rows'])),
        'relationships':dict(Counter(r['type'] for r in data['relationships'])),
        'diagnostics':dict(Counter(d['status'] for d in data['unresolved']))}
    return data

def write(data,out):
    p.save(out/'normalized.json',data)
    p.save(out/'indexes.json',data['indexes']);p.save(out/'unresolved.json',data['unresolved'])
    docs=out/'categories';docs.mkdir(parents=True,exist_ok=True)
    byid={r['source_row_id']:r for r in data['rows']};sources={s['source_id']:s for s in data['sources']}
    lines=['# 저장 한국어 Modifiers 분류 색인','','AUDITED_PARTIAL · version_unconfirmed · 영어 미수집. 행/문서 수는 고유 게임 mod 수가 아니다.','', '|원래 category|출처 행|상세|','|---|---:|---|']
    for cat,ids in data['indexes']['category'].items():
        filename=hashlib.sha256(cat.encode()).hexdigest()[:16]+'.md'
        lines.append(f'|{cat}|{len(ids)}|[분류 요약](categories/{filename})|')
        content=[f'# 원문 분류: {cat}','','AUDITED_PARTIAL · version_unconfirmed',f'출처 행 {len(ids)}개. 빈 배열도 페이지별 정규화에 보존.',
                 '분류 의미·Name 역할·수치 해석은 미지원일 수 있다. 원문 필드가 곧 확정 게임 의미는 아니다.','']
        # 각 분류 첫 행과 다른 식별 상태를 대표 사례로 선정
        examples=[];states=set()
        for rid in ids:
            row=byid[rid];state=row['identification']['status']
            if state not in states:states.add(state);examples.append(row)
        for row in examples:
            src=sources[row['source']['source_id']]
            content += ['## 대표 원문',f"선정 이유: 식별 상태 `{row['identification']['status']}` 대표.",f"출처: {src['request_url']}",f"수집 시각: {src['collected_at']}",
                        f"행: `{row['source_row_id']}`",f"원문: `{src['local_path']}` / ModsView {row['source']['view_index']} / `{row['source']['json_pointer']}`",'',
                        '````json',json.dumps(row['raw_value'],ensure_ascii=False,indent=2),'````','']
        (docs/filename).write_text('\n'.join(content)+'\n',encoding='utf-8')
    (out/'INDEX.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output-dir',type=Path,default=OUTPUT)
    args=parser.parse_args();data=build();write(data,args.output_dir);print(json.dumps(data['counts'],ensure_ascii=False))
