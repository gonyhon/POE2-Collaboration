"""저장 Character 대표 원문/DB의 오프라인 재고 및 구조 조사. 정규화/조회 구현 아님."""
import json
import sqlite3
from collections import Counter,defaultdict
from urllib.parse import urljoin
import character_source_probe as c
from normalize_modifier_pilot import Document,Node

def statistics(records):
    ids=[r.get('id') for r in records if r.get('id') is not None]
    names=[r.get('name') for r in records if r.get('name') is not None]
    return dict(rows=len(records),non_null_id_rows=len(ids),distinct_non_null_ids=len(set(ids)),
                distinct_names=len(set(names)),name_repeated_rows=len(names)-len(set(names)),
                blank_name_rows=sum(name=='' for name in names),distinct_nonempty_names=len({name for name in names if name}),
                identical_record_repetitions=len(records)-len({json.dumps(r,sort_keys=True,ensure_ascii=False) for r in records}))
def main():
    manifest=c.load(c.OUT/'manifest.json');byurl={r['request_url']:r for r in manifest}
    def text(url):return (c.OUT/byurl[url]['path']).read_text(encoding='utf-8')
    def json_url(url):return json.loads(text(url))
    snapshot=c.load(c.ROOT/'snapshot_manifest.json')['records'];inventory={}
    con=sqlite3.connect((c.ROOT/'db/poe2_0_5_5_reference.sqlite').as_uri()+'?mode=ro',uri=True)
    for name,array in [('tree_notables','notables'),('tree_keystones','keystones')]:
        path='raw/gemling_table/'+name+'.json';data=c.load(c.ROOT/path);records=data[array]
        table='passive_'+array;dbrows=con.execute('select raw_json from '+table).fetchall()
        inventory[name]=dict(path=path,metadata={k:v for k,v in data.items() if k!=array},array_pointer='/'+array,
            counts=statistics(records),source=next(r for r in snapshot if r['path'].replace('\\','/')==path),
            db_table=table,db_rows=len(dbrows),db_matches_raw=Counter(json.dumps(x,sort_keys=True) for x in records)==Counter(json.dumps(json.loads(x[0]),sort_keys=True) for x in dbrows),
            wrapper_entities=[dict(entity_id=r[0],name=r[1]) for r in con.execute('select entity_id,name from entities where dataset=?',(name,))],
            schema=con.execute('pragma table_info('+table+')').fetchall())
    inventory['db_tables']=[r[0] for r in con.execute("select name from sqlite_master where type='table'")]
    inventory['incidental_aliases']=con.execute("select * from aliases where poe2db_slug in ('Warrior','Titan','Witch','Ascendancy_class')").fetchall();con.close()
    inventory['scope_gaps']=['기본 클래스·클래스→전직·전직 노드의 전용 기존 raw/DB 자료 미확보',
        '기존 일반 패시브 baseline은 이름·stats 배열만 있으며 노드 ID/그룹/좌표/간선 없음',
        '과거 209개의 로컬 원본은 발견하지 못함. 신규 PoE2DB 인덱스를 별도 수집 시점으로 조사']
    c.save(c.OUT/'local_inventory.json',inventory)
    commit='bd87e6512c92b868542eddfb1ba4ea8b6dc2da36';api='https://api.github.com/repos/grindinggear/poe2-skilltree-export/'
    dataurl='https://raw.githubusercontent.com/grindinggear/poe2-skilltree-export/'+commit+'/data.json'
    tree=json_url(dataurl);nodes=tree['nodes'];overrides=tree['skillOverrides'];allnodes=list(nodes.values())
    asc={k:n for k,n in nodes.items() if n.get('ascendancyId')};ordinary={k:n for k,n in nodes.items() if k!='root' and not n.get('ascendancyId')}
    declared=[a for cl in tree['classes'] for a in cl['ascendancies']]
    edges=tree['edges'];pairs=[(str(e['from']),str(e['to'])) for e in edges];edgechecks={
        'missing_endpoints':[(i,pair) for i,pair in enumerate(pairs) if any(k not in nodes for k in pair)],
        'duplicate_directed_pairs':[[list(k),v] for k,v in Counter(pairs).items() if v>1],
        'reverse_distinct_pairs':sum(a!=b and (b,a) in set(pairs) for a,b in pairs),
        'self_loops':[(i,a,b) for i,(a,b) in enumerate(pairs) if a==b],
        'from_out_mismatches':[(i,a,b) for i,(a,b) in enumerate(pairs) if b not in nodes[a]['out']],
        'to_in_mismatches':[(i,a,b) for i,(a,b) in enumerate(pairs) if a not in nodes[b]['in']],
        'incident_index_mismatches':[(i,k) for i,pair in enumerate(pairs) for k in pair if i not in nodes[k]['edges']]}
    counts=dict(classes=len(tree['classes']),declared_ascendancy_rows=len(declared),declared_ascendancy_distinct_ids=len({a['id'] for a in declared}),
        named_ascendancies=sum(bool(a['name']) for a in declared),class_start_nodes=sum('classStartIndex' in n for n in allnodes),
        nodes=statistics(allnodes),root_records=int('root' in nodes),node_keys=len(nodes),distinct_skill_values=len({n['skill'] for n in allnodes if 'skill' in n}),
        ascendancy_nodes=statistics(list(asc.values())),ascendancy_notables=statistics([n for n in asc.values() if n.get('isNotable')]),
        ordinary_nodes=statistics(list(ordinary.values())),override_records=statistics(list(overrides.values())),
        ascendancy_override_records=statistics([n for n in overrides.values() if n.get('ascendancyId')]),
        groups=len(tree['groups']),edges=len(edges),jewelSlots_entries=len(tree['jewelSlots']),
        flags={flag:sum(n.get(flag) is True for n in allnodes) for flag in ['isNotable','isKeystone','isJewelSocket','isMastery','isAscendancyStart']})
    byid=defaultdict(list)
    for k,n in asc.items():
        if n.get('id') is not None:byid[n['id']].append(k)
    nullasc=[dict(pointer='/nodes/'+k,skill=n['skill'],name=n['name'],ascendancyId=n['ascendancyId']) for k,n in asc.items() if n.get('id') is None]
    classes=[]
    for i,cl in enumerate(tree['classes']):
        classes.append(dict(pointer='/classes/'+str(i),name=cl['name'],start_nodes=[k for k,n in nodes.items() if i in n.get('classStartIndex',[])],
            ascendancies=cl['ascendancies']))
    root_listing=json_url(api+'contents?ref='+commit);listing=next(r for r in root_listing if r['path']=='data.json')
    data_bytes=(c.OUT/byurl[dataurl]['path']).read_bytes();blob=c.hashlib.sha1(b'blob '+str(len(data_bytes)).encode()+b'\0'+data_bytes).hexdigest()
    assert blob==listing['sha']
    analysis=dict(status='AUDITED_PARTIAL',source=byurl[dataurl],commit=commit,commit_metadata=json_url(api+'commits/'+commit),
        git_blob_sha1=blob,git_blob_matches_contents=True,counts=counts,classes=classes,
        node_field_counts=dict(Counter(k for n in allnodes for k in n)),edge_field_counts=dict(Counter(k for e in edges for k in e)),
        grantedSkill_rows=sum('grantedSkill' in n for n in allnodes),grantedSkill_fields=sorted({f for n in allnodes if isinstance(n.get('grantedSkill'),dict) for f in n['grantedSkill']}),
        ascendancy_ids_in_nodes=sorted({n['ascendancyId'] for n in asc.values()}),
        ascendancy_ids_not_declared=sorted({n['ascendancyId'] for n in asc.values()}-{a['id'] for a in declared}),
        null_id_ascendancy_rows=nullasc,duplicate_non_null_ascendancy_ids={k:v for k,v in byid.items() if len(v)>1},edge_checks=edgechecks,
        jewelSlots_not_flagged=[k for k in tree['jewelSlots'] if not nodes.get(str(k),{}).get('isJewelSocket')],
        group_missing=[k for k,n in nodes.items() if str(n['group']) not in tree['groups']],
        representatives={k:dict(pointer='/nodes/'+k,value=nodes[k]) for k in ['32534','60634','47175','22541']},
        override_example=dict(pointer='/classes/1/ascendancies/3',value=tree['classes'][1]['ascendancies'][3],
                              replacement={'pointer':'/skillOverrides/390','value':overrides['390']}))
    c.save(c.OUT/'official_analysis.json',analysis)
    evidence={'status':'AUDITED_PARTIAL','live_version_status':'version_unconfirmed','pages':[]}
    for url in byurl:
        if 'poe2db.tw' not in url:continue
        doc=Document(text(url));record={'source':byurl[url],'headings':[n.text().strip() for n in doc.nodes('h5')],
            'language_links':[a for a in doc.anchors(url) if a['href'].startswith(('/us/','/kr/')) and ('English' in a['text'] or '한국어' in a['text'])]}
        if url.endswith('/Ascendancy_class'):
            h=next(n for n in doc.nodes('h5') if n.text().startswith('전직 패시브'))
            rowcontainer=next(n for n in h.parent.children if isinstance(n,Node) and 'row' in n.classes())
            records=[]
            for i,col in enumerate([n for n in rowcontainer.children if isinstance(n,Node) and 'col' in n.classes()]):
                links=[n for n in col.nodes() if n.tag=='a' and 'PassiveSkills' in n.classes()]
                info=next(n for n in col.nodes() if 'flex-grow-1' in n.classes())
                title=next(n for n in info.children if isinstance(n,Node) and n.tag=='div')
                primary=[n for n in title.nodes() if n.tag=='a' and 'PassiveSkills' in n.classes()]
                assert len(primary)==1
                records.append(dict(source_row=i,character_start=col.start,character_end=col.end,name_links=[dict(n.attrs,text=n.text()) for n in links],
                    primary_name_link=dict(primary[0].attrs,text=primary[0].text()),
                    property_texts=[n.text() for n in col.nodes() if 'property' in n.classes()],html=doc.raw(col)))
            links=[r['primary_name_link'] for r in records]
            record['passive_index_rows']=records
            record['passive_index_counts']=dict(rows=len(records),name_link_rows=len(links),distinct_names=len({a['text'] for a in links}),
                all_passive_links_including_effect_references=sum(len(r['name_links']) for r in records),
                distinct_page_urls=len({urljoin(url,a['href']) for a in links}),distinct_hover_urls=len({a.get('data-hover') for a in links}),
                explicit_node_ids=0,duplicate_names={k:v for k,v in Counter(a['text'] for a in links).items() if v>1},
                id_count_limitation='페이지 URL/cache hover는 출처 식별자이며 공식 node ID가 아님. 목록에 명시 ID/hash 표가 없음.')
            h=next(n for n in doc.nodes('h5') if n.text().startswith('전직 Classes'))
            container=next(n for n in h.parent.children if isinstance(n,Node) and 'row' in n.classes())
            record['class_blocks']=[dict(character_start=n.start,character_end=n.end,text=n.text(),html=doc.raw(n)) for n in container.children if isinstance(n,Node) and 'col' in n.classes()]
        if url.endswith(('/Titan','/Colossal_Capacity')):
            table=doc.nodes('table')[0];attrs={};rawrows=[]
            for tr in table.nodes():
                if tr.tag!='tr':continue
                cells=[n.text().strip() for n in tr.children if isinstance(n,Node) and n.tag=='td']
                if len(cells)==2:attrs[cells[0]]=cells[1];rawrows.append(dict(cells=cells,character_start=tr.start,character_end=tr.end,html=doc.raw(tr)))
            record['attributes']=attrs;record['attribute_rows']=rawrows
            record['effects']=[dict(text=n.text(),html=doc.raw(n),character_start=n.start,character_end=n.end) for n in doc.nodes() if 'implicitMod' in n.classes()]
            key=attrs.get('PassiveSkillsHash');matches=[dict(pointer='/nodes/'+k,internal_id=n.get('id'),skill=n.get('skill')) for k,n in nodes.items() if n.get('id')==attrs.get('ID') and str(n.get('skill'))==key]
            record['official_id_hash_candidates']=matches;record['link_status']='explicit_id_and_hash_match_only';record['effect_version_equivalence']='unconfirmed'
            record['svg_edges']=[dict(attrs=n.attrs,character_start=n.start,character_end=n.end) for n in doc.nodes() if n.tag in ('line','path') and n.attrs.get('id','').startswith('c')]
        evidence['pages'].append(record)
    c.save(c.OUT/'representative_evidence.json',evidence)
    print(json.dumps({'local':{k:v['counts'] for k,v in inventory.items() if isinstance(v,dict) and 'counts' in v},'official':counts,'edge_checks':{k:len(v) if isinstance(v,list) else v for k,v in edgechecks.items()},
                      'poe2db':[r['passive_index_counts'] for r in evidence['pages'] if 'passive_index_counts' in r]},ensure_ascii=False))
if __name__=='__main__':main()
