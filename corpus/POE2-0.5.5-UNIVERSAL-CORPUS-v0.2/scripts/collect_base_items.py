"""명시 목록 링크의 Base Items snapshot. 순차 요청·기존 정확 URL 재사용."""
import argparse,hashlib,time,re,urllib.request,urllib.error
from datetime import datetime,timezone
from urllib.parse import urljoin,urldefrag
from lxml import html
from mace_bases import ROOT,load,save,MaceDocument,kids,block,loc,plain
from collect_mace_bases import objects
OUT=ROOT/'collections/poe2db_base_items/20260919'
EQUIPMENT=set('Waystones Tablet Claws Daggers Wands One_Hand_Swords One_Hand_Axes One_Hand_Maces Sceptres Spears Flails Bows Staves Two_Hand_Swords Two_Hand_Axes Two_Hand_Maces Quarterstaves Crossbows Traps Talismans Quivers Shields Bucklers Foci Gloves Boots Body_Armours Helmets Amulets Rings Belts Life_Flasks Mana_Flasks Charms Jewels Relics'.split())
EXISTING=set('/kr/Unique_item Cultivated /kr/Gem /kr/Essence Skill_Gems Support_Gems Meta_Skill_Gem Spirit_Gems Lineage_Supports Augment Liquid_Emotions'.split())
def identity(url):return hashlib.sha256(url.encode()).hexdigest()[:16]
def inventory():
    found={}
    for base in ('research','collections'):
        for mf in (ROOT/base).rglob('manifest.json'):
            if OUT in mf.parents:continue
            for r in objects(load(mf)):
                url=r.get('request_url',r.get('requested_url',r.get('url')));path=r.get('local_path',r.get('path'))
                status=r.get('http_status',r.get('response_status',r.get('status')))
                if not isinstance(url,str) or not url.startswith('https://poe2db.tw/kr/') or status!=200 or not isinstance(path,str):continue
                fp=next((p for p in (ROOT/path,mf.parent/path) if p.is_file()),None)
                if fp is None:continue
                b=fp.read_bytes()
                if len(b)!=r.get('bytes') or hashlib.sha256(b).hexdigest()!=r.get('sha256'):continue
                if b'<html' not in b[:2000].lower():continue
                record={'request_url':url,'final_url':r.get('final_url',url),'http_status':200,'collected_at':r.get('collected_at',r.get('fetched_at')),'bytes':len(b),'sha256':r['sha256'],'local_path':fp.relative_to(ROOT).as_posix(),'origin':'reused','original_manifest':mf.relative_to(ROOT).as_posix(),'version_status':'version_unconfirmed'}
                if url not in found or (record['collected_at'] or '')>(found[url]['collected_at'] or ''):found[url]=record
    return found
def inspect(r):
    if r.get('http_status')!=200:return 'access_failed' if r.get('http_status') in (401,403,429) else 'request_failed'
    try:
        d=html.fromstring((ROOT/r['local_path']).read_bytes());title=d.xpath('string(//title)')
        if not title or any(x in title.lower() for x in ('just a moment','access denied','404','error')):return 'error_page'
        return 'html_observed'
    except Exception:return 'parsing_failed'
def fetch(url,cache,records):
    if url in records:return records[url]
    if url in cache:r=dict(cache[url])
    else:
        time.sleep(0.6)
        r={'request_url':url,'origin':'new','collected_at':datetime.now(timezone.utc).isoformat(),'version_status':'version_unconfirmed'}
        response=None
        try:response=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; source research)'}),timeout=35)
        except urllib.error.HTTPError as e:response=e
        except Exception as e:r.update(http_status=None,error=str(e))
        if response is not None:
            b=response.read();p=OUT/'html'/(identity(url)+'.html');p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
            r.update(final_url=response.geturl(),http_status=response.status,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),local_path=p.relative_to(ROOT).as_posix())
    r['status']=inspect(r);records[url]=r;save(OUT/'manifest.json',{'status':'AUDITED_PARTIAL','records':list(records.values())})
    print(f"{len(records)} {r['origin']} {r['status']} {url}",flush=True);return r
