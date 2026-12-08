"""저장 Modifiers/Corruptions 별도 정규화와 읽기 전용 조회."""
import argparse,json,hashlib,sys
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'derived/modifier_reference'
DOC=ROOT/'docs/modifier_reference'
PATHS={'mods':'raw/repoe/mods.min.json','bases':'raw/repoe/base_items.min.json','relations':'raw/repoe/mods_by_base.min.json','classes':'raw/repoe/item_classes.min.json','corruptions':'raw/gemling_table/corruptions.json'}
NOTICE='저장 자료 기반 조회 · AUDITED_PARTIAL. required_level 의미·수치 단위 해석 미확정. spawn weight는 제작 확률이 아님. 관계 미관측은 적용 불가가 아님. 한국어 대응 미확보: 원문 영어/내부 ID 유지.'
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def save(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False),encoding='utf-8')
def pointer(*parts):return '/'+ '/'.join(str(x).replace('~','~0').replace('/','~1') for x in parts)
def build():
    raw={k:load(ROOT/v) for k,v in PATHS.items()};manifest=load(ROOT/'snapshot_manifest.json')['records'];sources={}
    for k,path in PATHS.items():
        r=next(r for r in manifest if r['path'].replace('\\','/')==path)
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==r['sha256']
        sources[k]=dict(r,path=path,version=raw[k].get('version','version_unconfirmed'))
    groups=[];relations=[]
    for cls,gs in raw['relations'].items():
        for tags,g in gs.items():
            gi=len(groups);groups.append({'item_class':cls,'tag_group':tags,'source_pointer':pointer(cls,tags),'value':g})
            for gen,families in g['mods'].items():
                for family,mods in families.items():
                    for mid,level in mods.items():
                        for bi,bid in enumerate(g['bases']):relations.append([gi,bi,bid,gen,family,mid,level])
    rows=[];byid=defaultdict(list)
    for cls,entries in raw['corruptions']['by_item_class'].items():
        for i,value in enumerate(entries):
            rid=len(rows);rows.append({'source_row_id':f'corruption:{rid}','source_pointer':pointer('by_item_class',cls,i),'item_class':cls,'value':value,
                'mod_link_status':'exact_id_present' if value['mod_id'] in raw['mods'] else 'link_validation_failed','link_basis':'동일 mod ID 문자열. source별 버전/효과 동일성은 미확정.'});byid[value['mod_id']].append(rid)
    idx={k:defaultdict(list) for k in ['stat','domain','generation','mod_relations','base_relations','class_relations']}
    for mid,r in raw['mods'].items():
        idx['domain'][r['domain']].append(mid);idx['generation'][r['generation_type']].append(mid)
        for sid in set(s['id'] for s in r['stats']):idx['stat'][sid].append(mid)
    for i,(gi,bi,bid,gen,fam,mid,lev) in enumerate(relations):
        idx['mod_relations'][mid].append(i);idx['base_relations'][bid].append(i);idx['class_relations'][groups[gi]['item_class']].append(i)
    counts={'mods':len(raw['mods']),'bases':len(raw['bases']),'relations':len(relations),'related_mods':len(idx['mod_relations']),'related_bases':len(idx['base_relations']),'corruption_source_rows':len(rows),'corruption_distinct_ids':len(byid)}
    data={'status':'AUDITED_PARTIAL','sources':sources,'mods':raw['mods'],'bases':raw['bases'],'classes':raw['classes'],'relation_groups':groups,'relations':relations,
        'relation_columns':['group_index','base_array_index','base_id','generation_type','family','mod_id','required_level'],
        'corruption_rows':rows,'corruption_metadata':{k:v for k,v in raw['corruptions'].items() if k!='by_item_class'},'counts':counts}
    index={k:dict(v) for k,v in idx.items()};index['corruption_ids']=dict(byid)
    return data,index

def build_outputs():
    data,index=build();save(OUT/'reference.json',data);save(OUT/'index.json',index)
    lines=['# Modifiers 색인','','저장 자료 기반 조회 · AUDITED_PARTIAL',NOTICE,'',str(data['counts']),'','## Domain / Generation 색인','']
    for kind in ['domain','generation']:
        for category,mids in index[kind].items():
            name=f'{kind}_{category}.md';lines.append(f'- [{kind}: {category} ({len(mids)})](indexes/{name})')
            p=DOC/'indexes'/name;p.parent.mkdir(parents=True,exist_ok=True)
            p.write_text('# '+category+'\n\n'+NOTICE+'\n\n'+ '\n'.join('- `'+mid+'`' for mid in mids)+'\n',encoding='utf-8')
    lines+=['','## 저장 관계의 item class','']
    for cls,ids in index['class_relations'].items():lines.append(f'- {cls}: 관계 {len(ids)}행')
    (DOC/'INDEX.md').write_text('\n'.join(lines)+'\n',encoding='utf-8');print(json.dumps(data['counts'],ensure_ascii=False))

