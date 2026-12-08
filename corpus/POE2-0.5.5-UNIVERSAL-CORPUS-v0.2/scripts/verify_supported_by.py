"""Offline full-collection audit; only writes under the new collection directory."""
from collections import Counter, defaultdict
import json
from collect_supported_by import ROOT, OUT, DOM, load, save, sha, protected, candidates, parse

def run():
    manifest=load(OUT/'manifest.json'); forward=load(OUT/'relations.json')['relations']; reverse=load(OUT/'reverse_index.json')
    expected,_=candidates(); failures=[]; coverage=[]; nav_verified=0; identities_ambiguous=[]
    page_urls=[p['requested_url'] for p in manifest['pages']]
    if sorted(page_urls)!=sorted(p['requested_url'] for p in expected): failures.append('candidate coverage mismatch')
    bysection=defaultdict(list)
    for r in forward: bysection[(r['page_url'],r['container_id'])].append(r)
    source_datasets=Counter(e['dataset'] for p in expected for e in p['source_rows'])
    for page in manifest['pages']:
        if 'response' not in page: continue
        body=(ROOT/page['response']['local_path']).read_bytes()
        if sha(body)!=page['response']['sha256']: failures.append([page['slug'],'HTML hash mismatch'])
        if page['response']['response_status']!=200: continue
        html=body.decode('utf8',errors='replace'); dom=DOM(html).root
        replay=parse(html,page['response']['final_url'])
        if replay['sections']!=page.get('sections',[]): failures.append([page['slug'],'offline parser replay mismatch'])
        nav=[n for n in dom.walk() if n.tag=='a' and n.a.get('data-bs-toggle')=='tab']
        linked=set()
        for pane in [n for n in dom.walk() if n.cls('tab-pane')]:
            ids=[]
            for tr in pane.walk():
                cells=[c for c in tr.children if hasattr(c,'tag') and c.tag in {'td','th'}]
                if tr.tag=='tr' and len(cells)==2 and cells[0].text()=='Id': ids.append(cells[1].text())
            if len(set(ids))>1: identities_ambiguous.append({'page':page['slug'],'pane':pane.a.get('id'),'ids':ids})
        for section in page.get('sections',[]):
            variant=section['variant']; cid=section['container_id']
            matches=[i for i,n in enumerate(nav) if n.a.get('href')=='#'+cid]
            nav_ok=bool(variant and len(matches)==1 and matches[0]>0 and nav[matches[0]-1].a.get('href')=='#'+variant['tab_id'])
            if nav_ok: nav_verified+=1
            else: failures.append([page['slug'],cid,'variant nav association unverified'])
            if variant: linked.add(variant['tab_id'])
            rs=bysection[(page['requested_url'],cid)]
            observed=sorted((e['row'],e['support']['url'],e['support']['hover_url']) for e in section['entries'])
            extracted=sorted((row,r['support']['url'],r['support']['hover_url']) for r in rs for row in r['source_rows'])
            if observed!=extracted: failures.append([page['slug'],cid,'raw row/forward mismatch'])
            if any(r['variant']!=variant for r in rs): failures.append([page['slug'],cid,'variant merged'])
        for v in page.get('variants',[]):
            coverage.append({'page_url':page['requested_url'],'variant':v,'list_status':'container_present' if v['tab_id'] in linked else 'list_absent',
                'equip_verification':'unconfirmed','effect_verification':'unconfirmed'})
    derived_reverse=defaultdict(list)
    for r in forward:
        derived_reverse[r['support']['url']].append(r['relation_id'])
        if r['observation']!='source_listed' or r['version']!='version_unconfirmed' or r['equip_verification']!='unconfirmed' or r['effect_verification']!='unconfirmed': failures.append('unsafe assertion')
    if dict(derived_reverse)!=reverse: failures.append('reverse differs from forward')
    if len({r['relation_id'] for r in forward})!=len(forward): failures.append('duplicate relation key')
    after=protected(); save(OUT/'protected_after.json',after)
    if after!=load(OUT/'protected_before.json'): failures.append('protected file changed')
    if identities_ambiguous: failures.append('multiple identities within pane')
    report={'status':'PASS' if not failures else 'FAIL','failures':failures,'source_rows_by_dataset':dict(source_datasets),
        'candidate_pages':len(expected),'source_rows_total':sum(source_datasets.values()),'nav_verified_containers':nav_verified,
        'variant_coverage':dict(Counter(v['list_status'] for v in coverage)), 'ambiguous_identity_panes':identities_ambiguous,
        'protected_files':len(load(OUT/'protected_before.json')),'protected_unchanged':protected()==load(OUT/'protected_before.json'),
        'relations':len(forward),'support_url_count':len(reverse),'checks':['candidate set equality','HTML SHA256','offline parse replay','navigation tab adjacency','multiple identity detection','raw rows vs forward','variant isolation','reverse equality','observation semantics','protected hashes']}
    save(OUT/'variant_coverage.json',coverage); save(OUT/'audit.json',report)
    print(json.dumps(report,ensure_ascii=True,indent=2))
    return 0 if not failures else 1

if __name__=='__main__': raise SystemExit(run())
