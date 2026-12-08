"""공식 Character System·저장 한국어 상세 읽기 전용 조회. 외부 요청/DB 쓰기 없음."""
import hashlib
import json
from collections import defaultdict,Counter
from functools import lru_cache
from pathlib import Path
import re
import character_passive_search as passive
import normalize_character as official
from ascendancy_html_audit import AuditHTML
from verify_ascendancy_details import independent_links,tables_from_html,Text

ROOT=official.ROOT
OFF=ROOT/'derived/character_system/normalized.json'
KO=ROOT/'derived/ascendancy_details/normalized.json'
SUPPLEMENT=ROOT/'derived/abyssal_supplement/normalized.json'

def load_korean():
    """시점이 다른 원문을 덮어쓰지 않고 별도 페이지로 병합한 조회 입력을 만든다."""
    original=official.load(KO)
    if not SUPPLEMENT.exists():return original
    extra=official.load(SUPPLEMENT)
    for area in ('source_rows','pages','expressions','popups','effects','other_effect_blocks','hover_links','language_links','svg_elements','official_links','followups'):
        key='source_row_id' if area=='source_rows' else 'record_id'
        old={r[key] for r in original[area] if key in r}
        if old & {r[key] for r in extra[area] if key in r}:raise ValueError('보강 자료 로컬 ID 충돌: '+area)
        original[area]=original[area]+extra[area]
    for scope,rows in extra['scopes'].items():original['scopes'].setdefault(scope,[]).extend(rows)
    return original
LABELS={'linked':'정상 연결된 검색 결과','linked_with_errors':'정상 결과와 연결 검증 실패',
        'not_found':'일치하는 저장 자료 없음','filtered_out':'현재 필터에 해당하는 결과 없음',
        'invalid_filter':'잘못된 필터값','link_validation_failed':'저장 자료는 발견했지만 연결 검증 실패'}
NOTICE='AUDITED_PARTIAL. 공식 commit_labeled_0.5.5와 PoE2DB version_unconfirmed를 분리합니다. 식별 문자열 일치는 효과·버전 동일성 및 인게임 검증이 아닙니다. override를 적용하지 않았습니다. baseline 0.5는 이번 조회에 포함하지 않습니다.'
MAP={'id_hash_conflict':'conflicting_identifiers','no_official_counterpart':'official_target_not_found','insufficient_evidence':'identifier_table_absent'}

def esc(x):return re.sub(r'([\\`*_{}\[\]()#+.!|>~-])',r'\\\1',str(x)).replace('<','&lt;').replace('>','&gt;')
def block(x):
    text=json.dumps(x,ensure_ascii=False,indent=2);fence='`'*(max([len(s) for s in re.findall(r'`+',text)]+[2])+1)
    return fence+'json\n'+text+'\n'+fence
def bounded(rows,limit,path):return dict(total=len(rows),shown=min(len(rows),limit),omitted=max(0,len(rows)-limit),items=rows[:limit],full_source=path)
def require(ok,reason):
    if not ok:raise ValueError(reason)

class EffectIntegrityError(ValueError):
    def __init__(self,issues):
        super().__init__('원본 HTML 기준 효과 완전성/참조 검증 실패')
        self.issues=issues

def expected_effects(dom,pre,tables):
    """저장 레코드/참조 목록과 독립적으로 원문의 효과 위치와 소유자를 산출한다."""
    pops=dom.select('newItemPopup');eids=[pre+':table:'+str(pos) for pos,_ in tables]
    expected={}
    for area,classes in (('effects',('implicitMod',)),('other_effect_blocks',('explicitMod','qualityMod'))):
        rows=[]
        for node in dom.rows:
            kinds=[c for c in classes if c in node['attrs'].get('class','').split()]
            if not kinds:continue
            owners=[p for p in pops if p['start']<=node['start'] and node['end']<=p['end']]
            owner=min(owners,key=lambda p:p['end']-p['start']) if owners else None
            context=('main_ascendancy_popup' if 'ascendancyPassivePopup' in owner['attrs'].get('class','').split() else 'embedded_additional_popup') if owner else 'page_context'
            rows.append(dict(record_id=pre+':'+area+':'+str(node['start']),character_start=node['start'],character_end=node['end'],
                kinds=kinds,popup_record_id=pre+':popup:'+str(owner['start']) if owner else None,
                context=context,expression_ids=eids if context=='main_ascendancy_popup' else [],order=len(rows)))
        expected[area]=rows
    return expected