@lru_cache(maxsize=1)
def stored():return load(OUT/'reference.json'),load(OUT/'index.json')

class Store:
    def __init__(self,data=None,index=None):
        self.data,self.index=stored() if data is None else (data,index)
        self.mod_order={mid:i for i,mid in enumerate(self.data['mods'])}
    def search(self,text,base_id=None,item_class=None,generation=None,domain=None,limit=30,baseline=False):
        d=self.data;q=text.casefold();mods=d['mods'];all_query=text=='*'
        matched={text} if text in mods else {mid for mid,r in mods.items() if all_query or q==mid.casefold() or q in (r.get('text','')+' '+r.get('name','')).casefold() or any(q==s['id'].casefold() for s in r['stats'])}
        base_filter=base_id is not None or item_class is not None
        base_ids={bid for bid,b in d['bases'].items() if (base_id is None or bid==base_id) and (item_class is None or item_class in [b['item_class'],d['classes'].get(b['item_class'],{}).get('name')])} if base_filter else set()
        valid_ids={mid for mid in matched if (not generation or mods[mid]['generation_type']==generation) and (not domain or mods[mid]['domain']==domain)}
        rels=defaultdict(list);diagnostics=[];observed=set()
        positions=self.index['mod_relations'].get(text,[]) if text in mods and self.index else range(len(d['relations']))
        if text in mods and text not in valid_ids:positions=[]
        for ri in positions:
            if not isinstance(ri,int) or not 0<=ri<len(d['relations']):
                diagnostics.append({'relation_index':ri,'error':'관계 색인 위치 없음','status':'link_validation_failed'});continue
            row=d['relations'][ri]
            if text in mods and self.index and row[5]!=text:
                diagnostics.append({'relation_index':ri,'error':'mod 관계 색인 ID 불일치','status':'link_validation_failed'});continue
            gi,bi,bid,gen,fam,mid,level=row
            if base_filter and bid not in base_ids and not (base_id==bid and bid not in d['bases'] and item_class is None):continue
            if mid in mods:
                if mid not in valid_ids:continue
            elif not ((all_query or q==mid.casefold()) and (not generation or generation==gen)):continue
            observed.add(mid);error=None
            if mid not in mods:error='관계의 mod ID 없음'
            elif bid not in d['bases']:error='관계의 base ID 없음'
            else:
                try:
                    g=d['relation_groups'][gi];original=g['value']
                    if original['bases'][bi]!=bid or original['mods'][gen][fam][mid]!=level or mods[mid]['required_level']!=level:error='원본 관계 또는 레벨 연결 불일치'
                except (IndexError,KeyError,TypeError):error='원본 관계 위치 확인 실패'
            if error:diagnostics.append({'relation_index':ri,'row':row,'error':error,'status':'link_validation_failed'});continue
            g=d['relation_groups'][gi]
            rels[mid].append({'relation_index':ri,'base_id':bid,'item_class':g['item_class'],'tag_group':g['tag_group'],'generation_type':gen,'family':fam,'required_level':level,
                'status':'source_export_listed','source':'relations','source_pointer':g['source_pointer']+pointer('mods',gen,fam,mid),'base_pointer':g['source_pointer']+pointer('bases',bi)})
        selected=sorted((mid for mid in valid_ids if not base_filter or mid in rels),key=self.mod_order.get)
        status=('linked_with_errors' if diagnostics else 'linked') if selected else ('link_validation_failed' if diagnostics else ('not_found' if not matched or (base_filter and not base_ids) else ('relations_not_observed' if base_filter and all_query and not observed else 'filtered_out')))
        results=[]
        for mid in selected[:limit]:
            r=mods[mid];corrupt=[]
            if baseline:
                for row in d['corruption_rows']:
                    if row['value']['mod_id']==mid:corrupt.append(dict(row,mod_link_status='exact_id_present',link_basis='원본 mod ID 정확히 일치. 버전/효과 동일성 미확정.'))
            results.append({'mod_id':mid,'source':'mods','source_pointer':pointer(mid),'value':r,'text_status':'available' if r.get('text') else 'not_stated','korean_status':'not_available',
                'interpretation_status':'required_level/단위/계산 조건 미확정','relations':rels[mid],'relation_status':'source_export_listed' if rels[mid] else 'not_observed_not_inapplicable',
                **({'corruptions_baseline_0_5':corrupt} if baseline else {})})
        if baseline:
            for row in d['corruption_rows']:
                mid=row['value']['mod_id']
                if mid not in mods and (all_query or q==mid.casefold()):diagnostics.append({'source_row':row,'error':'Corruption mod ID 연결 실패','status':'link_validation_failed'})
            if diagnostics:status='linked_with_errors' if selected else 'link_validation_failed'
        return {'query':text,'status':'AUDITED_PARTIAL','search_status':status,'notice_ko':NOTICE,'counts':d['counts'],'sources':d['sources'],
            'filters':{'base_id':base_id,'item_class':item_class,'generation_type':generation,'domain':domain,'matched_mods_before_filters':len(matched),'policy':'필터 밖 mod 관계 오류 제외. 필터 안 진단은 --limit과 무관하게 전부 표시.'},
            'total':len(selected),'returned':len(results),'omitted':max(0,len(selected)-len(results)),'results':results,'diagnostics':diagnostics,'diagnostics_omitted':0,
            **({'corruption_baseline_metadata':d['corruption_metadata']} if baseline else {})}

