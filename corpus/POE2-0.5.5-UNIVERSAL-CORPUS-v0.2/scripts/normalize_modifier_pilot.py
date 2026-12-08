"""저장 대표 자료만 읽는 Modifiers 파일럿. JS 평가·네트워크·조회 통합 없음."""
import argparse
import hashlib
import json
import re
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, urljoin, urlsplit

ROOT=Path(__file__).resolve().parents[1]
INPUT=ROOT/'research/modifier_source_probe'
OUTPUT=ROOT/'research/modifier_normalization_pilot'
RINGS={lang:f'https://poe2db.tw/{lang}/Rings' for lang in ('kr','us')}
COMMON={'effect_equivalence':'unconfirmed','version_equivalence':'unconfirmed','in_game_validation':'unverified'}

def read(path):return json.loads(path.read_text(encoding='utf-8'))
def save(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def pointer(*parts):return '/'+ '/'.join(str(p).replace('~','~0').replace('/','~1') for p in parts)

class Node:
    def __init__(self,tag,attrs,start=0,parent=None):
        self.tag=tag;self.attrs=dict(attrs);self.start=start;self.end=start;self.parent=parent;self.children=[]
    def nodes(self):
        yield self
        for c in self.children:
            if isinstance(c,Node):yield from c.nodes()
    def text(self):return ''.join(c.text() if isinstance(c,Node) else c for c in self.children)
    def classes(self):return self.attrs.get('class','').split()

class Document(HTMLParser):
    VOID={'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
    def __init__(self,text):
        super().__init__(convert_charrefs=True)
        self.source=text;self.lines=[0]+[m.end() for m in re.finditer('\n',text)]
        self.root=Node('root',[]);self.stack=[self.root];self.feed(text);self.close()
        for n in self.stack:n.end=len(text)
    def pos(self):
        line,col=self.getpos();return self.lines[line-1]+col
    def handle_starttag(self,tag,attrs):
        node=Node(tag,attrs,self.pos(),self.stack[-1]);node.end=node.start+len(self.get_starttag_text())
        self.stack[-1].children.append(node)
        if tag not in self.VOID:self.stack.append(node)
    def handle_startendtag(self,tag,attrs):
        self.handle_starttag(tag,attrs)
        if tag not in self.VOID:self.stack.pop()
    def handle_endtag(self,tag):
        end=self.source.find('>',self.pos())+1
        for i in range(len(self.stack)-1,0,-1):
            if self.stack[i].tag==tag:
                for n in self.stack[i:]:n.end=end
                del self.stack[i:];break
    def handle_data(self,data):self.stack[-1].children.append(data)
    def nodes(self,tag=None):return [n for n in self.root.nodes() if tag is None or n.tag==tag]
    def raw(self,n):return self.source[n.start:n.end]
    def anchors(self,url):
        return [{'href':n.attrs['href'],'url':urljoin(url,n.attrs['href']),'text':n.text(),
                 'html':self.raw(n),'character_start':n.start,'character_end':n.end}
                for n in self.nodes('a') if 'href' in n.attrs]

def strict_object(pairs):
    result={}
    for k,v in pairs:
        if k in result:raise ValueError('중복 JSON key: '+k)
        result[k]=v
    return result
def reject_constant(value):raise ValueError('JSON 외 상수: '+value)
DECODER=json.JSONDecoder(object_pairs_hook=strict_object,parse_constant=reject_constant)

class ParsingUnsupported(ValueError):
    """호출 위치를 안전하게 구분할 수 없는 입력."""

def js_tokens(body):
    """제한된 JS 어휘 분석. 문자열은 불투명 토큰, 주석은 공백처럼 처리한다."""
    tokens=[];i=0
    def unsupported(reason):raise ParsingUnsupported(f'파싱 미지원: {reason} (script 위치 {i})')
    while i<len(body):
        c=body[i]
        if c.isspace():i+=1;continue
        if body.startswith('//',i):
            i+=2
            while i<len(body) and body[i] not in '\r\n\u2028\u2029':i+=1
            continue
        if body.startswith('/*',i):
            end=body.find('*/',i+2)
            if end<0:unsupported('닫히지 않은 블록 주석')
            i=end+2;continue
        if c in "\"'":
            start=i;quote=c;i+=1
            while i<len(body):
                if body[i]=='\\':
                    i+=2
                    if i<=len(body) and body[i-1:i]=='\r' and body[i:i+1]=='\n':i+=1
                    continue
                if body[i]==quote:break
                if body[i] in '\r\n\u2028\u2029':unsupported('문자열의 이스케이프 없는 줄바꿈')
                i+=1
            if i>=len(body):unsupported('닫히지 않은 문자열')
            i+=1;tokens.append((None,start,i));continue
        if c=='`':unsupported('템플릿 리터럴')
        if c=='/':unsupported('정규식/나눗셈 구문 판별')
        if c=='\\':unsupported('문자열 밖 이스케이프 식별자')
        if body.startswith(('<!--','-->'),i):unsupported('레거시 HTML 주석')
        start=i
        if c.isalnum() or c in '_$':
            i+=1
            while i<len(body) and (body[i].isalnum() or body[i] in '_$'):i+=1
        else:i+=1
        tokens.append((body[start:i],start,i))
    return tokens

def extract_views(text):
    """script 요소의 ModsView 단일 JSON 인수만 읽고 JS 표현식은 거부한다."""
    doc=Document(text);values=[]
    for script in doc.nodes('script'):
        if script.attrs.get('src'):continue
        raw=doc.raw(script);opening=raw.find('>')+1
        body=raw[opening:raw.lower().rfind('</script')]
        if 'ModsView' not in body:continue
        tokens=js_tokens(body)
        for i in range(len(tokens)-2):
            if [t[0] for t in tokens[i:i+3]]!=['new','ModsView','(']:continue
            if i and tokens[i-1][0]=='.':continue
            start=tokens[i+2][2]
            while start<len(body) and body[start].isspace():start+=1
            value,end=DECODER.raw_decode(body,start)
            if not isinstance(value,dict) or not re.match(r'\s*\)\s*;',body[end:]):
                raise ValueError('지원하지 않는 ModsView 인수/후행 표현식')
            values.append({'value':value,'character_start':script.start+opening+start,
                           'character_end':script.start+opening+end})
    if not values:raise ValueError('ModsView JSON 없음')
    return values

def identifiers(row,category,page_url):
    found=[]
    if isinstance(row.get('Code'),str) and row['Code']:
        found.append({'kind':'mod_id','field':'Code','value':row['Code'],'basis':'explicit_code'})
    hover=row.get('hover')
    if isinstance(hover,str):
        for s in parse_qs(urlsplit(hover).query).get('s',[]):
            m=re.fullmatch(r'Data[\\/]Mods[\\/]([^/\\]+)',s)
            if m:found.append({'kind':'mod_id','field':'hover','value':m[1],'basis':'explicit_data_mods_query','query_value':s})
    name=row.get('Name');links=Document(name).anchors(page_url) if isinstance(name,str) else []
    if name is None:role='field_absent' if 'Name' not in row else 'null_value'
    elif not name:role='empty_value'
    elif links and category in ('essence','perfect_essence'):role='crafting_item_markup'
    elif any(name==f['value'] for f in found):role='identifier_label_corroborated'
    elif category in ('corrupted','corruption_upgrade'):role='possible_identifier_unconfirmed'
    elif category=='normal':role='display_name'
    else:role='unclassified_preserved'
    ids=sorted({x['value'] for x in found})
    return {'evidence':found,'mod_id':ids[0] if len(ids)==1 else None,
            'status':'conflicting_identifiers' if len(ids)>1 else ('explicit_id' if ids else 'field_absent'),
            'name_role':role,'name_raw':name,'name_links':links}

class Sources:
    def __init__(self):
        self.rows=read(INPUT/'manifest.json');self.byurl={r['url']:r for r in self.rows}
        for r in self.rows:
            data=(INPUT/r['path']).read_bytes()
            if hashlib.sha256(data).hexdigest()!=r['sha256'] or len(data)!=r['bytes']:
                raise ValueError('입력 해시/바이트 불일치: '+r['url'])
    def sid(self,url):return hashlib.sha256(url.encode()).hexdigest()[:16]
    def text(self,url):
        r=self.byurl[url]
        if r['status']!=200:raise ValueError('HTTP 성공 자료가 아님: '+url)
        return (INPUT/r['path']).read_text(encoding='utf-8')
    def data(self,suffix):
        url=next(u for u in self.byurl if u.endswith(suffix));return url,json.loads(self.text(url))
    def loc(self,url,**kw):return {'source_id':self.sid(url),**kw}

def build():
    src=Sources();evidence=read(INPUT/'evidence.json')
    result={'schema_version':'1.0','status':'AUDITED_PARTIAL','scope':'저장 대표 자료 정규화 파일럿',
        'interpretation':dict(COMMON,source_code_export_identity='unconfirmed',version_status='version_unconfirmed'),
        'sources':[dict(r,source_id=src.sid(r['url']),local_path=(INPUT/r['path']).relative_to(ROOT).as_posix()) for r in src.rows],
        'pages':[],'modifier_rows':[],'item_pages':[],'augment_items':[],'translation_records':[],
        'token_records':[],'handler_records':[],'relationships':[],'unresolved':[]}
    rels=result['relationships'];issues=result['unresolved']
    def issue(kind,ref,**extra):issues.append({'status':kind,'reference':ref,**extra})
    def relation(kind,status,**extra):
        row={'relation_id':f'relation:{len(rels)}','type':kind,'status':status,**COMMON,**extra};rels.append(row);return row
    for r in src.rows:
        if r['status']!=200:issue('http_access_failure',src.sid(r['url']),http_status=r['status'],message_ko='실패 응답을 상세 필드로 해석하지 않음')
    for lang,url in RINGS.items():
        text=src.text(url);doc=Document(text)
        for vi,parsed in enumerate(extract_views(text)):
            v=parsed['value'];page_id=f'{src.sid(url)}:view:{vi}'
            page={'page_id':page_id,'language':lang,'source':src.loc(url,character_start=parsed['character_start'],character_end=parsed['character_end']),
                  'view_context':{k:x for k,x in v.items() if not isinstance(x,list)},'categories':[],'language_links':doc.anchors(url)}
            result['pages'].append(page)
            for cat,rows in v.items():
                if not isinstance(rows,list):continue
                category={'category':cat,'state':'source_rows' if rows else 'explicit_empty_array','row_ids':[]}
                page['categories'].append(category)
                for i,raw in enumerate(rows):
                    rid=f'{page_id}:{cat}:{i}';category['row_ids'].append(rid)
                    identity=identifiers(raw,cat,url)
                    hover_url=urljoin(url,raw['hover']) if raw.get('hover') else None
                    hover=src.byurl.get(hover_url)
                    entry={'row_id':rid,'page_id':page_id,'language':lang,'category':cat,'ordinal':i,
                           'source':src.loc(url,view_index=vi,json_pointer=pointer(cat,i)),
                           'raw_value':raw,'identification':identity,'extraction_status':'parsed',
                           'hover_status':'field_absent' if not hover_url else ('http_access_failure' if hover and hover['status']!=200 else ('saved_success' if hover else 'not_collected')),
                           'hover_url':hover_url,'hover_source_id':src.sid(hover_url) if hover else None}
                    result['modifier_rows'].append(entry)
                    if identity['status']!='explicit_id':issue('link_unconfirmed',rid,reason=identity['status'],message_ko='원문 행 보존. Name/순번으로 ID를 채우지 않음')
                    if identity['name_role']=='unclassified_preserved':issue('extraction_unsupported',rid,field='Name',message_ko='이 category의 Name 의미를 확정하지 않음')
                    if cat in ('essence','perfect_essence'):
                        urls=sorted({a['url'] for a in identity['name_links']})
                        system='alloy' if raw.get('IsAlloy') is True else 'essence'
                        status='source_listed' if identity['status']=='explicit_id' and len(urls)==1 else 'link_unconfirmed'
                        relation('essence_item_class_mod' if system=='essence' else 'other_crafting_item_class_mod',status,
                                 source_rows=[rid],system=system,item_urls=urls,mod_id=identity['mod_id'],
                                 class_context=v.get('baseitem'),generation_raw=raw.get('ModGenerationTypeID'),
                                 source=entry['source'],item_metadata_status='not_collected',
                                 basis='같은 행의 Name 링크·Code/query·baseitem 맥락',raw_relation_fields=raw)
                        if status!='source_listed':issue('link_unconfirmed',rid,reason='crafting_relation_ambiguous')
    # 명시 ID가 한쪽에만 있는 경우 상대 Name을 확정 식별자로 승격하지 않는다.
    def item_context_of(row):
        return tuple(sorted({urlsplit(a['url']).path.split('/',2)[-1] for a in row['identification']['name_links']})) if row['category'] in ('essence','perfect_essence') else ()
    by_id={r['row_id']:r for r in result['modifier_rows']}
    grouped=defaultdict(lambda:defaultdict(list))
    for r in result['modifier_rows']:
        ident=r['identification']
        if ident['status']=='explicit_id':
            items=item_context_of(r)
            grouped[(r['category'],ident['mod_id'],items)][r['language']].append(r['row_id'])
    for (cat,mid,item_context),langs in sorted(grouped.items()):
        if langs.get('kr') and langs.get('us'):
            status='id_string_match' if len(langs['kr'])==len(langs['us'])==1 else 'multiple_candidates'
            rel=relation('language_expression_mapping',status,kr_rows=langs['kr'],us_rows=langs['us'],
                         mod_id=mid,category=cat,item_context=list(item_context),basis='명시 ID 및 category·제작 아이템 경로 일치',
                         cardinality=f"{len(langs['kr'])}:{len(langs['us'])}")
            if status=='multiple_candidates':issue('link_unconfirmed',rel['relation_id'],reason='multiple_candidates')
        else:
            present=next(iter(langs));other='us' if present=='kr' else 'kr'
            named=[r for r in result['modifier_rows'] if r['language']==other and r['category']==cat and r['raw_value'].get('Name')==mid and item_context_of(r)==item_context]
            candidates=[r['row_id'] for r in named if r['identification']['status']=='field_absent']
            if candidates:
                rel=relation('language_expression_mapping','link_unconfirmed',explicit_rows=langs[present],candidate_rows=candidates,
                             mod_id=mid,basis='상대 Name 문자열이 명시 ID와 일치하나 상대의 독립 ID 근거 미확보',cardinality=f'{len(langs[present])}:{len(candidates)}')
                issue('link_unconfirmed',rel['relation_id'],reason='name_only_candidate')
            else:issue('link_unconfirmed',langs[present],reason='no_explicit_id_counterpart',mod_id=mid)
        # 정상 대응의 존재와 무관하게 같은 범위의 추가 동명 행을 진단한다.
        names={mid}
        for row_ids in langs.values():
            names.update(by_id[rid]['raw_value'].get('Name') for rid in row_ids)
        names.discard(None)
        for present,row_ids in langs.items():
            other='us' if present=='kr' else 'kr'
            named=[r for r in result['modifier_rows'] if r['language']==other and r['category']==cat
                   and item_context_of(r)==item_context and r['raw_value'].get('Name') in names]
            for r in named:
                identity=r['identification']
                reason=('row_identifier_conflict' if identity['status']=='conflicting_identifiers' else
                        ('explicit_id_mismatch' if identity['status']=='explicit_id' and identity['mod_id']!=mid else None))
                if reason:
                    issue('link_unconfirmed',r['row_id'],reason=reason,explicit_rows=row_ids,other_row=r['row_id'],
                          expected_mod_id=mid,other_mod_id=identity['mod_id'],other_evidence=identity['evidence'],
                          explicit_evidence=[{'row_id':rid,'source':by_id[rid]['source'],'identification':by_id[rid]['identification']} for rid in row_ids],
                          other_source=r['source'],name_raw=r['raw_value']['Name'],category=cat,item_context=list(item_context),
                          message_ko='같은 범위의 동명 행에 명시 ID 불일치 또는 행 내부 충돌. 두 행이 같은 게임 mod여야 한다는 의미 아님')
    # 3개 대표 아이템의 모든 실제 popup 및 Type/부여 표를 원문과 함께 보존.
    for detail in evidence['details']:
        for pair in detail['language_pair']:
            url=pair['source']['url'];doc=Document(src.text(url));metadata_rows=[];effect_tables=[]
            for ti,table in enumerate(doc.nodes('table')):
                rows=[]
                for tr in [n for n in table.nodes() if n.tag=='tr']:
                    cells=[n.text().strip() for n in tr.children if isinstance(n,Node) and n.tag in ('td','th')]
                    rows.append({'cells':cells,'html':doc.raw(tr),'character_start':tr.start,'character_end':tr.end})
                    if len(cells)==2 and cells[0]=='Type' and cells[1].startswith('Metadata/'):
                        metadata_rows.append(dict(rows[-1],metadata=cells[1],table_index=ti))
                if rows and rows[0]['cells'][:2]==['Class','Modifier']:
                    effect_tables.append({'table_index':ti,'rows':rows,'html':doc.raw(table),'character_start':table.start,'character_end':table.end,
                                          'row_mod_id_status':'field_absent','language_row_mapping':'unconfirmed'})
            popups=[]
            for pi,n in enumerate(n for n in doc.nodes('div') if 'newItemPopup' in n.classes()):
                blocks=[]
                for b in n.nodes():
                    if b.tag=='div' and set(b.classes())&{'property','implicitMod','explicitMod','bondedMod'}:
                        blocks.append({'ordinal':len(blocks),'classes':b.classes(),'html':doc.raw(b),'text':b.text(),
                                       'character_start':b.start,'character_end':b.end,
                                       'effect_channel':'bonded' if 'bondedMod' in b.classes() else ('ordinary' if 'implicitMod' in b.classes() else 'other_source_block')})
                popups.append({'popup_id':f'{src.sid(url)}:popup:{pi}','html':doc.raw(n),'text':n.text(),'blocks':blocks,
                               'character_start':n.start,'character_end':n.end,'expression_identity':'unconfirmed'})
            result['item_pages'].append({'page_id':src.sid(url),'source':src.loc(url),'url':url,'metadata_rows':metadata_rows,
                'popups':popups,'effect_tables':effect_tables,'language_links':doc.anchors(url)})
            if len({r['metadata'] for r in metadata_rows})!=1:issue('link_unconfirmed',src.sid(url),reason='metadata_missing_or_multiple')
    # 실제 언어 전환 링크는 페이지 관계로만 저장.
    allpages=[(url,Document(src.text(url)).anchors(url)) for url in RINGS.values()]+[(p['url'],p['language_links']) for p in result['item_pages']]
    urls={u for u,_ in allpages}
    for url,anchors in allpages:
        for a in anchors:
            if '/kr/' in url and a['url'] in urls and '/us/' in a['url']:
                relation('language_page_mapping','site_language_link',from_source=src.sid(url),to_source=src.sid(a['url']),anchor=a,
                         basis='실제 언어 전환 href. 문장·popup 1:1 대응 근거 아님')
    augurl,aug=src.data('/augments.min.json')
    for detail in evidence['details']:
        ids={p['metadata'] for p in detail['language_pair']}
        if len(ids)!=1:continue
        mid=next(iter(ids))
        if mid not in aug:continue
        raw=aug[mid];item={'metadata':mid,'source':src.loc(augurl,json_pointer=pointer(mid)),'raw_value':raw}
        result['augment_items'].append(item)
        for cat,fields in raw['categories'].items():
            for channel,prefix in [('ordinary',''),('bonded','bonded_')]:
                if prefix+'stats' not in fields and prefix+'stat_text' not in fields:continue
                relation('augment_item_category_stats','source_listed',metadata=mid,category=cat,effect_channel=channel,
                         target=fields.get('target'),target_status='source_present' if 'target' in fields else 'field_absent',
                         stats=fields.get(prefix+'stats'),stat_text=fields.get(prefix+'stat_text'),
                         stats_status='source_present' if prefix+'stats' in fields else 'field_absent',
                         stat_text_status='source_present' if prefix+'stat_text' in fields else 'field_absent',
                         limit=raw.get('limit'),limit_status='source_present' if 'limit' in raw else 'field_absent',
                         required_level=raw.get('required_level'),raw_numeric_values_status='field_absent',
                         source=src.loc(augurl,json_pointer=pointer(mid,'categories',cat)),
                         basis='동일 export Metadata/category의 원래 stats/stat_text. 배열 순서로 문장 1:1 대응하지 않음')
        for page in result['item_pages']:
            metadata_set={r['metadata'] for r in page['metadata_rows']}
            if metadata_set=={mid}:
                relation('item_page_metadata_mapping','metadata_string_match',page_id=page['page_id'],metadata=mid,
                         source=item['source'],basis='HTML Type 행과 export Metadata 키의 문자열 일치. popup 표현 동일성 미확정')
        issue('field_absent',mid,field='raw_numeric_values',message_ko='StatsValues/BondedStatsValues 원시 배열을 export가 제공하지 않음. 표시 문구에서 역산하지 않음')
    # 실제 저장 번역 대표 객체만 선택. evidence 값과 원본 pointer가 일치해야 한다.
    trurl,tr=src.data('/stat_descriptions.min.json');handler_refs=set()
    for sample in evidence['translations']['representatives']:
        i=int(sample['pointer'][1:]);raw=tr[i]
        if raw!=sample['value']:raise ValueError('번역 evidence와 원본 불일치')
        rid=f'{src.sid(trurl)}:translation:{i}'
        result['translation_records'].append({'record_id':rid,'source':src.loc(trurl,json_pointer=pointer(i)),'raw_value':raw})
        for language,rules in raw.items():
            if language in ('ids','trade_stats'):continue
            if not isinstance(rules,list):issue('extraction_unsupported',rid,field=language);continue
            for j,rule in enumerate(rules):
                for handlers in rule.get('index_handlers',[]):handler_refs.update(handlers)
                relation('display_template_stats','source_listed',record_id=rid,language=language,ids=raw['ids'],rule=rule,
                         source=src.loc(trurl,json_pointer=pointer(i,language,j)),basis='같은 번역 객체의 ids·condition·format·index_handlers·string. 번역 실행 안 함')
    sfurl,sf=src.data('/stats_by_file.min.json')
    for sample in evidence['stats_by_file']['representatives']:
        key=sample['key'];raw=sf[key]
        if raw!=sample['value']:raise ValueError('토큰 evidence 불일치')
        result['token_records'].append({'source':src.loc(sfurl,json_pointer=pointer(key)),'key':key,'raw_value':raw})
        relation('display_tokens_stats','source_listed',template=key,tokens=raw['tokens'],source=src.loc(sfurl,json_pointer=pointer(key)),
                 basis='원본 token.stat 명시. generated_name은 mod ID가 아님')
        for token in raw['tokens']:
            handler_refs.update(token.get('stat_value_handlers',[]))
            if token.get('stat_value_handler'):handler_refs.add(token['stat_value_handler'])
    hurl,handlers=src.data('/stat_value_handlers.min.json')
    for name in sorted(handler_refs):
        result['handler_records'].append({'handler_id':name,'status':'source_present' if name in handlers else 'link_unconfirmed',
            'raw_value':handlers.get(name),'source':src.loc(hurl,json_pointer=pointer(name))})
        if name not in handlers:issue('link_unconfirmed',name,field='handler_reference')
    # 알려진 Metadata는 수집한 상세 URL과 정확히 연결되는 경우에만 추가한다.
    for rel in rels:
        if rel['type'] not in ('essence_item_class_mod','other_crafting_item_class_mod'):continue
        matches=[p for p in result['item_pages'] if p['url'] in rel['item_urls']]
        ids={x['metadata'] for p in matches for x in p['metadata_rows']}
        if len(ids)==1:rel.update(item_metadata=next(iter(ids)),item_metadata_status='source_type_row',item_pages=[p['page_id'] for p in matches])
        elif ids:rel['item_metadata_status']='link_unconfirmed'
    issue('link_unconfirmed','source_code_export_identity',message_ko='master 코드가 저장 export의 실제 생성 코드라는 증거 없음')
    issue('field_absent','Korean_translation_rules',message_ko='선택한 저장 번역 객체에 한국어 규칙 없음')
    result['counts']={'modifier_rows':len(result['modifier_rows']),'categories':dict(Counter(r['category'] for r in result['modifier_rows'])),
        'languages':dict(Counter(r['language'] for r in result['modifier_rows'])),
        'identification':dict(Counter(r['identification']['status'] for r in result['modifier_rows'])),
        'relationships':dict(Counter(r['type'] for r in rels)),'unresolved':dict(Counter(x['status'] for x in issues)),
        'item_pages':len(result['item_pages']),'popups':sum(len(p['popups']) for p in result['item_pages']),
        'augment_items':len(result['augment_items']),'translation_records':len(result['translation_records'])}
    result['selection']={'rings':'두 언어의 모든 ModsView 배열 category 및 모든 행·비배열 context',
        'item_pages':'evidence.details의 3개 아이템 양 언어: 모든 newItemPopup, Type 행, Class/Modifier 표',
        'augments':'evidence.details의 Metadata가 export에 존재하는 2개 전체 레코드',
        'translations':'evidence.translations.representatives의 5개 객체와 모든 언어 rule',
        'tokens':'evidence.stats_by_file.representatives의 1개 템플릿 객체',
        'handlers':'선택한 rule/token이 참조하는 handler만; 참조가 없는 additional_strength는 빈 배열 유지',
        'other_sources':'manifest의 35개 증거·응답 상태는 유지하되 다른 목록 전체는 정규화 대상 아님'}
    return result

def main():
    parser=argparse.ArgumentParser(description='저장 Modifiers 대표 자료 정규화 파일럿')
    parser.add_argument('--output-dir',type=Path,default=OUTPUT);args=parser.parse_args()
    data=build();save(args.output_dir/'pilot.json',data);save(args.output_dir/'unresolved.json',data['unresolved'])
    print(json.dumps({'status':'PASS','scope':data['scope'],'counts':data['counts']},ensure_ascii=False))
if __name__=='__main__':main()