def check_effects(page,parts,expected):
    issues=[]
    for area,rows in expected.items():
        want={r['record_id']:r for r in rows};got=parts[area]
        counts=Counter(r['record_id'] for r in got);expected_ids=list(want)
        for rid in expected_ids:
            if not counts[rid]:issues.append(dict(kind='missing_effect',area=area,expected=want[rid]))
        for rid,n in counts.items():
            if n>1:issues.append(dict(kind='duplicate_effect',area=area,record_id=rid,count=n))
            if rid not in want:issues.append(dict(kind='unexpected_effect',area=area,record_id=rid))
        for r in got:
            if r['record_id'] not in want:continue
            raw=r['raw'];classes=('implicitMod',) if area=='effects' else ('explicitMod','qualityMod')
            observed=dict(record_id=r['record_id'],character_start=raw['character_start'],character_end=raw['character_end'],
                kinds=[c for c in classes if c in raw['attrs'].get('class','').split()],
                popup_record_id=r['popup_record_id'],context=r['context'],expression_ids=r['expression_ids'],order=r['order'])
            if observed!=want[r['record_id']]:issues.append(dict(kind='effect_identity_or_ownership_mismatch',area=area,expected=want[r['record_id']],observed=observed))
        actual_ids=[r['record_id'] for r in got];refs=page['record_ids'].get(area,[])
        if refs!=expected_ids or refs!=actual_ids:
            issues.append(dict(kind='page_effect_reference_mismatch',area=area,expected=expected_ids,references=refs,actual=actual_ids))
        # 현재 스키마의 팝업에는 효과 ID 배열이 없다. 각 효과의 소유 역참조 전체를 검사한다.
        owners={r['popup_record_id'] for r in rows}|{r.get('popup_record_id') for r in got}
        for owner in sorted(owners,key=lambda x:x or ''):
            exp=[r['record_id'] for r in rows if r['popup_record_id']==owner]
            actual=[r['record_id'] for r in got if r.get('popup_record_id')==owner]
            if exp!=actual:issues.append(dict(kind='popup_effect_reference_mismatch',area=area,popup_record_id=owner,expected=exp,actual=actual))
    if issues:raise EffectIntegrityError(issues)

