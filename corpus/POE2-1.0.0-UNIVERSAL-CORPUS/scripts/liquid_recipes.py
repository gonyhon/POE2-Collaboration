"""저장 한국어 목걸이 주입 카드 정리·읽기 전용 조회. 네트워크/DB 없음."""
import argparse
import collections
import hashlib
import json
from pathlib import Path
from urllib.parse import urljoin
from normalize_modifier_pilot import Document, Node
from modifier_pages_lookup import plain, escape

ROOT=Path(__file__).resolve().parents[1]
PROBE=ROOT/'research/enchantment_scope_probe'
OUTPUT=ROOT/'derived/liquid_recipes/records.json'
CONTAINERS=('액체감정Passives','액체감정OnlyPassives')
NOTICE='저장 사이트 기재 목걸이 주입 레시피 · AUDITED_PARTIAL · version_unconfirmed. 표시 순서는 게임 필수 순서 인증이 아니며 효과·0.5.5 동일성·인게임 적용은 미검증입니다.'
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,x):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def children(n):return [c for c in n.children if isinstance(c,Node)]
def location(n):return {'character_start':n.start,'character_end':n.end}
def link(doc,n,url):return {'name':plain(doc.raw(n)),'href':n.attrs.get('href'),'url':urljoin(url,n.attrs['href']) if n.attrs.get('href') else None,'hover':n.attrs.get('data-hover'),'attributes':n.attrs,'html':doc.raw(n),'location':location(n),'metadata_status':'identifier_not_provided_not_inferred'}

def build():
    m=next(x for x in load(PROBE/'manifest.json') if x['url']=='https://poe2db.tw/kr/Liquid_Emotions')
    p=PROBE/m['path'];blob=p.read_bytes()
    if len(blob)!=m['bytes'] or hashlib.sha256(blob).hexdigest()!=m['sha256']:raise ValueError('저장 원문 바이트/해시 불일치')
    source={**m,'local_path':p.relative_to(ROOT).as_posix()};text=blob.decode('utf-8');doc=Document(text)
    rows=[];containers=[]
    for cid in CONTAINERS:
        sections=[n for n in doc.nodes() if n.attrs.get('id')==cid]
        if len(sections)!=1:raise ValueError('목록 컨테이너 부재/복수: '+cid)
        section=sections[0];grids=[n for n in section.nodes() if 'row-cols-1' in n.classes()]
        if len(grids)!=1:raise ValueError('카드 grid 부재/복수: '+cid)
        cards=children(grids[0]);containers.append({'id':cid,'location':location(section),'grid_location':location(grids[0]),'card_count':len(cards),'basis':'Liquid Emotions의 Passives/Only Passives 전용 탭; 주입 설명과 재료 링크 카드. 아이템·지도·주얼 컨테이너 제외'})
        for i,card in enumerate(cards):
            rid='liquid:'+m['sha256'][:16]+':'+cid+':'+str(i)
            bodies=[n for n in card.nodes() if 'flex-grow-1' in n.classes()]
            blocks=[];results=[];materials=[];issues=[]
            if len(bodies)!=1:issues.append('body_missing_or_multiple')
            else:
                for bi,b in enumerate(children(bodies[0])):
                    anchors=[n for n in b.nodes() if n.tag=='a']
                    if bi==0:
                        results=[link(doc,n,m['url']) for n in anchors if 'PassiveSkills' in n.classes()]
                        role='result_title'
                    elif 'property' in b.classes():
                        ingredients=[n for n in anchors if 'BlightCraftingItems' in n.classes()]
                        role='recipe' if ingredients else 'additional_property'
                        first=len(materials)
                        materials.extend({**link(doc,n,m['url']),'display_index':first+j} for j,n in enumerate(ingredients))
                    elif 'implicitMod' in b.classes():role='effect'
                    elif 'separator' in b.classes():role='separator'
                    else:role='unclassified_preserved';issues.append('unsupported_block')
                    blocks.append({'index':bi,'role':role,'text':plain(doc.raw(b)),'html':doc.raw(b),'location':location(b),'attributes':b.attrs})
            if len(results)!=1:issues.append('result_missing_or_multiple')
            if not materials:issues.append('materials_absent')
            if not any(b['role']=='effect' for b in blocks):issues.append('effect_not_recorded')
            rows.append({'source_row_id':rid,'container':cid,'card_index':i,'location':location(card),'raw_html':doc.raw(card),
                'result_passives':results,'materials':materials,'blocks':blocks,'status':'source_card' if not issues else 'incomplete_or_unsupported','issues':issues,
                'identity_link':{'status':'page_link_only','explicit_node_identifiers':[],'korean_tree_candidates':[],'official_candidates':[],'reason':'카드에는 표시명·URL·hover만 확보. 명시 id/skill/hash 없음; slug·이름·cache hash로 연결하지 않음'},
                'detail_status':'not_acquired_in_this_recipe_layer','detail_note':'목록 카드만 사용. 연결된 페이지·hover 상세를 확보한 것으로 간주하지 않음; 다른 collection의 전체 보유 여부는 미조사'})
    names=collections.Counter(x['name'] for r in rows for x in r['result_passives']);urls=collections.Counter(x['url'] for r in rows for x in r['result_passives'])
    data={'status':'AUDITED_PARTIAL','notice':NOTICE,'source':source,'containers':containers,'records':rows,
        'counts':{'cards':len(rows),'records':len(rows),'incomplete_or_unsupported':sum(bool(r['issues']) for r in rows),'explicit_identity_linked':0,'page_link_only':len(rows),'duplicate_name_groups':sum(n>1 for n in names.values()),'duplicate_url_groups':sum(n>1 for n in urls.values())}}
    save(OUTPUT,data)
    save(OUTPUT.parent/'unresolved.json',{'identity_gap':'전 카드 명시 노드 식별 근거 부재; 페이지 링크 수준','detail_gap':'카드 밖 상세 미확보(이번 조회층 기준)','records':[{'source_row_id':r['source_row_id'],'issues':r['issues']} for r in rows if r['issues']]})
    lines=['# 저장 목걸이 주입 레시피 색인','','[사용법](README.md) · '+NOTICE,'','|출처 행 ID|결과|재료(표시 순서)|상태|','|---|---|---|---|']
    for r in rows:lines.append('|'+ '|'.join(escape(x) for x in (r['source_row_id'],' / '.join(a['name'] for a in r['result_passives']),' → '.join(a['name'] for a in r['materials']),r['status']))+'|')
    p=ROOT/'docs/liquid_recipes/INDEX.md';p.parent.mkdir(parents=True,exist_ok=True);p.write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps(data['counts'],ensure_ascii=False));return data

