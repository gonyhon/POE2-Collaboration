"""공식 원문 nodes 한 레코드의 out/in/edges 1단계 조회. 게임 경로 해석 없음."""
import collections
import json
from korean_passive_materials import ROOT, load, digest
from korean_passive_reference import snapshot_path, escape

NOTICE = ('공식 commit_labeled_0.5.5와 한국어 version_unconfirmed를 분리합니다. '
          '원문 방향은 게임 이동·배분 방향이 아닙니다. 식별 대응은 문장별 효과·버전 동일성 인증이 아닙니다. '
          '빈 stats는 효과 없음이 아닙니다. baseline 0.5 보충·override 적용·경로/포인트 계산·인게임 검증 없음.')

def stats_state(raw):
    if 'stats' not in raw:return 'absent'
    if raw['stats'] is None:return 'null'
    if raw['stats']==[]:return 'empty_array'
    if isinstance(raw['stats'],list) and all(isinstance(s,str) for s in raw['stats']):return 'display_strings'
    return 'unsupported_structure'

class Neighbors:
    def __init__(self,snapshot='20260918'):
        self.normalized=load(ROOT/'derived/character_system/normalized.json')
        self.source=self.normalized['source']
        blob=(ROOT/self.source['local_path']).read_bytes()
        if digest(blob)!=self.source['sha256']:raise ValueError('공식 고정 원문 해시 불일치')
        self.original=json.loads(blob)
        self.nodes=self.original['nodes'];self.edges=self.original['edges']
        self.ko=load(snapshot_path(snapshot)/'records.json')
        kb=(ROOT/self.ko['source']['path']).read_bytes()
        if digest(kb)!=self.ko['source']['sha256']:raise ValueError('한국어 저장 원문 해시 불일치')
        self.kindex=collections.defaultdict(list)
        for row in self.ko['records']:
            for c in row['official_candidates']:
                if c['space']=='nodes':self.kindex[c['record_id']].append((row,c))

    def record(self,key):
        raw=self.nodes[key];pointer='/nodes/'+key;rid=self.source['commit']+':'+pointer
        ko=[];diagnostics=[]
        for row,c in self.kindex.get(rid,[]):
            # 기존 대응을 재사용하되 조회 대상의 명시 식별값과 근거가 실제 맞는지 확인.
            valid=bool(c['evidence']) and c['pointer']==pointer
            for ev in c['evidence']:
                f=ev['source_field'];of=ev['official_field']
                valid=valid and f in ('id','skill') and of==f and raw.get(of) is not None and row['raw'].get(f) is not None and str(raw[of])==str(row['raw'][f])==str(ev['source_value'])
            if not valid:
                diagnostics.append({'kind':'korean_identifier_evidence_mismatch','source_row_id':row['source_row_id'],'candidate':c});continue
            ko.append({'source_row_id':row['source_row_id'],'pointer':row['pointer'],'name':row['name'],
                'effects':row['effects'],'stats_state':row['stats_state'],'effect_attribution':row['effect_attribution'],
                'placeholder_observed':row['placeholder_observed'],'official_match_status':row['official_match_status'],
                'matched_candidate':c,'all_official_candidates':row['official_candidates']})
        state='multiple_candidates' if len(ko)>1 or any(len(r['all_official_candidates'])>1 for r in ko) else 'identifier_candidate' if ko else 'no_identifier_candidate'
        return {'official':{'record_id':rid,'pointer':pointer,'space':'nodes','source_key':key,'raw':raw,'stats_state':stats_state(raw)},
                'korean':{'status':state,'total':len(ko),'candidates':ko,'diagnostics':diagnostics},
                'context_exceptions':[e for e in self.normalized['exceptions'] if e['pointer'].startswith(pointer+'/')]}

    def query(self,selector,limit=30):
        prefix=self.source['commit']+':'
        pointer=selector[len(prefix):] if selector.startswith(prefix) else selector
        result={'status':'invalid_selector','notice':NOTICE,'query':selector,'official_source':self.source,
                'korean_source':self.ko['source'],'korean_snapshot':self.ko['snapshot'],
                'node':None,'neighbors':[],'relations':[],'diagnostics':[],
                'counts':{'total_targets':0,'shown_targets':0,'omitted_targets':0,'source_reference_occurrences':0}}
        if not pointer.startswith('/nodes/') or len(pointer.split('/'))!=3:
            result['diagnostics']=[{'kind':'exact_nodes_pointer_required','message':'/nodes/<원문 key> 또는 해당 고정 commit의 record_id를 지정하세요. 이름·id·skill·skillOverrides를 암묵 변환하지 않습니다.'}];return result
        key=pointer[len('/nodes/'):]
        if key not in self.nodes:result['status']='not_found';return result
        raw=self.nodes[key];result['node']=self.record(key);evidence=[];targets=collections.OrderedDict();issues=[]
        def add(target,item):
            item['occurrence_id']=len(evidence);item['target_key']=target
            item['target_space']='nodes';item['self_loop']=target==key
            item['status']='resolved_reference' if target in self.nodes else 'unresolved_reference'
            evidence.append(item);targets.setdefault(target,[]).append(item['occurrence_id'])
            if item['status']=='unresolved_reference':issues.append({'kind':'unresolved_reference','pointer':item['pointer'],'reference':item.get('reference_value'),'target_key':target})
        for field,opposite in (('out','in'),('in','out')):
            values=raw.get(field,[])
            if not isinstance(values,list):
                issues.append({'kind':'unsupported_relation_structure','pointer':pointer+'/'+field,'raw':values});continue
            for i,val in enumerate(values):
                target=str(val);target_raw=self.nodes.get(target,{})
                reciprocal=[f'/nodes/{target}/{opposite}/{j}' for j,v in enumerate(target_raw.get(opposite,[])) if str(v)==key]
                item={'kind':field,'pointer':f'{pointer}/{field}/{i}','reference_value':val,
                      'from_key':key if field=='out' else target,'to_key':target if field=='out' else key,
                      'reciprocal_pointers':reciprocal,'reciprocity':'present' if reciprocal else 'absent' if target in self.nodes else 'unresolved_target'}
                add(target,item)
                if item['reciprocity']=='absent':issues.append({'kind':'asymmetric_out_in','pointer':item['pointer'],'expected_reciprocal_field':f'/nodes/{target}/{opposite}','source_exception_not_repaired':True})
        values=raw.get('edges',[])
        if not isinstance(values,list):
            issues.append({'kind':'unsupported_relation_structure','pointer':pointer+'/edges','raw':values});values=[]
        for i,index in enumerate(values):
            loc=f'{pointer}/edges/{i}';item={'kind':'edges','pointer':loc,'reference_value':index}
            if type(index) is not int or not 0<=index<len(self.edges):
                item.update(occurrence_id=len(evidence),status='unresolved_edge_index');evidence.append(item);issues.append(dict(item));continue
            edge=self.edges[index];a=str(edge.get('from'));b=str(edge.get('to'))
            item.update(edge_pointer=f'/edges/{index}',edge_raw=edge,from_key=a,to_key=b,
                        from_pointer=f'/edges/{index}/from',to_pointer=f'/edges/{index}/to',
                        duplicate_index_positions=[f'{pointer}/edges/{j}' for j,v in enumerate(values) if v==index])
            if key not in (a,b):
                item.update(occurrence_id=len(evidence),status='edge_owner_not_endpoint');evidence.append(item);issues.append(dict(item));continue
            item['owner_endpoint']='both' if a==b==key else 'from' if a==key else 'to'
            target=b if a==key else a
            item['out_pointer_observed']=[f'/nodes/{a}/out/{j}' for j,v in enumerate(self.nodes.get(a,{}).get('out',[])) if str(v)==b]
            item['in_pointer_observed']=[f'/nodes/{b}/in/{j}' for j,v in enumerate(self.nodes.get(b,{}).get('in',[])) if str(v)==a]
            add(target,item)
            if not item['out_pointer_observed'] or not item['in_pointer_observed']:
                issues.append({'kind':'edge_out_in_representation_gap','pointer':loc,'edge_pointer':item['edge_pointer'],'out_pointers':item['out_pointer_observed'],'in_pointers':item['in_pointer_observed']})
        # 모든 대상 상태를 만든 뒤 표시만 제한: 원문 근거/진단은 생략하지 않는다.
        all_targets=[]
        for target,refs in targets.items():
            record=self.record(target) if target in self.nodes else None
            all_targets.append({'target_key':target,'status':'resolved_reference' if record else 'unresolved_reference','relation_occurrences':refs,'record':record})
            if record:issues.extend(record['korean']['diagnostics'])
        issues.extend(result['node']['korean']['diagnostics'])
        result.update(status='found_with_observations' if issues else 'found',neighbors=all_targets[:limit],relations=evidence,diagnostics=issues)
        result['counts']={'total_targets':len(all_targets),'shown_targets':len(all_targets[:limit]),'omitted_targets':max(0,len(all_targets)-limit),'source_reference_occurrences':len(evidence)}
        result['source_field_states']={f:'absent' if f not in raw else 'null' if raw[f] is None else 'empty_array' if raw[f]==[] else 'present' for f in ('out','in','edges')}
        return result

