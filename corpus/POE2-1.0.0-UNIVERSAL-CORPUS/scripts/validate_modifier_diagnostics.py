"""진단 목록과 무관하게 저장 원문에서 방향 있는 비교 집합을 구성한다."""
import json
import re
from collections import defaultdict
from urllib.parse import urlsplit, parse_qs
import normalize_modifier_pilot as p

def source_rows():
    src=p.Sources();rows=[]
    for lang,url in p.RINGS.items():
        for vi,view in enumerate(p.extract_views(src.text(url))):
            for cat,values in view['value'].items():
                if not isinstance(values,list):continue
                for i,raw in enumerate(values):
                    evidence=[]
                    code=raw.get('Code')
                    if isinstance(code,str) and code:evidence.append(dict(kind='mod_id',field='Code',value=code,basis='explicit_code'))
                    query=raw.get('hover')
                    if isinstance(query,str):
                        for value in parse_qs(urlsplit(query).query).get('s',[]):
                            parts=re.split(r'[/\\]',value)
                            if len(parts)==3 and parts[:2]==['Data','Mods'] and parts[2]:
                                evidence.append(dict(kind='mod_id',field='hover',value=parts[2],basis='explicit_data_mods_query',query_value=value))
                    ids=sorted({e['value'] for e in evidence});name=raw.get('Name')
                    links=p.Document(name).anchors(url) if isinstance(name,str) else []
                    scope=tuple(sorted({urlsplit(a['url']).path.split('/',2)[-1] for a in links})) if cat in ('essence','perfect_essence') else ()
                    status='explicit_id' if len(ids)==1 else ('conflicting_identifiers' if ids else 'field_absent')
                    rows.append(dict(row_id=f'{src.sid(url)}:view:{vi}:{cat}:{i}',language=lang,category=cat,item_context=scope,
                        ids=ids,mod_id=ids[0] if len(ids)==1 else None,status=status,evidence=evidence,name=name,links=links,
                        source=src.loc(url,view_index=vi,json_pointer=p.pointer(cat,i))))
    return rows

def expected_comparisons(rows):
    # 각 반대 언어 행 쌍을 비교한 후 (category, ID, 제작 경로, 방향)로 묶는다.
    groups=defaultdict(list)
    for row in rows:
        if row['status']=='explicit_id':groups[(row['category'],row['mod_id'],row['item_context'])].append(row)
    expected={}
    for (cat,mid,scope),members in groups.items():
        names={mid}|{r['name'] for r in members if r['name'] is not None}
        for target in rows:
            if target['category']!=cat or target['item_context']!=scope or target['name'] not in names:continue
            origins=[r for r in members if r['language']!=target['language']]
            if not origins:continue
            reason='row_identifier_conflict' if target['status']=='conflicting_identifiers' else ('explicit_id_mismatch' if target['status']=='explicit_id' and target['mod_id']!=mid else None)
            if reason:
                key=(reason,cat,mid,scope,tuple(r['row_id'] for r in origins),target['row_id'])
                expected[key]=(origins,target)
    return expected

def validate(diagnostics,rows=None):
    rows=source_rows() if rows is None else rows;expected=expected_comparisons(rows);seen=set()
    relevant=[d for d in diagnostics if d.get('reason') in ('explicit_id_mismatch','row_identifier_conflict')]
    for d in relevant:
        key=(d['reason'],d['category'],d['expected_mod_id'],tuple(d['item_context']),tuple(d['explicit_rows']),d['other_row'])
        if key not in expected or key in seen:raise ValueError('원문에 없는/중복/범위 밖 진단: '+repr(key))
        seen.add(key);origins,target=expected[key]
        for field,value in [('status','link_unconfirmed'),('reference',target['row_id']),('other_mod_id',target['mod_id']),
                            ('other_evidence',target['evidence']),('other_source',target['source']),('name_raw',target['name'])]:
            if d.get(field)!=value:raise ValueError('진단 근거 불일치: '+field)
        ev=d.get('explicit_evidence',[])
        if len(ev)!=len(origins):raise ValueError('명시 근거 수 불일치')
        for recorded,raw in zip(ev,origins):
            if recorded.get('row_id')!=raw['row_id'] or recorded.get('source')!=raw['source']:raise ValueError('명시 행/위치 불일치')
            ident=recorded.get('identification',{})
            for field,value in [('evidence',raw['evidence']),('mod_id',raw['mod_id']),('status',raw['status']),('name_raw',raw['name']),('name_links',raw['links'])]:
                if ident.get(field)!=value:raise ValueError('명시 식별 근거 불일치: '+field)
    if seen!=set(expected):raise ValueError('필수 진단 누락: '+str(len(set(expected)-seen)))
    return {'status':'PASS','expected_diagnostics':len(expected),'checked_diagnostics':len(relevant),
            'policy':'언어 방향별 ID 그룹→상대 행 1건. 역방향은 별도. 동일 방향/그룹/상대 행 중복 금지. 같은 게임 mod 주장 아님.'}

if __name__=='__main__':print(json.dumps(validate(p.build()['unresolved']),ensure_ascii=False))