class Store:
    def __init__(self,off=None,ko=None,pinned=None):
        self.off=official.load(OFF) if off is None else off
        self.ko=load_korean() if ko is None else ko
        self.pinned=official.read_input()[0] if pinned is None else pinned
        self.rebuild_indexes()

    def rebuild_indexes(self):
        """현재 입력에서 검색·소속·상세·검증 색인을 함께 재구성한다.

        목록 교체/삭제와 레코드 내부 변경을 동일하게 반영한다. 이전 파생
        목록이나 검증 결과를 현재 입력 대신 재사용하지 않는다.
        """
        self.records={};self.area={};self.pointer={};self.duplicate=set()
        self.terms=defaultdict(list);self.term_keys=defaultdict(set);self.exact=defaultdict(set);self.class_values=defaultdict(set);self.asc_values=defaultdict(set)
        self.membership=defaultdict(lambda:dict(classes=set(),ascendancies=set(),evidence=[]))
        self.owned_pairs=defaultdict(list);self.node_pairs=defaultdict(list);self.issues=defaultdict(list)
        self.classes={r['pointer']:r for r in self.off['records']['classes']};self.ascs={r['pointer']:r for r in self.off['records']['ascendancies']}
        self.asc_by_id=defaultdict(list)
        for p,r in self.ascs.items():self.asc_by_id[r['raw']['id']].append(p)
        for area in ('classes','ascendancies','nodes','skillOverrides'):
            for r in self.off['records'][area]:
                rid=r['record_id']
                if rid in self.records:self.duplicate.add(rid)
                self.records[rid]=r;self.area[rid]=area;self.pointer[r['pointer']]=rid
                for field,value in [('record_id',rid),('pointer',r['pointer']),('object_key',r['source_key']),*r.get('identifiers',{}).items()]:
                    self.term(rid,area,field,value)
        self.by_internal=defaultdict(set);self.by_skill=defaultdict(set)
        for rid,r in self.records.items():
            area=self.area[rid];raw=r['raw'];p=r['pointer'];m=self.membership[rid]
            if area=='classes':
                for val in (rid,p,raw.get('name'),str(r['source_key'])):self.class_values[str(val).casefold()].add(p)
                m['classes'].add(p);m['evidence'].append(dict(type='class_record',pointer=p))
            elif area=='ascendancies':
                owner=p.split('/ascendancies/')[0];m['classes'].add(owner);m['ascendancies'].add(raw['id'])
                m['evidence'].append(dict(type='nested_ascendancy',pointer=p,owner=owner))
                for val in (rid,p,raw.get('id'),raw.get('name')):
                    if val is not None:self.asc_values[str(val).casefold()].add(raw['id'])
            else:
                if raw.get('id') is not None:self.by_internal[str(raw['id'])].add(rid)
                if 'skill' in raw:self.by_skill[str(raw['skill'])].add(rid)
                if raw.get('ascendancyId') is not None:
                    aid=raw['ascendancyId'];m['ascendancies'].add(aid);self.asc_values[aid.casefold()].add(aid)
                    self.term(rid,area,'ascendancyId',aid)
                    for ap in self.asc_by_id[aid]:m['classes'].add(ap.split('/ascendancies/')[0])
                    m['evidence'].append(dict(type='node_ascendancyId',pointer=p+'/ascendancyId',value=aid,declaration_pointers=self.asc_by_id[aid],status='declared' if self.asc_by_id[aid] else 'undeclared'))
                for i in raw.get('classStartIndex',[]):
                    cp='/classes/'+str(i)
                    if cp in self.classes:m['classes'].add(cp);m['evidence'].append(dict(type='classStartIndex',pointer=p+'/classStartIndex',class_pointer=cp))
        for rel in self.off['relations']:
            if rel['kind']=='override':
                owner=rel['owner_pointer'];ownerid=self.pointer.get(owner);self.owned_pairs[owner].append(rel)
                if ownerid:self.term(ownerid,'official_relations','relation_id',rel['relation_id'])
                for side in ('original','replacement'):
                    for ca in rel[side]['candidates']:
                        rid=self.pointer.get(ca['pointer'])
                        if rid:
                            self.node_pairs[rid].append(dict(side=side,relationship=rel));m=self.membership[rid]
                            cp=owner.split('/ascendancies/')[0];m['classes'].add(cp)
                            aid=self.ascs.get(owner,{}).get('raw',{}).get('id')
                            if aid:m['ascendancies'].add(aid)
                            m['evidence'].append(dict(type='override_owner',owner=owner,class_pointer=cp,ascendancy_id=aid,pair_pointer=rel['pointer'],side=side))
                            self.term(rid,'official_relations','relation_id',rel['relation_id'])
                # 미해결 숫자도 소유 맥락에서 찾는다.
                for side in ('original','replacement'):
                    if ownerid:self.term(ownerid,'override_reference',side,rel[side]['reference_value'])
        for issue in self.off['exceptions']:
            ptr=issue['pointer'];owners=[rid for p,rid in self.pointer.items() if ptr==p or ptr.startswith(p+'/')]
            for rid in owners:self.issues[rid].append(issue)
        self.pages={p['record_id']:p for p in self.ko['pages']};self.parts={};self.pageparts=defaultdict(lambda:defaultdict(list));self.links=defaultdict(list)
        for area in ('expressions','popups','effects','other_effect_blocks','hover_links','language_links','svg_elements'):
            for r in self.ko[area]:
                self.parts[r['record_id']]=r;self.pageparts[r['page_id']][area].append(r)
                self.term(r['page_id'],'poe2db_'+area,'record_id',r['record_id'])
                if area=='popups':
                    for name in r['names']:self.term(r['page_id'],'poe2db_popup_name','name',name['text'].strip())
        self.page_targets=defaultdict(set);self.subject_pages=defaultdict(set);self.rowmap={r['source_row_id']:r for r in self.ko['source_rows']};self.orphan_rows={}
        for l in self.ko['official_links']:
            self.links[l['page_id']].append(l);self.term(l['page_id'],'poe2db_official_link','record_id',l['record_id'])
        for pid,page in self.pages.items():
            self.term(pid,'poe2db_page','record_id',pid);self.term(pid,'poe2db_page','URL',page['source']['request_url'])
            self.term(pid,'poe2db_page','URL_slug',page['source']['request_url'].rsplit('/',1)[-1])
            # 검색 발견은 손상 가능한 상세 연결 성공 여부에 의존하지 않는다.
            # 원문 표의 식별값은 라우팅 후보일 뿐, 검증은 필터 통과 후에만 수행한다.
            try:html=(ROOT/page['provenance']['local_path']).read_bytes().decode('utf-8')
            except (OSError,UnicodeError):html=''.join(x.get('literal','') for x in page['html_parts'])
            for area,ids in page['record_ids'].items():
                for localid in ids:self.term(pid,'poe2db_'+area,'record_id',localid)
            for h in re.findall(r'<h5\b[^>]*>(.*?)</h5>',html,re.S):
                text=Text(h).text().strip()
                if ' Attr ' in text or ' 전직 ' in text:self.term(pid,'poe2db_page_context','heading',text.split(' Attr ')[0].split(' 전직 ')[0])
            for popup in self.pageparts[pid]['popups']:
                if popup['role']=='main_ascendancy_popup':
                    for prop in popup['properties']:
                        for a in prop['links']:self.term(pid,'poe2db_site_context','class_or_ascendancy_label',a['text'])
            for rowid in page['source']['source_row_ids']:
                self.term(pid,'poe2db_source_row','source_row_id',rowid)
                if rowid in self.rowmap:self.term(pid,'poe2db_source_row','korean_title',self.rowmap[rowid]['korean_title'])
            # 저장 필드는 손상 자료의 검색 발견에만 사용한다. 공식 라우팅 근거가 아니다.
            for e in self.pageparts[pid]['expressions']:
                for row in e['rows']:
                    if row['label'] in ('ID','PassiveSkillsHash'):self.term(pid,'poe2db_expression',row['label'],row['value'])
            tables=tables_from_html(html)
            rows=[row for _,rr in tables for row in rr]
            for label,v in rows:
                if label=='ID':self.page_targets[pid].update(self.by_internal[v]);self.term(pid,'poe2db_expression','ID',v)
                if label=='PassiveSkillsHash':self.page_targets[pid].update(self.by_skill[v]);self.term(pid,'poe2db_expression','PassiveSkillsHash',v)
            for rid in self.page_targets[pid]:self.subject_pages[rid].add(pid)
        for rowid,row in self.rowmap.items():
            owners=[pid for pid,p in self.pages.items() if row['detail_url'] in (p['source']['request_url'],p['provenance']['source_url'])]
            if not owners:self.orphan_rows[rowid]=row;owners=[rowid]
            for owner in owners:
                self.term(owner,'poe2db_source_row','source_row_id',rowid);self.term(owner,'poe2db_source_row','korean_title',row['korean_title'])
        self.page_cache={};self.official_cache={};self.source_cache={};self.selection_errors={}
        self.filter_reference=passive.filter_reference(self.pinned,official.rid)

    def source_page(self,pid):
        if pid not in self.source_cache:
            page=self.pages[pid];body=(ROOT/page['provenance']['local_path']).read_bytes()
            html=body.decode('utf-8');dom=AuditHTML(html);tables=tables_from_html(html)
            pre=hashlib.sha256(page['source']['request_url'].encode()).hexdigest()[:16]
            self.source_cache[pid]=(body,html,dom,tables,expected_effects(dom,pre,tables))
        return self.source_cache[pid]

    def term(self,owner,space,field,value):
        if value is None or value=='':return
        text=str(value);entry=dict(space=space,field=field,value=text)
        key=(space,field,text)
        if key not in self.term_keys[owner]:self.terms[owner].append(entry);self.term_keys[owner].add(key)
        self.exact[text.casefold()].add(owner)

    def matches(self,q):
        key=q.strip().casefold()
        owners=set(self.terms) if key=='*' else set(self.exact.get(key,set()))
        source_match=None
        # 삭제된 ID도 원문에 실재할 때만 페이지로 찾는다. 정상 레코드를 복원하지 않는다.
        match=re.fullmatch(r'([0-9a-f]{16}):(effects|other_effect_blocks):(\d+)',key)
        if match and match[1]+':page' in self.pages:
            pid=match[1]+':page'
            try:
                expected=self.source_page(pid)[4]
                if any(r['record_id']==key for r in expected[match[2]]):
                    owners.add(pid);source_match=pid
            except (OSError,UnicodeError):pass
        if not owners:owners={owner for owner,terms in self.terms.items() if any(key in t['value'].casefold() for t in terms)}
        found={}
        for owner in sorted(owners):
            reasons=[dict(t,match='all' if key=='*' else 'exact' if t['value'].casefold()==key else 'substring') for t in self.terms[owner] if key=='*' or key in t['value'].casefold()]
            if owner==source_match:reasons.append(dict(space='poe2db_source_html',field='record_id',value=key,match='exact',basis='원본 HTML 효과 위치; 저장 레코드 존재/정상 여부는 별도 검증'))
            if key=='*':reasons=[dict(space='scope',field='all',value='*',match='all')]
            targets=self.page_targets[owner] if owner in self.pages and self.page_targets[owner] else {owner}
            if owner in self.pages and self.pages[owner]['source'].get('collection_id')=='abyssal_supplement':
                # 저장 연결의 candidate record_id/pointer는 아직 검증되지 않았다.
                # 원문 표와 공식 원본으로 검색/필터 후보를 산출하고, 저장 연결은 뒤에서 대조한다.
                precise=[]
                requested={l['expression_id'] for l in self.links[owner] if key in {str(v).casefold() for v in [l['expression_id'],l['record_id'],*l['ids'],*l['hashes']]}}
                requested.update(e['record_id'] for e in self.pageparts[owner]['expressions'] if key==e['record_id'].casefold() or any(row['label'] in ('ID','PassiveSkillsHash') and str(row['value']).casefold()==key for row in e['rows']))
                try:
                    body,html,_,tables,_=self.source_page(owner);src=self.pages[owner]['source']
                    require(hashlib.sha256(body).hexdigest()==src['sha256'] and len(body)==src['bytes'],'검색 근거 HTML 해시 오류')
                    pre=hashlib.sha256(src['request_url'].encode()).hexdigest()[:16]
                    for pos,rows in tables:
                        eid=pre+':table:'+str(pos)
                        values=[v for k,v in rows if k in ('ID','PassiveSkillsHash')]+[eid,eid+':official']
                        if eid in requested or key in {str(v).casefold() for v in values}:
                            require(any(k in ('ID','PassiveSkillsHash') and v for k,v in rows),'원문 표의 비어 있지 않은 ID/hash 근거 부재')
                            candidates=independent_links(rows,self.pinned)[4]
                            precise.append((eid,candidates))
                    missing=requested-{eid for eid,_ in precise}
                    if missing:
                        raw_positions={m.start() for m in re.finditer(r'<table\b[^>]*>.*?</table\s*>',html,re.S|re.I)}
                        absent=[eid for eid in sorted(missing) if int(eid.rsplit(':',1)[1]) not in raw_positions]
                        raise ValueError('원문 표 위치 확인 불가: '+', '.join(absent) if absent else '원문 표 ID/PassiveSkillsHash 식별 라벨 부재')
                    if precise:targets={official.rid(m[0]) for _,cs in precise for m in cs} or {owner}
                except (ValueError,OSError,UnicodeError) as exc:
                    # 소속도 알 수 없으므로 저장 필드로 필터 통과/제외를 결정하지 않는다.
                    targets={owner}
                    self.selection_errors[owner]=dict(record_id=owner,status='link_validation_failed',reason=str(exc),
                        search_expression_ids=sorted(requested),filter_scope='unconfirmed',
                        filter_reason='원문 식별 근거 확인 실패로 공식 대상·소속 필터 판정 불가',query=q)
                reasons=[dict(r,relation_scope='명시 식별 표 후보' if precise else '페이지 후보; 개별 효과 귀속 미확정',
                    **({'source_expression_ids':[eid for eid,_ in precise],
                        'selection_basis':'저장 HTML ID/hash와 공식 원본 비교; 저장 연결 후보는 별도 검증'} if precise else {})) for r in reasons]
            for target in targets:
                found.setdefault(target,[]).extend(dict(r,matched_owner=owner) for r in reasons)
        return found

    def validate_official(self,rid):
        if rid in self.official_cache:return self.official_cache[rid]
        try:
            r=self.records[rid];value=self.pinned
            for key in r['pointer'].split('/')[1:]:value=value[int(key)] if isinstance(value,list) else value[key]
            require(rid not in self.duplicate and rid==official.rid(r['pointer']),'공식 레코드 ID 중복/불일치')
            require(r['raw']==value,'공식 원문 연결 불일치')
            for item in self.node_pairs[rid]+[dict(relationship=x) for x in self.owned_pairs[r['pointer']]]:
                rel=item['relationship'];pair=self.pinned
                require(rel['owner_pointer']==rel['pointer'].rsplit('/overridePairs/',1)[0] and rel['owner_record_id']==official.rid(rel['owner_pointer']),'override 소유자 근거 오류')
                for key in rel['pointer'].split('/')[1:]:pair=pair[int(key)] if isinstance(pair,list) else pair[key]
                require(str(rel['original']['reference_value'])==rel['pointer'].rsplit('/',1)[1] and rel['replacement']['reference_value']==pair,'override 원문 근거 오류')
                for side in ('original','replacement'):
                    v=str(rel[side]['reference_value']);expected=['/'+a+'/'+v for a in ('nodes','skillOverrides') if v in self.pinned[a]]
                    require([x['pointer'] for x in rel[side]['candidates']]==expected,'override 대상 영역 오류')
                    require(rel[side]['status']==('resolved_reference' if len(expected)==1 else 'unresolved_reference' if not expected else 'multiple_candidates'),'override 해석 상태 오류')
            answer=[]
        except (ValueError,KeyError,IndexError,TypeError) as e:answer=[dict(record_id=rid,status='link_validation_failed',reason=str(e))]
        self.official_cache[rid]=answer;return answer

    def validate_page(self,pid):
        if pid in self.page_cache:return self.page_cache[pid]
        try:
            page=self.pages[pid];src=page['source'];url=src['request_url'];pre=hashlib.sha256(url.encode()).hexdigest()[:16]
            require(pid==pre+':page','페이지 ID/URL 오류')
            rows=[r['source_row_id'] for r in self.ko['source_rows'] if r['detail_url']==url]
            require(rows==src['source_row_ids'],'출처 행 연결 오류')
            body,html,dom,tables,effects=self.source_page(pid)
            require(hashlib.sha256(body).hexdigest()==src['sha256'] and len(body)==src['bytes'],'저장 HTML 해시 오류')
            parts=self.pageparts[pid]
            check_effects(page,parts,effects)
            require(len(tables)==len(parts['expressions'])==len(self.links[pid]),'속성 표/연결 누락')
            actualpops=dom.select('newItemPopup');main=[p for p in actualpops if 'ascendancyPassivePopup' in p['attrs'].get('class','').split()]
            require(len(actualpops)==len(parts['popups']),'팝업 누락')
            source_nodes={(x['start'],x['end']):x for x in dom.rows}
            for area in ('expressions','popups','effects','other_effect_blocks'):
                for r in parts[area]:
                    raw=r['raw'];require(r['page_id']==pid and r['source']['source_url']==url,'상세 출처 URL 오류')
                    require(html[raw['character_start']:raw['character_end']]==raw['html'],'상세 원문 위치 오류')
                    node=source_nodes.get((raw['character_start'],raw['character_end']))
                    require(node is not None and node['text']==raw['text'],'상세 원문 텍스트 오류')
            mids=[pre+':popup:'+str(p['start']) for p in main];eids=[pre+':table:'+str(pos) for pos,rs in tables]
            for p in parts['popups']:
                ismain='ascendancyPassivePopup' in p['raw']['attrs'].get('class','').split()
                require((p['role']=='main_ascendancy_popup')==ismain and p['expression_ids']==(eids if ismain else []),'본/추가 팝업 혼입')
            for r in parts['effects']+parts['other_effect_blocks']:
                raw=r['raw'];owners=[p for p in parts['popups'] if p['raw']['character_start']<=raw['character_start'] and raw['character_end']<=p['raw']['character_end']]
                own=min(owners,key=lambda p:p['raw']['character_end']-p['raw']['character_start']) if owners else None
                require(r['popup_record_id']==(own['record_id'] if own else None),'효과 소유 팝업 오류')
                ctx=own['role'] if own else 'page_context';require(r['context']==ctx and r['expression_ids']==(eids if ctx=='main_ascendancy_popup' else []),'본/추가 효과 혼입')
            for (pos,rows),e,l in zip(tables,parts['expressions'],self.links[pid]):
                require(e['record_id']==e['expression_id']==l['expression_id']==pre+':table:'+str(pos),'표현 ID 연결 오류')
                require(e['main_popup_ids']==mids and [(r['label'],r['value']) for r in e['rows']]==rows,'표/본 팝업 근거 오류')
                require(e['poe2db_ids']==[v for k,v in rows if k=='ID'] and e['passive_skills_hashes']==[v for k,v in rows if k=='PassiveSkillsHash'],'식별 필드 사본 오류')
                ids,hashes,status,space,cs=independent_links(rows,self.pinned)
                require(l['ids']==ids and l['hashes']==hashes and l['status']==MAP.get(status,status) and l['candidate_space']==space,'공식 연결 상태 오류')
                got=[(m['pointer'],m['id_match'],m['hash_match'],m['internal_id'],m['skill'],str(m['object_key']),m['name']) for m in l['candidates']]
                require(got==cs,'공식 연결 후보 오류')
                require(all(m['record_id']==official.rid(m['pointer']) and m['area']==m['pointer'].split('/')[1] and m['key_string_also_matches']==(str(m['object_key']) in hashes) for m in l['candidates']),'공식 식별 공간/객체 key 근거 오류')
                require(l['effect_equivalence']==l['version_equivalence']=='unconfirmed' and l['in_game_verification']=='unverified','미확정 상태 소실')
            answer=[]
        except EffectIntegrityError as e:answer=[dict(record_id=pid,status='link_validation_failed',reason=str(e),effect_integrity=e.issues)]
        except (ValueError,KeyError,TypeError,IndexError,OSError) as e:answer=[dict(record_id=pid,status='link_validation_failed',reason=str(e))]
        self.page_cache[pid]=answer;return answer

    def detail(self,pid,extra):
        p=self.pages[pid];parts=self.pageparts[pid]
        normalized_path=str(ROOT/p['provenance']['normalized_path']) if p['provenance'].get('normalized_path') else str(KO)
        compact=lambda r:{k:v for k,v in r.items() if k not in ('source',)}
        detail=dict(page_id=pid,source=p['source'],provenance=p['provenance'],structure_status=p['structure_status'],identifier_status=p['identifier_status'],
            official_links=self.links[pid],expressions=parts['expressions'],
            main_popups=[compact(r) for r in parts['popups'] if r['role']=='main_ascendancy_popup'],
            main_effects=[compact(r) for r in parts['effects'] if r['context']=='main_ascendancy_popup'],
            additional_popups=bounded([compact(r) for r in parts['popups'] if r['role']=='embedded_additional_popup'],extra,normalized_path),
            additional_effects=bounded([compact(r) for r in parts['effects']+parts['other_effect_blocks'] if r['context']=='embedded_additional_popup'],extra,normalized_path),
            page_context=bounded([compact(r) for r in parts['effects']+parts['other_effect_blocks'] if r['context']=='page_context'],extra,normalized_path),
            language_links=parts['language_links'],english_candidates=[x for x in self.ko['scopes']['english_candidates'] if x['source_page_id']==pid],
            followups=[x for x in self.ko['followups'] if x['page_id']==pid])
        if p['source'].get('collection_id')=='abyssal_supplement':
            # 현재 입력의 표/본 팝업 수로 판정한다. 저장된 요약 상태만 신뢰하지 않는다.
            binding='same_page_unique_ascendancy_class' if len(parts['expressions'])==1 and len(detail['main_popups'])==1 else 'page_candidates_unconfirmed'
            detail['expression_popup_binding']=binding
            detail['interpretation_note']='별도 수집 시점의 페이지 원문. 식별 표 일치는 효과/버전 동일성이나 개별 팝업 귀속 확정이 아님. passivePopup 등은 별도 원문 영역에 유지.'
            if binding=='page_candidates_unconfirmed':
                detail['unbound_main_effects']=bounded(detail['main_effects'],extra,normalized_path)
                detail['main_effects']=[]
        return detail

    def result(self,rid,reasons,extra,validpages):
        if rid in self.pages:return dict(record_id=rid,kind='poe2db_page_context',match_evidence=reasons,official=None,poe2db=[self.detail(rid,extra)],membership=dict(classes=[],ascendancies=[],evidence=[]))
        r=self.records[rid];area=self.area[rid];m=self.membership[rid]
        children=[dict(record_id=a['record_id'],pointer=p,raw=a['raw']) for p,a in self.ascs.items() if p.startswith(r['pointer']+'/ascendancies/')]
        members=[]
        if area=='ascendancies':
            members=[dict(record_id=k,pointer=v['pointer'],area=self.area[k],name=v['raw'].get('name'),id=v['raw'].get('id'),skill=v['raw'].get('skill'),evidence=self.membership[k]['evidence']) for k,v in self.records.items() if self.area[k] in ('nodes','skillOverrides') and r['raw']['id'] in self.membership[k]['ascendancies']]
        return dict(record_id=rid,kind=area,match_evidence=reasons,
            official=dict(record=r,source=self.off['source'],nested_ascendancies=children,members=members,
                          owned_override_pairs=self.owned_pairs[r['pointer']],referencing_override_pairs=self.node_pairs[rid],exceptions=self.issues[rid]),
            membership=dict(classes=sorted(m['classes']),ascendancies=sorted(m['ascendancies']),evidence=m['evidence']),
            poe2db=[self.detail(pid,extra) for pid in sorted(validpages)],poe2db_availability='available' if validpages else 'not_observed_for_official_record')

    def search(self,q,kind='all',class_filter=None,asc_filter=None,limit=30,extra=3,search_mode='identity',scope=None,flags=None):
        # 검색과 검증이 동일한 현재 입력을 사용한다. 캐시만 비워서는 부족하다.
        self.rebuild_indexes()
        result=dict(status='not_found',notice=NOTICE,query=q,filters=dict(kind=kind,character_class=class_filter,ascendancy=asc_filter),results=[],diagnostics=[],total=0,shown=0,omitted=0,corpus_counts={a:len(self.off['records'][a]) for a in ('classes','ascendancies','nodes','skillOverrides')})
        reference=self.filter_reference
        cf=reference['class_values'].get(str(class_filter).casefold()) if class_filter is not None else None
        af=reference['asc_values'].get(str(asc_filter).casefold()) if asc_filter is not None else None
        flags=flags or []
        enhanced=search_mode!='identity' or scope is not None or bool(flags)
        if enhanced:result['passive_options']=dict(search_mode=search_mode,scope=scope or 'all',flags=flags,notice='stats는 공식 표시 문구이며 한국어 효과 대응 확정이 아닙니다.')
        if kind not in ('all','classes','ascendancies','passives') or (class_filter is not None and not cf) or (asc_filter is not None and not af) or search_mode not in ('identity','stats') or (scope is not None and scope not in passive.SCOPES) or any(f not in passive.FLAGS for f in flags):result['status']='invalid_filter';return result
        matches,stats_errors=passive.collect(self,q) if search_mode=='stats' else (self.matches(q),{})
        eligible=[];filter_errors={}
        for rid,reasons in sorted(matches.items()):
            if rid in self.selection_errors:
                eligible.append((rid,reasons));continue
            area=self.area.get(rid,'poe2db_page_context');m=self.membership[rid]
            if rid in self.records:
                trusted=reference['records'].get(rid)
                if trusted is None:
                    filter_errors[rid]=dict(record_id=rid,status='link_validation_failed',reason='고정 공식 원문에서 필터 근거 확인 불가',filter_scope='unconfirmed')
                    eligible.append((rid,reasons));continue
                area=trusted['area'];m=trusted['membership']
            if enhanced:
                if area not in ('nodes','skillOverrides'):continue
                desc=passive.describe(trusted['record'],reference['declared'])
                if scope not in (None,'all') and desc['scope']!=scope:continue
                if any(trusted['record']['raw'].get(f) is not True for f in flags):continue
            if kind!='all' and not (area==kind or kind=='passives' and area in ('nodes','skillOverrides','poe2db_page_context')):continue
            if cf and not (m['classes']&cf):continue
            if af and not (m['ascendancies']&af):continue
            eligible.append((rid,reasons))
        errors=[];valid=[]
        for rid,reasons in eligible:
            if rid in filter_errors:
                errors.append(filter_errors[rid]);continue
            if rid in stats_errors:
                errors.append(stats_errors[rid]);continue
            if rid in self.selection_errors:
                errors.append(self.selection_errors[rid]);continue
            if rid in self.orphan_rows:
                errors.append(dict(record_id=rid,status='link_validation_failed',reason='출처 행은 존재하지만 페이지 소유 연결 부재'));continue
            ownerrors=self.validate_official(rid) if rid in self.records else []
            origin_pages={e['matched_owner'] for e in reasons if e.get('matched_owner') in self.pages}
            pids=(set(self.subject_pages[rid]) if rid in self.records else {rid})|origin_pages;good=[]
            for pid in sorted(pids):
                issues=self.validate_page(pid)
                if issues:
                    expressions=sorted({eid for e in reasons if e.get('matched_owner')==pid for eid in e.get('source_expression_ids',[])})
                    errors.extend([dict(issue,search_expression_ids=expressions) for issue in issues] if expressions else issues)
                else:good.append(pid)
            errors.extend(ownerrors)
            if not ownerrors and (rid in self.records or good):valid.append((rid,reasons,good))
        result['diagnostics']=list({json.dumps(e,sort_keys=True):e for e in errors}.values())
        result['total']=len(valid);result['shown']=min(limit,len(valid));result['omitted']=max(0,len(valid)-limit)
        result['matched_before_filters']=len(matches);result['eligible_before_validation']=len(eligible)
        result['status']='linked_with_errors' if valid and errors else 'linked' if valid else 'link_validation_failed' if errors else 'filtered_out' if matches else 'not_found'
        for rid,reasons,good in valid[:limit]:
            row=self.result(rid,reasons,extra,good)
            if enhanced:row['passive_classification']=passive.describe(self.records[rid],reference['declared'])
            matched_ids={e['value'] for e in reasons if e['match']=='exact' and e['field'] in ('record_id','source_row_id')}
            row['matched_local_records']=[self.parts[x] for x in sorted(matched_ids) if x in self.parts and self.parts[x]['page_id'] in good]
            row['matched_source_rows']=[self.rowmap[x] for x in sorted(matched_ids) if x in self.rowmap]
            origin_pages={e['matched_owner'] for e in reasons if e.get('matched_owner') in self.pages}
            if any(pid not in good for pid in set(self.subject_pages[rid])|origin_pages):row['poe2db_availability']='link_validation_failed'
            result['results'].append(row)
        return result