def cards(r,category):
    if r['status']!='html_observed':return []
    text=(ROOT/r['local_path']).read_bytes().decode('utf-8');d=MaceDocument(text);result=[]
    for grid in [n for n in d.nodes() if 'row-cols-1' in n.classes()]:
        for n in kids(grid):
            bodies=[x for x in n.nodes() if 'flex-grow-1' in x.classes()]
            links=[a for body in bodies for a in kids(body) if a.tag=='a' and 'whiteitem' in a.classes() and a.attrs.get('href')]
            if not links:continue
            row={'source_row_id':'base:'+identity(r['request_url'])+':card:'+str(len(result)),'ordinal':len(result),'category':category,'source':r,'container_location':loc(grid),'links':[{'name':plain(d.raw(a)),'href':a.attrs['href'],'url':urldefrag(urljoin(r['request_url'],a.attrs['href']))[0],'hover':a.attrs.get('data-hover'),'location':loc(a),'classes':a.classes()} for a in links],**block(d,n)}
            result.append(row)
    return result
def main(phase):
    cache=inventory();records={r['request_url']:r for r in load(OUT/'manifest.json')['records']} if (OUT/'manifest.json').exists() else {}
    if phase=='plan':
        src=cache['https://poe2db.tw/kr/Items'];d=MaceDocument((ROOT/src['local_path']).read_bytes().decode('utf-8'))
        # Items 메뉴의 실제 링크만 범위로 사용. 항목명으로 상세 URL 생성 안 함.
        anchor=next(n for n in d.nodes('a') if n.attrs.get('href')=='Claws');menu=anchor.parent
        while menu and menu.attrs.get('id')!='아이템':menu=menu.parent
        assert menu is not None
        registry=[];seen=set();allcards=[]
        modifier=load(ROOT/'collections/poe2db_modifier_pages/manifest.json')['records']
        for a in menu.nodes():
            if a.tag!='a' or not a.attrs.get('href') or a.attrs['href'].startswith('#'):continue
            slug=a.attrs['href'];url=urljoin(src['request_url'],slug)
            if url in seen:continue
            seen.add(url);mode='include' if slug in EQUIPMENT else 'existing_domain' if slug in EXISTING else 'overview' if slug in ('Items','/kr/Flasks') else 'scope_pending'
            entry={'category':slug,'name':plain(d.raw(a)),'url':url,'scope':mode,'scope_evidence':block(d,a),'index_source':src,'disabled_in_source':'disabled' in a.classes(),'scope_reason':'명시 장비/주얼/유물/경로석/서판 기초 목록' if mode=='include' else '기존 젬·고유·Augment·주입·Essence 자료와 경계 분리; 전수 확보를 뜻하지 않음' if mode=='existing_domain' else '분류 묶음 안내' if mode=='overview' else '소비/입장/화폐/오브젝트 계통. 장비 베이스와 다른 용도·기존 확보 중복 범위 미확정; 이번 상세 후보로 확정하지 않음','lists':[]}
            if mode=='include':
                sub=[s['request_url'] for s in modifier if s['request_url'].split('/')[-1].startswith(slug+'_')]
                urls=sub if sub and slug in {'Body_Armours','Helmets','Boots','Gloves','Shields'} else [url]
                for listurl in urls:
                    rr=fetch(listurl,cache,records);cc=cards(rr,slug);allcards+=cc
                    entry['lists'].append({'source':rr,'membership_evidence':[s.get('source_links') for s in modifier if s['request_url']==listurl],'cards':len(cc),'distinct_urls':len({a['url'] for c in cc for a in c['links']}),'status':'cards_observed' if cc else 'list_structure_unconfirmed'})
            registry.append(entry)
        candidates=list(dict.fromkeys(a['url'] for c in allcards for a in c['links']))
        save(OUT/'candidates.json',{'registry':registry,'cards':allcards,'detail_urls':candidates,'reuse_candidates':[u for u in candidates if u in cache]})
        print('후보',len(allcards),len(candidates),flush=True)
    else:
        c=load(OUT/'candidates.json')
        for url in c['detail_urls']:fetch(url,cache,records)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('phase',choices=['plan','details']);ap.add_argument('--snapshot',default='20260919');args=ap.parse_args()
    if not re.fullmatch(r'[A-Za-z0-9_-]+',args.snapshot):ap.error('잘못된 snapshot 이름')
    OUT=ROOT/'collections/poe2db_base_items'/args.snapshot;main(args.phase)