def search(q,limit=30):
    d=load(OUTPUT)
    if q.startswith('liquid:'):mode='exact_source_row_id';found=[r for r in d['records'] if r['source_row_id']==q]
    elif q.startswith(('http://','https://')):mode='exact_result_url';found=[r for r in d['records'] if any(a['url']==q for a in r['result_passives'])]
    else:
        mode='exact_name_casefold';found=[r for r in d['records'] if any(a['name'].casefold()==q.casefold() for a in r['result_passives'])]
        if not found:mode='substring_name_casefold';found=[r for r in d['records'] if any(q.casefold() in a['name'].casefold() for a in r['result_passives'])]
    return {'status':'found' if found else 'not_found','notice':NOTICE,'query':q,'search_mode':mode,'source':d['source'],'total':len(found),'shown':len(found[:limit]),'omitted':max(0,len(found)-limit),'results':found[:limit]}

def markdown(d):
    lines=['# 저장 목걸이 주입 레시피','',d['notice'],f"상태 {d['status']} · 전체 {d['total']} / 표시 {d['shown']} / 생략 {d['omitted']} 카드 · {d['search_mode']}",'','출처: '+escape(json.dumps(d['source'],ensure_ascii=False))]
    for r in d['results']:
        lines+=['','## '+escape(' / '.join(a['name'] for a in r['result_passives']) or '결과 이름 미확보'),'- 행: '+escape(r['source_row_id']),'- 위치: '+escape(json.dumps(r['location']))+' · '+escape(r['container']),'- 상태: '+r['status']+' · '+escape(json.dumps(r['issues'],ensure_ascii=False))]
        for a in r['result_passives']:lines.append('- 결과 URL: '+escape(a['url'])+' · hover: '+escape(a['hover']))
        lines+=['','재료(표시 순서·중복 보존):']
        for i,a in enumerate(r['materials']):lines.append(str(i+1)+'. '+escape(a['name'])+' · '+escape(a['url'])+' · href='+escape(a['href']))
        lines+=['','같은 카드의 효과·추가 속성(원문 순서):']
        for b in r['blocks']:
            if b['role'] not in ('result_title','recipe','separator'):lines.append('- ['+b['role']+'] '+escape(b['text']).replace('\n','<br>'))
        lines+=['- 공식/기존 한국어 연결: '+escape(json.dumps(r['identity_link'],ensure_ascii=False)),'- 상세: '+r['detail_status']+' · '+r['detail_note'],'- 전체 원문: '+escape(d['source']['local_path'])+' (위 character_start/end, UTF-8 문자 위치); JSON raw_html 및 blocks에 모두 보존']
    return '\n'.join(lines)

def query(q,limit=30,json_output=False):
    d=search(q,limit);return json.dumps(d,ensure_ascii=False,indent=2) if json_output else markdown(d)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--build',required=True,action='store_true');ap.parse_args();build()
