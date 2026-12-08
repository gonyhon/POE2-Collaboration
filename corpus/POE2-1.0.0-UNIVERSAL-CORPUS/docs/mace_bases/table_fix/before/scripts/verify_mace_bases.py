"""한손 철퇴 현재 입력 보존·대표 조회 검사. 전체 Corpus 감사 아님."""
import collections,hashlib,json,re,subprocess,sys,contextlib,io
from lxml import html
from urllib.parse import urljoin
from mace_bases import ROOT,OUTPUT,load,save

def main():
    d=load(OUTPUT);proposal=load(ROOT/'research/base_source_probe/candidates.json');manifest=load(ROOT/'collections/poe2db_mace_bases/20260919/manifest.json')
    listing=(ROOT/d['list_source']['local_path']).read_bytes().decode('utf-8');tree=html.fromstring(listing)
    grid=tree.get_element_by_id('한손철퇴아이템').xpath('.//div[contains(concat(" ",normalize-space(@class)," ")," row-cols-1 ")]')[0]
    cards=sorted([c for p in d['pages'] for c in p['list_cards']],key=lambda c:c['ordinal']);assert len(cards)==len(grid)
    def canon(node):return html.tostring(node,method='c14n',with_tail=False)
    def ws(t):return re.sub(r'\s+',' ',t).strip()
    urls=[]
    def compare_fields(stored,node,text):
        for key,classes in [('display_properties',('property',)),('wear_requirements',('requirements',)),('fixed_effects',('implicitMod','explicitMod')),('granted_skills',('grantsSkill',))]:
            expected=[n for n in node.iter() if any(c in n.get('class','').split() for c in classes)]
            assert len(expected)==len(stored['fields'][key]),(key,stored.get('record_id'))
            for n,b in zip(expected,stored['fields'][key]):
                assert canon(n)==canon(html.fromstring(b['raw_html']))
                assert text[b['location']['character_start']:b['location']['character_end']]==b['raw_html']
                assert ws(n.text_content())==ws(b['text'])
    for c,n in zip(cards,grid):
        assert listing[c['location']['character_start']:c['location']['character_end']]==c['raw_html']
        assert canon(n)==canon(html.fromstring(c['raw_html']))
        a=n.xpath('.//div[contains(@class,"flex-grow-1")]/a[@href]');expected=[urljoin(d['list_source']['url'],x.get('href')) for x in a]
        assert [x['url'] for x in c['links']]==expected;urls.extend(expected);compare_fields(c,n,listing)
    assert set(urls)==set(proposal['distinct_urls'])=={r['request_url'] for r in manifest['records']}=={p['url'] for p in d['pages']}
    bases=load(ROOT/'raw/repoe/base_items.min.json');types=[];normal=0
    for page in d['pages']:
        src=page['source'];body=(ROOT/src['local_path']).read_bytes();assert len(body)==src['bytes'] and hashlib.sha256(body).hexdigest()==src['sha256']
        text=body.decode('utf-8');dom=html.fromstring(text);assert dom.xpath('string(//title)')
        ps=dom.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," newItemPopup ")]');assert len(ps)==len(page['detail_expressions'])
        for n,e in zip(ps,page['detail_expressions']):
            assert canon(n)==canon(html.fromstring(e['raw_html']))
            assert text[e['location']['character_start']:e['location']['character_end']]==e['raw_html']
            compare_fields(e,n,text)
            if 'NormalPopup' in n.get('class','').split():assert e['role']=='base_expression';normal+=1
            else:assert e['role']!='base_expression'
            assert e['metadata_attribution'].startswith('page_candidate_only')
        ts=dom.xpath('//table');assert len(ts)==len(page['context_tables'])
        for t,x in zip(ts,page['context_tables']):
            assert canon(t)==canon(html.fromstring(x['raw_html']))
            headers=[tr.xpath('./td')[0].text_content().strip() for tr in t.xpath('.//tr') if tr.xpath('./td')]
            if 'Family' in headers and 'Req. level' in headers:assert x['role']=='modifier_or_other_context'
        mids=[n.xpath('./td')[1].text_content().strip() for n in dom.xpath('//tr') if len(n.xpath('./td'))>1 and n.xpath('./td')[0].text_content().strip()=='Type' and n.xpath('./td')[1].text_content().strip().startswith('Metadata/')]
        assert mids==[e['metadata'] for e in page['metadata_evidence']];types+=mids
        for c in page['repoe_candidates']:assert c['raw_value']==bases[c['metadata']]
    wooden=next(p for p in d['pages'] if p['url'].endswith('/Wooden_Club'));assert not wooden['detail_expressions'][0]['fields']['wear_requirements']
    assert any(r['cells']==['AttributeRequirements.strength_requirement','100'] for t in wooden['context_tables'] for r in t['rows'])
    assert wooden['repoe_candidates'][0]['raw_value']['requirements']['strength']==0
    multi=next(p for p in d['pages'] if p['url'].endswith('/Runemastered_Torment_Club'));assert len(multi['list_cards'])>1 and len(multi['detail_expressions'])>1
    out=ROOT/'docs/mace_bases/evidence';out.mkdir(exist_ok=True);cmds=[]
    cases=[('name','목재 곤봉'),('english','Wooden Club'),('metadata',wooden['metadata_evidence'][0]['metadata']),('row',multi['list_cards'][0]['source_row_id']),('multiple','룬숙련 고통 곤봉'),('requirements','대장장이 망치'),('related','모닝스타'),('missing','Metadata/NotInMaceSource')]
    for label,q in cases:
        for fmt in ('json','md'):
            cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',q,'--mace-bases','--limit','1']+(['--json'] if fmt=='json' else [])
            run=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8');assert run.returncode==0,run.stderr
            (out/(label+'.'+fmt)).write_text(run.stdout,encoding='utf-8');cmds.append({'command':subprocess.list2cmdline(cmd),'exit_code':run.returncode,'stderr':run.stderr,'output':label+'.'+fmt})
            if fmt=='json':
                result=json.loads(run.stdout)
                if label=='missing':assert result['status']=='not_found' and not result['results']
                else:
                    assert result['results'];r=result['results'][0];original=next(x for x in d['pages'] if x['record_id']==r['record_id']);assert {k:v for k,v in r.items() if k!='match_evidence'}==original
                    if label in ('multiple','row'):assert r['record_id']==multi['record_id']
                    if label=='metadata':assert all(e['kind']=='explicit_Type_Metadata_page_candidate' for e in r['match_evidence'])
            else:
                assert 'version_unconfirmed' in run.stdout
                rendered=re.sub(r'\\([\\`*_{}\[\]()#+.!|>~-])',r'\1',run.stdout)
                for r in result['results']:
                    for e in r['detail_expressions']:
                        assert e['record_id'] in rendered
                        for key in ('display_properties','wear_requirements','fixed_effects'):
                            for b in e['fields'][key]:assert b['text'].replace('\n','<br>') in rendered
                if label=='name':assert 'AttributeRequirements.strength_requirement | 100' in rendered and '착용 요구 원문: 원문 표기 없음' in rendered
    for label,args in [('baseline',['Wooden Club','--dataset','bases']),('modifier',['','--modifiers','--base-id',wooden['metadata_evidence'][0]['metadata'],'--json']),('liquid',['원소 조종','--liquid-recipes','--json'])]:
        cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',*args,'--limit','1'];run=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8');assert run.returncode==0,run.stderr
        if '--json' in args:assert json.loads(run.stdout)['results']
        else:assert 'Wooden Club' in run.stdout and 'result(s)' in run.stdout
        (out/(label+'.txt')).write_text(run.stdout,encoding='utf-8');cmds.append({'command':subprocess.list2cmdline(cmd),'exit_code':run.returncode,'stderr':run.stderr,'output':label+'.txt'})
    import collect_mace_bases as collector
    def no_network(*a,**kw):raise AssertionError('성공본 재실행에서 요청 발생')
    old=collector.urllib.request.urlopen;collector.urllib.request.urlopen=no_network
    try:
        with contextlib.redirect_stdout(io.StringIO()):collector.main()
    finally:collector.urllib.request.urlopen=old
    protected=load(ROOT/'docs/mace_bases/preservation_before.json');changed=[p for p,h in protected.items() if hashlib.sha256((ROOT/p).read_bytes()).hexdigest()!=h];assert not changed
    save(out/'verification.json',{'status':'self_verified_independent_review_pending','source_cards':len(cards),'candidate_urls':len(set(urls)),'base_expressions':normal,'type_rows':len(types),'distinct_metadata':len(set(types)),'resume_requests':0,'protected_files':len(protected),'changed':changed,'commands':cmds})
    print(json.dumps({'PASS':True,'CLI':len(cmds),'cards':len(cards),'pages':len(d['pages']),'protected':len(protected)}))
if __name__=='__main__':main()
