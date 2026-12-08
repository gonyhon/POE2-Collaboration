"""Modifiers 로컬 자료 현황 조사. SQLite 읽기 전용; 조회 산출물 변경 없음."""
import json,sqlite3,sys,hashlib
from pathlib import Path
from collections import Counter
from unique_details_lookup_audit import ROOT,hashes
from collect_supported_by import DOM
OUT=ROOT/'docs/modifier_inventory'
def load(p):return json.loads((ROOT/p).read_text(encoding='utf-8'))
def save(n,x):(OUT/n).write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def ptr(*parts):return '/'+ '/'.join(str(p).replace('~','~0').replace('/','~1') for p in parts)
def main():
    mods=load('raw/repoe/mods.min.json');bases=load('raw/repoe/base_items.min.json');relations=load('raw/repoe/mods_by_base.min.json');classes=load('raw/repoe/item_classes.min.json')
    con=sqlite3.connect((ROOT/'db/poe2_0_5_5_reference.sqlite').as_uri()+'?mode=ro',uri=True)
    flat=[];leaves=0;taggroups=0;empty=0;base_occurrences=[];leaf_sample=[]
    for cls,groups in relations.items():
        for tags,group in groups.items():
            taggroups+=1;base_occurrences+=group['bases'];empty+=not bool(group['mods'])
            for generation,families in group['mods'].items():
                for family,entries in families.items():
                    for mid,level in entries.items():
                        leaves+=1
                        for bid in group['bases']:flat.append((cls,tags,bid,generation,family,mid,level))
                        if len(leaf_sample)<3:leaf_sample.append({'pointer':ptr(cls,tags,'mods',generation,family,mid),'mod_id':mid,'value':level,'base_ids':group['bases']})
    dbrows=con.execute('SELECT item_class,tag_group,base_id,generation_type,mod_family,mod_id,required_level FROM mods_by_base').fetchall()
    moddb={r[0]:json.loads(r[1]) for r in con.execute('SELECT mod_id,raw_json FROM modifiers')};basedb={r[0]:json.loads(r[1]) for r in con.execute('SELECT base_id,raw_json FROM repoe_base_items')}
    names=Counter(r.get('name') for r in mods.values());texts=Counter(r.get('text') for r in mods.values())
    missingids=sorted({r[5] for r in flat}-mods.keys());missingbases=sorted({r[2] for r in flat}-bases.keys())
    stats=[s for r in mods.values() for s in r.get('stats',[])]
    special={g:[mid for mid,r in mods.items() if r['generation_type']==g] for g in ['essence','corrupted']}
    examples={mid:{'path':'raw/repoe/mods.min.json','pointer':ptr(mid),'value':mods[mid]} for mid in ['Strength1','Strength8']+ [v[0] for v in special.values() if v]}
    runeids=[mid for mid in mods if 'rune' in mid.lower()]
    if runeids:examples[runeids[0]]={'path':'raw/repoe/mods.min.json','pointer':ptr(runeids[0]),'value':mods[runeids[0]],'status':'ID 문자열 후보; Rune 관계 확정 아님'}
    html=(ROOT/'raw/poe2db_kr/modifiers.html').read_text(encoding='utf-8');dom=DOM(html).root
    table_rows=[{'line':n.line,'text':n.text(),'attrs':n.a} for n in dom.walk() if n.tag=='tr']
    heading=next(n for n in dom.walk() if n.tag=='h5' and n.text()=='속성 부여')
    indexlinks=[{'line':n.line,'text':n.text(),'attrs':n.a} for n in heading.parent.walk() if n.tag=='a']
    sources=[r for r in load('snapshot_manifest.json')['records'] if any(x in r['path'] for x in ['repoe','modifiers.html','runes.json','corruptions.json','bases.json'])]
    checks={'mods_db_raw_equal':mods==moddb,'bases_db_raw_equal':bases==basedb,'relation_multiset_equal':Counter(flat)==Counter(dbrows),
        'manifest_hashes_equal':all(hashlib.sha256((ROOT/r['path'].replace('\\','/')).read_bytes()).hexdigest()==r['sha256'] for r in sources if r.get('ok'))}
    checks['mod_projection_and_list_order_equal']=all((name,gt,dm,lv,json.loads(gs),json.loads(st),json.loads(sw))==(mods[mid]['name'],mods[mid]['generation_type'],mods[mid]['domain'],mods[mid]['required_level'],mods[mid]['groups'],mods[mid]['stats'],mods[mid]['spawn_weights']) for mid,name,gt,dm,lv,gs,st,sw in con.execute('SELECT mod_id,name,generation_type,domain,required_level,groups_json,stats_json,spawn_weights_json FROM modifiers'))
    rune=load('raw/gemling_table/runes.json');corrupt=load('raw/gemling_table/corruptions.json')
    corruptrows=[r for rows in corrupt['by_item_class'].values() for r in rows]
    summary={'mods':len(mods),'bases':len(bases),'relation_raw_expanded':len(flat),'relation_db':len(dbrows),'raw_item_classes':len(relations),'tag_groups':taggroups,'empty_mod_groups':empty,'mod_leaf_entries_before_base_expansion':leaves,
        'baseline_db_counts':dict(con.execute("SELECT dataset,count(*) FROM entities WHERE dataset IN ('bases','runes','corruptions') GROUP BY dataset")),
        'relation_class_label_mismatches':sum(classes[bases[bid]['item_class']]['name']!=cat for cat,_,bid,*_ in flat),
        'relation_distinct_mod_ids':len({r[5] for r in flat}),'relation_distinct_base_ids':len({r[2] for r in flat}),'base_occurrences_in_groups':len(base_occurrences),'distinct_group_bases':len(set(base_occurrences)),
        'duplicate_full_relations':len(flat)-len(set(flat)),'duplicate_base_mod_pairs':len(flat)-len({(r[2],r[5]) for r in flat}),'missing_mod_ids':missingids,'missing_base_ids':missingbases,
        'level_mismatches_to_mod_record':sum(mid in mods and lev!=mods[mid]['required_level'] for _,_,_,_,_,mid,lev in flat),
        'domains':dict(Counter(r['domain'] for r in mods.values())),'generation_types':dict(Counter(r['generation_type'] for r in mods.values())),
        'field_present':{k:sum(k in r for r in mods.values()) for k in sorted({k for r in mods.values() for k in r})},
        'field_nonempty':{k:sum(bool(r.get(k)) for r in mods.values()) for k in ['name','text','stats','groups','spawn_weights','generation_weights','grants_effects']},
        'duplicate_nonempty_names':sum(v-1 for k,v in names.items() if k and v>1),'duplicate_nonempty_texts':sum(v-1 for k,v in texts.items() if k and v>1),
        'stat_entries':len(stats),'distinct_stat_ids':len({s['id'] for s in stats}),'stats_with_min_max':sum('min' in s and 'max' in s for s in stats),
        'spawn_weight_rows':sum(len(r['spawn_weights']) for r in mods.values()),'zero_spawn_weight_rows':sum(w['weight']==0 for r in mods.values() for w in r['spawn_weights']),
        'essence_only_true':sum(r['is_essence_only'] for r in mods.values()),'rune_id_substring_candidates':len(runeids),
        'base_item_classes':len({r['item_class'] for r in bases.values()}),'item_class_dictionary':len(classes),'unknown_base_item_class_keys':sorted({r['item_class'] for r in bases.values()}-classes.keys()),
        'runes_baseline_rows':len(rune['items']),'runes_types':dict(Counter(r['type'] for r in rune['items'])),'corruptions_class_rows':len(corruptrows),'corruptions_distinct_mod_ids':len({r['mod_id'] for r in corruptrows}),
        'corruptions_ids_present_in_repoe':len({r['mod_id'] for r in corruptrows}&mods.keys()),'corruption_classes':len(corrupt['by_item_class']),
        'html_table_rows':len(table_rows),'html_headings':[{'line':n.line,'text':n.text()} for n in dom.walk() if n.tag=='h5'], 'checks':checks}
    save('inventory.json',summary);save('evidence.json',{'sources':sources,'examples':examples,'relation_leaf_samples':leaf_sample,'html_index_links':indexlinks,'html_table_rows':table_rows,
        'db_schemas':dict(con.execute("SELECT name,sql FROM sqlite_master WHERE type='table' AND (name LIKE '%mod%' OR name LIKE '%base%')")),
        'baseline_metadata':{f:{k:v for k,v in load('raw/gemling_table/'+f).items() if k not in ['items','by_item_class','unique_corruptions']} for f in ['runes.json','corruptions.json','bases.json']}})
    con.close();after=hashes();before=load('docs/modifier_inventory/protected_before.json');save('protected_after.json',after)
    checks['protected_unchanged']=before==after
    save('validation.json',{'checks':checks,'protected_files':len(before),'python':sys.executable,'command':sys.argv,'status':'PASS' if all(checks.values()) else 'FAIL'})
    print(json.dumps(summary,ensure_ascii=False),flush=True)
    assert all(checks.values())
if __name__=='__main__':main()