def render_original_name(name):
    """원문을 대체하지 않고 Markdown 구조 문자와 줄바꿈을 안전하게 표시한다."""
    if not name:
        return '원문 이름: 표기 없음 (ID·효과 문구로 대체하지 않음)'
    # 모든 비영숫자 문자를 문자 참조로 표시: HTML/Markdown 구문으로 해석되지 않는다.
    return '원문 이름: '+''.join(c if c.isalnum() or c == ' ' else f'&#{ord(c)};' for c in name)

def render(result):
    labels={'linked':'정상 조회 결과','linked_with_errors':'정상 결과 및 연결 오류','not_found':'일치하는 저장 자료 없음','filtered_out':'현재 필터에 해당하는 결과 없음','relations_not_observed':'선택 base/class의 저장 관계 미관측 (적용 불가 아님)','link_validation_failed':'저장 자료 연결 검증 실패'}
    out=['# Modifiers — 저장 자료 기반 조회','',NOTICE,labels[result['search_status']],f"전체 결과 {result['total']} / 표시 {result['returned']} / 생략 {result['omitted']}",str(result['counts'])]
    for entry in result['results']:
        r=entry['value'];s=result['sources']['mods'];out+=['',f"## {entry['mod_id']}",f"출처: {s['url']} · 수집 {s['fetched_at']} · {s['version']}",f"원문: {s['path']}#{entry['source_pointer']}",
            render_original_name(r.get('name')), '효과: '+r.get('text','원문 문구 미확보 (값 0 아님)'),f"generation: {r['generation_type']} · domain: {r['domain']}",f"required_level (의미 미확정): {r['required_level']}",'groups: '+str(r['groups']),
            '내부 stats / 값 범위: '+json.dumps(r['stats'],ensure_ascii=False),'가중치 조건과 원문 순서 (확률 아님):']
        out += [f"- [{i}] tag={w['tag']} / weight={w['weight']}" for i,w in enumerate(r['spawn_weights'])]
        if not r['spawn_weights']:out.append('가중치 배열 비어 있음. 인게임 조건 없음으로 확정하지 않음.')
        out+=['기타 조건 원문: '+json.dumps({k:v for k,v in r.items() if k not in ['text','name','stats','spawn_weights','groups','required_level','domain','generation_type']},ensure_ascii=False)]
        rs=entry['relations'];out+=[f"저장 base 관계 {len(rs)}행 / 표시 {min(20,len(rs))} / 생략 {max(0,len(rs)-20)}. 전체는 JSON에 보존. {entry['relation_status']}"]
        out += ['- '+json.dumps(x,ensure_ascii=False) for x in rs[:20]]
        if 'corruptions_baseline_0_5' in entry:
            out+=['### 별도 0.5 Corruptions 출처 행 (중복 ID 유지)',json.dumps(entry['corruptions_baseline_0_5'],ensure_ascii=False,indent=2)]
    out+=['','출처별 버전·수집 시각·해시:',json.dumps(result['sources'],ensure_ascii=False,indent=2),'연결 오류 진단 (표시 제한 없음):',json.dumps(result['diagnostics'],ensure_ascii=False,indent=2)]
    if 'corruption_baseline_metadata' in result:out+=['0.5 원본 설명:',json.dumps(result['corruption_baseline_metadata'],ensure_ascii=False,indent=2)]
    return '\n'.join(out)+'\n'

def query(text,**kwargs):
    json_output=kwargs.pop('json_output',False);result=Store().search(text,**kwargs)
    return json.dumps(result,ensure_ascii=False,indent=2) if json_output else render(result)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--build',action='store_true');args=p.parse_args()
    if args.build:build_outputs()