def markdown(result):
    lines=['# Character System 저장 자료 조회','',NOTICE,'',LABELS[result['status']],
           f"전체 {result['total']} · 표시 {result['shown']} · 생략 {result['omitted']}",'']
    if result['diagnostics']:lines+=['## 연결 오류(표시 제한과 무관)',block(result['diagnostics'])]
    if 'passive_options' in result:lines+=['공식 패시브 검색·필터:',block(result['passive_options'])]
    for r in result['results']:
        lines+=['## '+esc(r['record_id']),'검색 일치 근거:',block(r['match_evidence']), '확인된 소속 근거:',block(r['membership'])]
        if 'passive_classification' in r:lines+=['원문 종류·조회 분류·stats 상태:',block(r['passive_classification'])]
        if r.get('matched_local_records') or r.get('matched_source_rows'):lines+=['정확한 로컬 ID로 일치한 원문(추가 자료 표시 제한과 별도):',block(dict(records=r['matched_local_records'],source_rows=r['matched_source_rows']))]
        if r['official']:
            o=r['official'];raw=o['record']['raw']
            name='원문 필드 미기재' if 'name' not in raw else '원문 null' if raw['name'] is None else '원문 빈 문자열' if raw['name']=='' else raw['name']
            lines+=['### 공식 원문',f"이름: {esc(name)}",block(o)]
        for p in r['poe2db']:
            if 'expression_popup_binding' in p:
                lines+=['보강 자료의 표현·효과 연결 상태:',block(dict(expression_popup_binding=p['expression_popup_binding'],interpretation_note=p['interpretation_note'],provenance=p['provenance']))]
            lines+=['### PoE2DB 한국어 상세',block(dict(page_id=p['page_id'],source=p['source'],structure_status=p['structure_status'],identifier_status=p['identifier_status'],official_links=p['official_links'])),
                    '본 전직 팝업:',block(p['main_popups']),'본 전직 효과:']
            lines += ['- '+esc(e['raw']['text'])+' · '+esc(e['record_id']) for e in p['main_effects']]
            for key,label in [('additional_popups','추가 팝업'),('additional_effects','추가 팝업 효과'),('page_context','페이지 맥락')]:
                b=p[key];lines += [f"{label}: 전체 {b['total']} · 표시 {b['shown']} · 생략 {b['omitted']}",block(b)]
            if 'unbound_main_effects' in p:
                b=p['unbound_main_effects'];lines+= [f"페이지 본 팝업 효과 후보(표현별 연결 미확정): 전체 {b['total']} · 표시 {b['shown']} · 생략 {b['omitted']}",block(b)]
            lines+=['언어·후속 확인:',block(dict(language_links=p['language_links'],english_candidates=p['english_candidates'],followups=p['followups']))]
        if not r['poe2db']:lines.append('한국어 상세: '+r.get('poe2db_availability','not_observed')+' (기능 부재나 값 0을 뜻하지 않음)')
    return '\n\n'.join(lines)+'\n'

@lru_cache(maxsize=1)
def store():return Store()

def query(q,kind='all',class_filter=None,asc_filter=None,limit=30,extra=3,json_output=False,search_mode='identity',scope=None,flags=None):
    r=store().search(q,kind,class_filter,asc_filter,limit,extra,search_mode,scope,flags)
    return json.dumps(r,ensure_ascii=False,indent=2) if json_output else markdown(r)