def markdown(data):
    s=data['official_source'];k=data['korean_source'];lines=['# 공식 패시브 원문 1단계 연결',f"상태: {data['status']}",data['notice'],
        f"공식: {s['commit']} · {s['version_status']} · {s['manifest']['request_url']}",f"공식 원문: {s['local_path']} · 수집 {s['manifest']['collected_at']}",
        f"한국어: snapshot {data['korean_snapshot']} · {k['version_status']} · {k['request_url']} · 수집 {k['collected_at_utc']}",f"한국어 원문: {k['path']}",
        f"연결 대상 전체 {data['counts']['total_targets']} · 표시 {data['counts']['shown_targets']} · 생략 {data['counts']['omitted_targets']} · 원문 참조 발생 {data['counts']['source_reference_occurrences']}회", '']
    def show(record,label):
        o=record['official'];r=o['raw'];lines.extend(['## '+label+' — '+escape(r.get('name') if r.get('name') is not None else '원문 이름 미기재'),
            '- 공식 record_id: '+escape(o['record_id']),'- 공식 pointer: '+escape(o['pointer']),
            '- 원문 key / 내부 id / skill: '+escape(json.dumps([o['source_key'],r.get('id'),r.get('skill')],ensure_ascii=False)),
            '- 공식 stats 상태: '+o['stats_state']])
        if o['stats_state']=='display_strings':lines.extend('- 공식 stats['+str(i)+']: '+escape(v) for i,v in enumerate(r['stats']))
        elif o['stats_state']=='unsupported_structure':lines.append('- 공식 stats 미해석 원문: '+escape(json.dumps(r['stats'],ensure_ascii=False)))
        lines.append('- 한국어 대응: '+record['korean']['status'])
        for c in record['korean']['candidates']:
            lines.extend(['- 한국어 후보: '+escape(c['name'])+' · '+escape(c['source_row_id'])+' · '+escape(c['pointer']),
                '  - stats 상태: '+c['stats_state']+' · 귀속: '+c['effect_attribution'],
                '  - 식별 근거: '+escape(json.dumps(c['matched_candidate']['evidence'],ensure_ascii=False))])
            lines.extend('  - 한국어 stats['+str(e['index'])+'] 원문: '+escape(e['raw']) for e in c['effects'])
            if len(c['all_official_candidates'])>1:lines.append('  - 복수 공식 후보: '+escape(json.dumps(c['all_official_candidates'],ensure_ascii=False)))
        if record['context_exceptions']:lines.append('- 별도 원문 맥락 예외(인접 대상이 아님): '+escape(json.dumps(record['context_exceptions'],ensure_ascii=False)))
    if data['node']:show(data['node'],'지정 노드')
    for target in data['neighbors']:
        if target['record']:show(target['record'],'연결 대상')
        else:lines.append('## 미해결 nodes 참조: '+escape(target['target_key']))
        lines.append('- 관계 발생 번호: '+str(target['relation_occurrences']))
    lines.extend(['','## 원문 관계 근거 — 표시 제한과 무관하게 전체 보존'])
    for ev in data['relations']:lines.append('- '+escape(json.dumps(ev,ensure_ascii=False)))
    lines.extend(['','## 관측·미해결 진단'])
    lines.extend('- '+escape(json.dumps(d,ensure_ascii=False)) for d in data['diagnostics'])
    return '\n'.join(lines)

def query(selector,limit=30,json_output=False,snapshot='20260918'):
    data=Neighbors(snapshot).query(selector,limit)
    return json.dumps(data,ensure_ascii=False,indent=2) if json_output else markdown(data)
