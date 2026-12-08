"""현재 저장 카드 보존·대표 실제 CLI만 확인. 외부 요청/전체 감사 없음."""
import hashlib,json,subprocess,sys,collections
from urllib.parse import urljoin
from lxml import html
from liquid_recipes import ROOT,OUTPUT,load,save,build

def main():
    d=load(OUTPUT);s=(ROOT/d['source']['local_path']).read_bytes().decode('utf-8');tree=html.fromstring(s)
    # 생산 HTMLParser와 별도 lxml DOM으로 직접 대상 카드와 기대 링크/블록 구성.
    expected=[]
    for cid in ('액체감정Passives','액체감정OnlyPassives'):
        section=tree.get_element_by_id(cid)
        grids=section.xpath('.//div[contains(concat(" ",normalize-space(@class)," ")," row-cols-1 ")]');assert len(grids)==1
        for i,c in enumerate(grids[0]):expected.append((cid,i,c))
    assert len(expected)==len(d['records'])
    assert len({r['source_row_id'] for r in d['records']})==len(expected)
    def txt(n):
        # 원문의 br은 명시적 줄바꿈으로 보존한다.
        parts=[]
        def walk(x):
            if x.text:parts.append(x.text)
            for child in x:
                if child.tag=='br':parts.append('\n')
                else:walk(child)
                if child.tail:parts.append(child.tail)
        walk(n);return ''.join(parts).strip()
    for r,(cid,i,c) in zip(d['records'],expected):
        assert r['container']==cid and r['card_index']==i
        loc=r['location'];assert s[loc['character_start']:loc['character_end']]==r['raw_html']
        raw=html.fromstring(r['raw_html']);assert html.tostring(raw,method='c14n')==html.tostring(c,method='c14n')
        body=c.xpath('.//div[contains(concat(" ",normalize-space(@class)," ")," flex-grow-1 ")]')[0]
        materials=body.xpath('./div[contains(concat(" ",normalize-space(@class)," ")," property ")]//a[contains(concat(" ",normalize-space(@class)," ")," BlightCraftingItems ")]')
        assert [(a['name'],a['href'],a['url'],a['hover'],a['display_index']) for a in r['materials']]==[(txt(a),a.get('href'),urljoin(d['source']['url'],a.get('href')),a.get('data-hover'),j) for j,a in enumerate(materials)]
        result=body.xpath('./div[1]/a[contains(concat(" ",normalize-space(@class)," ")," PassiveSkills ")]')
        assert [(a['name'],a['url'],a['hover']) for a in r['result_passives']]==[(txt(a),urljoin(d['source']['url'],a.get('href')),a.get('data-hover')) for a in result]
        assert len(body)==len(r['blocks'])
        for b,node in zip(r['blocks'],body):
            assert b['text']==txt(node)
            assert s[b['location']['character_start']:b['location']['character_end']]==b['html']
        assert r['identity_link']['official_candidates']==[]
    counts=collections.Counter(a['name'] for r in d['records'] for a in r['result_passives'])
    representative=next(r for r in d['records'] if any(a['name']=='원소 조종' for a in r['result_passives']))
    additional=next(r for r in d['records'] if any(b['role']=='additional_property' for b in r['blocks']))
    duplicate=next(n for n,c in counts.items() if c>1)
    cases=[('name','원소 조종'),('url',representative['result_passives'][0]['url']),('row',representative['source_row_id']),('duplicate',duplicate),('additional',additional['source_row_id']),('only',next(r['source_row_id'] for r in d['records'] if r['container'].endswith('OnlyPassives'))),('missing','liquid:not-present')]
    out=ROOT/'docs/liquid_recipes/evidence';out.mkdir(exist_ok=True);commands=[]
    for label,q in cases:
        wanted=[r for r in d['records'] if r['source_row_id']==q or any(a['name']==q or a['url']==q for a in r['result_passives'])]
        for fmt in ('json','md'):
            cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',q,'--liquid-recipes','--limit','1']+(['--json'] if fmt=='json' else [])
            p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8');assert p.returncode==0,p.stderr
            (out/(label+'.'+fmt)).write_text(p.stdout,encoding='utf-8');commands.append({'command':subprocess.list2cmdline(cmd),'exit_code':p.returncode,'stderr':p.stderr,'output':label+'.'+fmt})
            if fmt=='json':
                value=json.loads(p.stdout);assert value['results']==wanted[:1] and value['total']==len(wanted);assert value['omitted']==max(0,len(wanted)-1)
            else:
                assert 'version_unconfirmed' in p.stdout
                for r in wanted[:1]:
                    assert r['source_row_id'] in p.stdout
                    # Markdown escapes are checked by unescaping display punctuation.
                    import re
                    rendered=re.sub(r'\\([\\`*_{}\[\]()#+.!|>~-])',r'\1',p.stdout)
                    for a in r['materials']:assert a['name'] in rendered and a['url'] in rendered
                    for b in r['blocks']:
                        if b['role'] in ('effect','additional_property'):assert b['text'].replace('\n','<br>') in rendered
    for label,args in [('augment',['Iron Rune','--augments']),('korean_passive',['원소 조종','--korean-passives'])]:
        cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',*args,'--json','--limit','1']
        p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8');assert p.returncode==0,p.stderr;assert json.loads(p.stdout)['results']
        (out/(label+'.json')).write_text(p.stdout,encoding='utf-8');commands.append({'command':subprocess.list2cmdline(cmd),'exit_code':p.returncode,'stderr':p.stderr,'output':label+'.json'})
    protected=load(ROOT/'docs/liquid_recipes/preservation_before.json');assert all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in protected.items())
    save(out/'verification.json',{'counts':d['counts'],'independent_dom_cards':len(expected),'representative':representative['source_row_id'],'representative_material_hrefs':[a['href'] for a in representative['materials']],'duplicate_example':duplicate,'protected_files_unchanged':len(protected),'commands':commands})
    print(json.dumps({'PASS':True,'cards':len(expected),'CLI':len(commands),'protected':len(protected)},ensure_ascii=False))
if __name__=='__main__':main()
