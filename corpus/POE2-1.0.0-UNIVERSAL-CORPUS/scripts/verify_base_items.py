"""이번 Base Items 목록·상세의 독립 DOM 대조 및 대표 CLI. 네트워크 없음."""
import argparse,collections,hashlib,json,re,subprocess,sys
from urllib.parse import urljoin,urldefrag
from lxml import html
from base_items import ROOT,DERIVED,OUT,load,save
def ws(t):return re.sub(r'\s+','',t)
def main(allow_unprocessed=False):
    d=load(DERIVED/'index.json');c=load(OUT/'candidates.json');sources={r['request_url']:r for r in load(OUT/'manifest.json')['records']};out=ROOT/'docs/base_items/evidence';out.mkdir(exist_ok=True)
    errors=[];checks=[];seen_cards={};bases=load(ROOT/'raw/repoe/base_items.min.json')
    def check(ok,where):
        if not ok:errors.append(where)
    for entry in d['pages']:
        p=load(ROOT/entry['path']);url=p['url']
        for card in p['list_cards']:seen_cards[card['source_row_id']]=card
        if entry['status']=='unprocessed':
            check(allow_unprocessed,[url,'unprocessed']);continue
        src=p['source'];b=(ROOT/src['local_path']).read_bytes();check(len(b)==src['bytes'] and hashlib.sha256(b).hexdigest()==src['sha256'],[url,'source_hash'])
        if src.get('status')!='html_observed':continue
        text=b.decode('utf-8');dom=html.fromstring(text);tables=dom.xpath('//table');check(len(tables)==len(p['context_tables']),[url,'table_count']);rowcount=0;cellcount=0;modcount=0
        for t,st in zip(tables,p['context_tables']):
            trs=t.xpath('.//tr');check(len(trs)==len(st['rows']),[url,st['record_id'],'rows'])
            heads=[tr.xpath('./td|./th')[0].text_content().strip() for tr in trs if tr.xpath('./td|./th')]
            if 'Family' in heads and 'Req. level' in heads:
                modcount+=1;check(st['role']=='modifier_or_other_context',[url,'mod_context'])
            start=st['location']['character_start'];end=st['location']['character_end'];check(text[start:end]==st['raw_html'],[url,'table_slice'])
            tokens=list(re.finditer(r'<\s*(/?)\s*(tr|td|th|table|tbody|thead|tfoot)\b[^>]*>',text[start:end],re.I));rowstarts=[j for j,m in enumerate(tokens) if not m[1] and m[2].lower()=='tr']
            check(len(rowstarts)==len(trs),[url,'row_tokens'])
            for ri,(tr,sr,ti) in enumerate(zip(trs,st['rows'],rowstarts)):
                cs=tr.xpath('./td|./th');check([ws(x.text_content()) for x in cs]==[ws(x) for x in sr['cells']],[url,st['record_id'],ri,'cell_text'])
                check(len(cs)==len(sr['cell_sources']),[url,ri,'cell_count'])
                a=tokens[ti];stop=next((v for v in tokens[ti+1:] if v[2].lower() in ('tr','table','tbody','thead','tfoot')),None)
                if stop:
                    rend=start+(stop.end() if stop[1] and stop[2].lower()=='tr' else stop.start())
                    check(sr['location']=={'character_start':start+a.start(),'character_end':rend},[url,st['record_id'],ri,'row_boundary'])
                check(text[sr['location']['character_start']:sr['location']['character_end']]==sr['raw_html'],[url,ri,'row_slice'])
                cell_tokens=[v for v in tokens[ti+1:] if start+v.start()<sr['location']['character_end'] and not v[1] and v[2].lower() in ('td','th')]
                check(len(cell_tokens)==len(cs),[url,st['record_id'],ri,'cell_tokens'])
                for cn,sc,ct in zip(cs,sr['cell_sources'],cell_tokens):
                    ce=next((v for v in tokens if v.start()>ct.start()),None)
                    if ce:
                        expected_end=start+(ce.end() if ce[1] and ce[2].lower()==ct[2].lower() else ce.start())
                        check(sc['location']=={'character_start':start+ct.start(),'character_end':expected_end},[url,st['record_id'],ri,'cell_token_position'])
                    lo=sc['location'];raw=text[lo['character_start']:lo['character_end']]
                    check(raw==sc['raw_html'] and sc['tag']==cn.tag,[url,ri,'cell_source'])
                    # Raw fragment must contain one cell, not following cells/rows.
                    frag=html.fromstring('<table><tr>'+raw+'</tr></table>');fc=frag.xpath('.//tr/*[self::th or self::td]')
                    check(len(fc)==1 and ws(fc[0].text_content())==ws(cn.text_content()),[url,st['record_id'],ri,'cell_boundary'])
                rowcount+=1;cellcount+=len(cs)
        pop=dom.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," newItemPopup ")]');check(len(pop)==len(p['detail_expressions']),[url,'popup_count'])
        for n,x in zip(pop,p['detail_expressions']):
            classes=n.get('class','').split();isbase=bool(set(classes)&{'NormalPopup','RunicNormalPopup'}) or ('NecropolisPopup' in classes and any('LifeFlask' in a['classes'] for c in p['list_cards'] for a in c['links']) and any('property' in a.get('class','').split() and a.text_content().strip()=='생명력 플라스크' for a in n.iter()))
            check((x['role']=='base_expression')==isbase,[url,'popup_role'])
            lo=x['location'];check(text[lo['character_start']:lo['character_end']]==x['raw_html'],[url,'popup_slice'])
            for key,classes in [('display_properties',('property',)),('wear_requirements',('requirements',)),('fixed_effects',('implicitMod','explicitMod')),('utility_effects',('utilityMod',))]:
                ns=[k for k in n.iter() if any(cl in k.get('class','').split() for cl in classes)]
                check(len(ns)==len(x['fields'][key]),[url,key,'count'])
                for dn,bk in zip(ns,x['fields'][key]):check(ws(dn.text_content())==ws(bk['text']),[url,key,'text'])
            notices=[a for a in n.iter() if {'default','fst-italic'}<=set(a.get('class','').split())]
            check([ws(a.text_content()) for a in notices]==[ws(a['text']) for a in x['fields']['source_notices']],[url,'notices'])
            grants=[]
            for gn in n.xpath('.//*[contains(concat(" ",normalize-space(@class)," ")," grantsSkill ")]'):
                owner=gn.getparent() if gn.tag=='img' else gn
                if owner not in grants:grants.append(owner)
            check([ws(g.text_content()) for g in grants]==[ws(g['text']) for g in x['fields']['granted_skills']],[url,'granted_skill_text'])
        mids=[tr.xpath('./td|./th')[1].text_content().strip() for tr in dom.xpath('//tr') if len(tr.xpath('./td|./th'))>1 and tr.xpath('./td|./th')[0].text_content().strip()=='Type' and tr.xpath('./td|./th')[1].text_content().strip().startswith('Metadata/')]
        check(mids==[x['metadata'] for x in p['metadata_evidence']],[url,'metadata'])
        for candidate in p['repoe_candidates']:check(candidate['raw_value']==bases[candidate['metadata']],[url,'repoe_raw'])
        checks.append({'url':url,'tables':len(tables),'rows':rowcount,'cells':cellcount,'mod_tables':modcount,'popups':len(pop)})
    for source_url in dict.fromkeys(x['source']['request_url'] for x in c['cards']):
        cc=[x for x in c['cards'] if x['source']['request_url']==source_url];src=cc[0]['source'];blob=(ROOT/src['local_path']).read_bytes();check(len(blob)==src['bytes'] and hashlib.sha256(blob).hexdigest()==src['sha256'],[source_url,'list_source_hash']);text=blob.decode('utf-8');dom=html.fromstring(text);expected=[]
        for g in dom.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," row-cols-1 ")]'):
            for n in g:
                anchors=n.xpath('.//div[contains(@class,"flex-grow-1")]/a[contains(concat(" ",normalize-space(@class)," ")," whiteitem ")]')
                if anchors:expected.append((n,anchors))
        check(len(expected)==len(cc),[source_url,'list_card_count'])
        for old,(node,anchors) in zip(cc,expected):
            stored=seen_cards.get(old['source_row_id']);check(stored is not None,[source_url,'missing_card'])
            if not stored:continue
            check([urldefrag(urljoin(source_url,a.get('href')))[0] for a in anchors]==[a['url'] for a in stored['links']],[source_url,'card_links'])
            lo=stored['location'];check(text[lo['character_start']:lo['character_end']]==stored['raw_html'],[source_url,'card_slice'])
            check(ws(node.text_content())==ws(stored['text']),[source_url,'card_text'])
    check(set(seen_cards)=={x['source_row_id'] for x in c['cards']},['all_cards'])
    check(set(c['detail_urls'])=={x['url'] for x in d['pages']},['candidate_coverage'])
    check(sum(x['mod_tables'] for x in checks)>0,['mod_target_tables_must_be_observed'])
    protected=load(ROOT/'docs/base_items/preservation_before.json');changed=[p for p,h in protected.items() if hashlib.sha256((ROOT/p).read_bytes()).hexdigest()!=h];check(not changed,['preservation',changed])
    result={'status':'self_verification_failed' if errors else 'self_verified_independent_review_pending','allow_unprocessed':allow_unprocessed,'errors':errors,'pages':checks,'cards':len(seen_cards),'totals':{k:sum(p[k] for p in checks) for k in ('tables','rows','cells','mod_tables','popups')},'protected_files':len(protected),'changed':changed}
    save(out/('partial_dom.json' if allow_unprocessed else 'dom.json'),result);print(json.dumps({k:v for k,v in result.items() if k not in ('pages','errors')}));print('errors',len(errors),errors[:8]);assert not errors
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--allow-unprocessed',action='store_true');main(ap.parse_args().allow_unprocessed)
