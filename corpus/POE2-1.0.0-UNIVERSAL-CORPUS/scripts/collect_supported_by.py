"""Read-only corpus inputs; resumable, sequential public-page observation collector."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import time
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from urllib.parse import urljoin, unquote

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'collections/poe2db_supported_by'
PILOT = ['Boneshatter', 'Spark', 'Cast_on_Critical', 'Raise_Shield', 'Styrns_Mountain']
def sha(b): return hashlib.sha256(b).hexdigest()
def now(): return datetime.now(timezone.utc).isoformat()
def save(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + '.tmp')
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding='utf-8')
    tmp.replace(p)
def load(p): return json.loads(p.read_text(encoding='utf-8'))

class Node:
    def __init__(self, tag='', attrs=(), parent=None, line=0):
        self.tag, self.a, self.parent, self.line = tag, dict(attrs), parent, line
        self.children = []
    def walk(self):
        yield self
        for c in self.children:
            if isinstance(c, Node): yield from c.walk()
    def text(self):
        return ' '.join(' '.join(c.text() if isinstance(c, Node) else c for c in self.children).split())
    def cls(self, c): return c in self.a.get('class', '').split()

class DOM(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.root = Node(); self.stack = [self.root]; self.feed(html)
    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.stack[-1], self.getpos()[0]); self.stack[-1].children.append(n)
        if tag not in {'br','img','hr','input','meta','link','source','wbr','area','base','embed','param','col'}: self.stack.append(n)
    def handle_endtag(self, tag):
        for i in range(len(self.stack)-1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]; break
    def handle_data(self, data): self.stack[-1].children.append(data)

def identity(pane):
    out = {}
    for tr in pane.walk():
        if tr.tag != 'tr': continue
        cells = [x for x in tr.children if isinstance(x, Node) and x.tag in {'td','th'}]
        if len(cells) == 2 and cells[0].text() in {'Id','ItemType','ActiveSkillsCode'}:
            out[cells[0].text()] = cells[1].text()
    return out

def parse(html, url):
    dom = DOM(html).root
    panes = [n for n in dom.walk() if n.cls('tab-pane')]
    sections, recommended, variants = [], [], []
    current = None
    for pane in panes:
        ident = identity(pane)
        if ident:
            current = {'tab_id':pane.a.get('id'), 'identity':ident, 'line':pane.line}
            variants.append(current)
        headings = [n for n in pane.walk() if n.tag in {'h5','h4'} and re.match(r'^Supported By(?:\s|/|$)', n.text())]
        for h in headings:
            card = h.parent
            rows = [n for n in card.walk() if n.cls('col')]
            entries = []; errors = []
            for index, row in enumerate(rows):
                anchors = [a for a in row.walk() if a.tag == 'a' and 'Poe_Data_GemEffects_hover' in a.a.get('data-hover','')]
                unique = {}
                for a in anchors:
                    key = (urljoin(url,a.a.get('href','')), a.a['data-hover'])
                    if key not in unique: unique[key] = {'url':key[0], 'hover_url':key[1], 'name':a.text()}
                    elif a.text(): unique[key]['name'] = a.text()
                if len(unique) != 1: errors.append({'row':index, 'error':'row_support_identity_count', 'count':len(unique)})
                for support in unique.values():
                    entries.append({'row':index, 'line':row.line, 'original_text':row.text(), 'anchor_count':len(anchors), 'support':support})
            count = re.search(r'/\s*(\d+)',h.text())
            declared = int(count[1]) if count else None
            if declared is None or declared != len(rows) or len(entries) != len(rows): errors.append({'error':'header_row_relation_mismatch','declared':declared,'rows':len(rows),'entries':len(entries)})
            # Association is the preceding identity-bearing pane in source tab order.
            association = 'source_tab_order' if current and current['identity'].get('Id') else 'unresolved'
            sections.append({'container_id':pane.a.get('id'),'line':pane.line,'header':h.text(),'declared_count':declared,
                'raw_row_count':len(rows),'variant':current,'variant_linkage':association,'variant_linkage_limit':'DOM tab adjacency; no inferred merging across containers',
                'status':'parse_failure' if errors else ('explicit_empty' if not entries else 'success'), 'errors':errors,'entries':entries})
        if not ident: current = None
    for h in dom.walk():
        if h.tag in {'h5','h4'} and h.text().startswith('Recommended Support Gems'):
            recommended.append({'header':h.text(),'line':h.line,'text':h.parent.text(),
                'links':sorted(set(urljoin(url,a.a['href']) for a in h.parent.walk() if a.tag=='a' and 'Poe_Data_GemEffects_hover' in a.a.get('data-hover','')))})
    return {'status':'parse_failure' if any(s['errors'] for s in sections) else ('success' if sections else 'list_absent'),
        'variants':variants,'sections':sections,'recommended_support_gems':recommended,
        'version':'version_unconfirmed','version_evidence':'No authenticated snapshot/export version; page history is not a version attestation.'}

def protected():
    # Entire pre-existing data/document trees, including query and comparison outputs.
    paths = [p for d in ['raw','baseline','db','derived','human_corpus'] for p in (ROOT/d).rglob('*') if p.is_file()]
    paths += [p for p in ROOT.iterdir() if p.is_file()]
    return {p.relative_to(ROOT).as_posix():sha(p.read_bytes()) for p in sorted(set(paths))}

def candidates():
    data = load(ROOT/'derived/gems_normalized.json')
    pages = {}; supports = defaultdict(list)
    for i,r in enumerate(data['rows']):
        slug = r['source_record'].get('slug')
        if not slug: raise ValueError('Missing source slug: '+r['row_id'])
        evidence = {'row_id':r['row_id'],'location':f'derived/gems_normalized.json#/rows/{i}', 'dataset':r['dataset'], 'original_href':r['source_record'].get('href')}
        if r['dataset'] in {'skill_gems','spirit_gems'}:
            p = pages.setdefault(slug, {'slug':slug,'requested_url':'https://poe2db.tw/us/'+slug,'source_rows':[],'url_derivation':'English locale of source detail slug'})
            p['source_rows'].append(evidence)
        elif r['dataset'] in {'support_gems','lineage_supports'}: supports[unquote(slug).casefold()].append(evidence)
    return [pages[k] for k in sorted(pages)], supports

def fetch(page, delay):
    url=page['requested_url']; key=sha(url.encode()); meta_path=OUT/'responses'/f'{key}.json'; raw_path=OUT/'html'/f'{key}.html'
    if meta_path.exists() and raw_path.exists():
        meta=load(meta_path)
        if meta['response_status']==200 and sha(raw_path.read_bytes())==meta['sha256']: return meta, raw_path.read_text(encoding='utf-8',errors='replace')
    time.sleep(delay)
    meta={'requested_url':url,'collected_at':now(),'version':'version_unconfirmed','response_status':None,'final_url':None,'error':None}
    body=b''
    try:
        with urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=40) as resp:
            body=resp.read(); meta.update(response_status=resp.status,final_url=resp.url,headers=dict(resp.headers))
    except HTTPError as e:
        body=e.read(); meta.update(response_status=e.code,final_url=e.url,error=str(e))
    except Exception as e: meta['error']=f'{type(e).__name__}: {e}'
    raw_path.parent.mkdir(parents=True,exist_ok=True); raw_path.write_bytes(body)
    meta.update(sha256=sha(body),bytes=len(body),local_path=raw_path.relative_to(ROOT).as_posix())
    save(meta_path,meta)
    return meta,body.decode('utf-8',errors='replace')

def run(pilot=False,delay=0.7):
    OUT.mkdir(parents=True,exist_ok=True)
    before=protected(); guard=OUT/'protected_before.json'
    if not guard.exists(): save(guard,before)
    if load(guard)!=before: raise RuntimeError('Protected inputs differ from original collection start')
    pages,supports=candidates()
    if pilot: pages=[{'slug':s,'requested_url':'https://poe2db.tw/us/'+s,'source_rows':[],'pilot':True} for s in PILOT]
    records=[]; relations=[]; streak=0; circuit=None
    for page in pages:
        if circuit:
            records.append({**page,'status':'not_attempted_circuit_breaker','reason':circuit}); continue
        meta,html=fetch(page,delay)
        record={**page,'response':meta}
        if meta['response_status']!=200: record['status']='fetch_failure'
        else:
            try:
                parsed=parse(html,meta['final_url']); record.update(parsed)
                if not parsed['variants'] and not parsed['sections']:
                    record['status']='parse_failure'; record['error']='No gem identity panes; cannot confirm genuine detail page'
            except Exception as e: record.update(status='parse_failure',error=f'{type(e).__name__}: {e}')
        for section in record.get('sections',[]):
            for entry in section['entries']:
                sup=entry['support']; slug=unquote(sup['url'].rstrip('/').split('/')[-1]).casefold()
                rid=sha(json.dumps([page['requested_url'],section['container_id'],section['variant'],sup['url'],sup['hover_url']],sort_keys=True).encode())
                relations.append({'relation_id':rid,'page_url':page['requested_url'],'final_url':meta['final_url'],
                    'source_path':meta['local_path'],'source_sha256':meta['sha256'],'collected_at':meta['collected_at'],
                    'container_id':section['container_id'],'variant':section['variant'],'variant_linkage':section['variant_linkage'],
                    **entry,'observation':'source_listed','version':'version_unconfirmed','equip_verification':'unconfirmed','effect_verification':'unconfirmed',
                    'corpus_link':{'status':'unconfirmed','candidate_rows':supports.get(slug,[]),'basis':'Exact source URL slug candidate only; no support internal ID in list','needed':'Verify list hover identity against corpus variant identity'},
                    'section_status':section['status']})
        records.append(record)
        failure=record['status'] in {'fetch_failure','parse_failure'}
        streak=streak+1 if failure else 0
        if streak>=3: circuit='Three consecutive fetch/parse failures; inspect before resuming'
        save(OUT/('pilot_manifest.json' if pilot else 'manifest.json'),{'version':'version_unconfirmed','candidate_count':len(pages),'pages':records,'circuit_breaker':circuit})
        print(f'{len(records)}/{len(pages)} {page["slug"]} {record["status"]}',flush=True)
    prefix='pilot_' if pilot else ''
    # Deduplicate repeated source rows only within a page+variant+container+support key.
    unique={}
    for r in relations:
        if r['relation_id'] not in unique: unique[r['relation_id']]={**r,'source_rows':[r['row']]}
        else: unique[r['relation_id']]['source_rows'].append(r['row'])
    forward=list(unique.values()); reverse=defaultdict(list)
    for r in forward: reverse[r['support']['url']].append(r['relation_id'])
    save(OUT/(prefix+'relations.json'),{'semantics':'source_listed is not verified equip eligibility or effect; absence is not incompatibility','relations':forward})
    save(OUT/(prefix+'reverse_index.json'),dict(sorted(reverse.items())))
    checks={'all_candidates_accounted':len(records)==len(pages),'unique_relation_ids':len(unique)==len(forward),
        'reverse_matches_forward':sorted(x for ids in reverse.values() for x in ids)==sorted(unique),
        'raw_entries_accounted':sum(len(r['source_rows']) for r in forward)==len(relations),
        'raw_headers_match':all(not s['errors'] for p in records for s in p.get('sections',[])),
        'html_hashes_match':all(sha((ROOT/p['response']['local_path']).read_bytes())==p['response']['sha256'] for p in records if 'response' in p),
        'protected_unchanged':protected()==before==load(guard)}
    stats={'pages':len(records),'page_statuses':dict(Counter(r['status'] for r in records)),
        'identity_variants':sum(len(r.get('variants',[])) for r in records),'list_containers':sum(len(r.get('sections',[])) for r in records),
        'relations':len(forward),'raw_list_entries':len(relations),'removed_duplicate_anchors':sum(r['anchor_count']-1 for r in relations),
        'variant_linkage_unresolved':sum(s['variant_linkage']=='unresolved' for p in records for s in p.get('sections',[])),
        'corpus_link_unconfirmed':len(forward),'support_urls':len(reverse),'checks':checks,'protected_file_count':len(before)}
    save(OUT/(prefix+'verification.json'),stats)
    save(OUT/(prefix+'unresolved.json'),{'pages':[{'slug':p['slug'],'status':p['status'],'error':p.get('error')} for p in records if p['status']!='success'],
        'variant_sections':[{'page':p['slug'],'section':s['container_id']} for p in records for s in p.get('sections',[]) if s['variant_linkage']=='unresolved'],
        'all_relationships':'Corpus mapping, version, equip and effect verification remain unconfirmed; see each relation.'})
    (OUT/(prefix+'SUMMARY.md')).write_text('# PoE2DB Supported By collection\n\nStatus: AUDITED_PARTIAL. Version: version_unconfirmed.\n\n```json\n'+json.dumps(stats,indent=2)+'\n```\n\nSource-listed relationships only. Not a proof of equippability or effect. Missing lists and missing entries never imply incompatibility.\n\nVariant association uses preceding identity-bearing DOM tab; identities and container IDs are retained per relation. Recommended Support Gems are recorded separately in manifest and excluded from relations. Corpus URL candidates are unconfirmed. Historical 0.5 baseline is not merged.\n\nRerun: `python scripts/collect_supported_by.py` (sequential; SHA-verified HTTP 200 cache reused). Pilot: add `--pilot`. Three consecutive failures stop new requests; remaining pages are unresolved.\n',encoding='utf-8')
    save(OUT/('pilot_manifest.json' if pilot else 'manifest.json'),{'version':'version_unconfirmed','candidate_count':len(pages),'pages':records,'circuit_breaker':circuit})
    print(json.dumps(stats),flush=True)
    return 0 if all(checks.values()) and not circuit else 1

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--pilot',action='store_true'); ap.add_argument('--delay',type=float,default=.7)
    args=ap.parse_args(); raise SystemExit(run(args.pilot,args.delay))
