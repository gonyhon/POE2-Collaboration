"""로컬 고유 아이템 입력 조사. 원본과 운영 DB는 읽기 전용으로 연다."""
import json
from pathlib import Path
import sqlite3
from collections import Counter
import hashlib
import re
from collect_supported_by import DOM
from urllib.parse import urljoin
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/unique_inventory'
def load(p): return json.loads((ROOT/p).read_text(encoding='utf-8'))
def hashes():
    return {p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for d in ['raw','derived','db','collections'] for p in (ROOT/d).rglob('*') if p.is_file() and not p.name.endswith(('-shm','-wal'))}
def fields(rows):
    return {k:{'present':sum(k in r for r in rows),'nonempty':sum(k in r and r[k] not in (None,'',[],{}) for r in rows)} for k in sorted({k for r in rows for k in r})}
def main():
    before=hashes();OUT.mkdir(parents=True,exist_ok=True)
    live=load('derived/poe2db_live_unique_items.json'); baseline=load('raw/gemling_table/uniques.json');items=baseline['items']
    dom=DOM((ROOT/'raw/poe2db_kr/unique_items.html').read_text(encoding='utf-8')).root
    cards=[];ledger=[]
    for h in dom.walk():
        if h.tag!='h5' or not ('고유 /' in h.text() or 'Cultivated Uniques /' in h.text()):continue
        rows=[n for n in h.parent.walk() if n.cls('col')]
        hrefs=[]
        for i,row in enumerate(rows):
            links={a.a.get('href'):a.a.get('data-hover') for a in row.walk() if a.tag=='a' and 'Poe_Data_UniqueItems_hover' in a.a.get('data-hover','')}
            hrefs.extend(urljoin('https://poe2db.tw/kr/Unique_item',href) for href in links)
            blocks=[{'class':n.a.get('class'), 'text':n.text(),'line':n.line} for n in row.walk() if any(n.cls(c) for c in ['requirements','implicitMod','explicitMod','property'])]
            ledger.append({'card':h.text(),'row':i,'line':row.line,'links':links,'blocks':blocks,'text':row.text()})
        cards.append({'header':h.text(),'rows':len(rows),'unique_hrefs':len(set(hrefs)),'hrefs':sorted(set(hrefs))})
    mainhrefs=set().union(*(set(c['hrefs']) for c in cards[:3]));extra=set(cards[3]['hrefs']) if len(cards)>3 else set()
    counts={c:sum(any(c in (b['class'] or '').split() for b in r['blocks']) for r in ledger[:len(live)]) for c in ['requirements','implicitMod','explicitMod','property']}
    bases=load('raw/gemling_table/bases.json')['items'];base_names=Counter(b['name'] for b in bases)
    con=sqlite3.connect((ROOT/'db/poe2_0_5_5_reference.sqlite').as_uri()+'?mode=ro',uri=True)
    dbbase=con.execute("select entity_id,raw_json,description,source_url from entities where dataset='uniques'").fetchall()
    dblive=con.execute("select category,row_index,raw_json,source_url from live_index_entities where dataset='unique_items_live'").fetchall()
    db={'baseline_rows':len(dbbase),'live_rows':len(dblive),
        'baseline_raw_equal':all(json.loads(raw)==items[int(eid.split(':')[-1])] for eid,raw,_,_ in dbbase),
        'live_raw_equal':all(json.loads(raw)==next(r for r in live if r['category']==cat and r['row_index']==i) for cat,i,raw,_ in dblive),
        'baseline_description_nonempty':sum(bool(r[2]) for r in dbbase),'baseline_source_urls':sorted({r[3] for r in dbbase}),
        'live_source_urls':sorted({r[3] for r in dblive}),
        'repoe_base_items':con.execute('select count(*) from repoe_base_items').fetchone()[0]}
    con.close()
    markers={key:[{'pointer':f'/items/{i}','name':r['name'],'texts':[t for t in r['explicits'] if re.search(pattern,t,re.I)]} for i,r in enumerate(items) if any(re.search(pattern,t,re.I) for t in r['explicits'])] for key,pattern in {'requirements_in_explicits':r'Requires? Level|Requires? .*Strength|Requires? .*Dexterity|Requires? .*Intelligence','implicit_marker_in_explicits':r'^Implicits:', 'variants':r'variant|selected variant', 'ranges':r'\([^)]*\d[^)]*-\d[^)]*\)'}.items()}
    manifest=load('snapshot_manifest.json')
    report={'status':'AUDITED_PARTIAL','live':{'rows':len(live),'categories':dict(Counter(r['category'] for r in live)), 'unique_slugs':len({r['slug'] for r in live}), 'fields':fields(live),'html_cards':cards,'additional_card_overlap':len(extra&mainhrefs),'additional_card_only':len(extra-mainhrefs),'raw_block_rows':counts,
        'json_text_matches_raw':all(r['text_ko']==ledger[i]['text'] for i,r in enumerate(live))},
        'baseline':{'version':baseline['version'],'declared_count':baseline['count'],'actual_rows':len(items),'unique_names':len({r['name'] for r in items}), 'slots':dict(Counter(r['slot'] for r in items)),'fields':fields(items),'marker_counts':{k:len(v) for k,v in markers.items()},'marker_evidence':markers,
            'base_name_candidate_counts':dict(Counter(str(base_names[r['baseType']]) for r in items)),'base_source_rows':len(bases)},
        'db':db,'provenance':[r for r in manifest['records'] if any(s in r['path'].replace('\\','/') for s in ['gemling_table/uniques.json','poe2db_kr/unique_items.html','gemling_table/bases.json'])],
        'limits_ko':'개수 차이는 신규·삭제 판정이 아니다. live는 목록 수집본이며 0.5.5 버전 인증 자료가 아니다. baseline 0.5는 별도 보충 자료다.'}
    after=hashes();report['protected_unchanged']=before==after;report['protected_files']=len(before)
    for name,obj in [('inventory.json',report),('raw_rows.json',ledger),('protected_before.json',before),('protected_after.json',after)]:
        (OUT/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({**report,'baseline':{k:v for k,v in report['baseline'].items() if k!='marker_evidence'},'live':{k:v for k,v in report['live'].items() if k!='html_cards'}},ensure_ascii=False,indent=2))
    if not before==after:raise SystemExit(1)
if __name__=='__main__': main()
