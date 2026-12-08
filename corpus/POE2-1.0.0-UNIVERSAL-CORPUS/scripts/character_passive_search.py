"""공식 표시 문자열 검색과 원문 구조 분류. 번역/효과 해석 없음."""
FLAGS=('isNotable','isKeystone','isJewelSocket')
SCOPES=('all','general','ascendancy','root','override')

def field(raw,key):
    if key not in raw:return dict(state='absent')
    v=raw[key]
    return dict(state='null' if v is None else 'present',value=v)

def describe(record,declared):
    raw=record['raw'];area=record['pointer'].split('/')[1]
    scope='override' if area=='skillOverrides' else 'root' if record['source_key']=='root' else 'ascendancy' if 'ascendancyId' in raw else 'general'
    stats=field(raw,'stats');v=raw.get('stats')
    if 'stats' in raw and v is not None:
        stats['state']='empty_array' if v==[] else 'string_array' if type(v) is list and all(type(x) is str for x in v) else 'unsupported_structure'
    flags={k:field(raw,k) for k in FLAGS}
    for value in flags.values():
        if value['state']=='present' and type(value['value']) is not bool:value['state']='unsupported_structure'
    aid=field(raw,'ascendancyId')
    pointers=list(declared.get(raw['ascendancyId'],[])) if type(raw.get('ascendancyId')) is str else []
    aid['declaration']='declared' if pointers else 'undeclared' if 'ascendancyId' in raw else 'not_present'
    aid['declaration_pointers']=pointers
    return dict(scope=scope,scope_basis=record['pointer'] if scope in ('root','override') else record['pointer']+'/ascendancyId (존재 여부)',
                flags=flags,ascendancy=aid,stats=stats,notice='원문 구조 분류이며 게임 배분 가능성·override 적용 결과가 아닙니다.')

def filter_reference(data,rid):
    """고정 원문의 선언/소속/override 소유를 필터 근거로 읽는다. 적용은 하지 않는다."""
    refs={};declared={};class_values={};asc_values={};owners=[]
    def alias(mapping,value,target):
        if value is not None:mapping.setdefault(str(value).casefold(),set()).add(target)
    def record(area,key,p,raw,classes=(),ascs=()):
        refs[rid(p)]=dict(area=area,record=dict(pointer=p,source_key=key,raw=raw),membership=dict(classes=set(classes),ascendancies=set(ascs)))
    for i,c in enumerate(data['classes']):
        cp='/classes/'+str(i);record('classes',i,cp,c,[cp]);owners.append((cp,None,c))
        for value in (rid(cp),cp,c.get('name'),str(i)):alias(class_values,value,cp)
        for j,a in enumerate(c.get('ascendancies',[])):
            ap=cp+'/ascendancies/'+str(j);aid=a['id'];declared.setdefault(aid,[]).append(ap)
            record('ascendancies',j,ap,a,[cp],[aid]);owners.append((cp,aid,a))
            for value in (rid(ap),ap,a.get('name'),aid):alias(asc_values,value,aid)
    for area in ('nodes','skillOverrides'):
        for key,raw in data[area].items():
            cp=[];asc=[];aid=raw.get('ascendancyId')
            if aid is not None:
                asc.append(aid);alias(asc_values,aid,aid)
                cp.extend(p.split('/ascendancies/')[0] for p in declared.get(aid,[]))
            cp.extend('/classes/'+str(i) for i in raw.get('classStartIndex',[]) if type(i) is int and 0<=i<len(data['classes']))
            record(area,key,'/'+area+'/'+key,raw,cp,asc)
    for cp,aid,owner in owners:
        for old,new in (owner.get('overridePairs') or {}).items():
            for value in (old,new):
                for area in ('nodes','skillOverrides'):
                    ref=refs.get(rid('/'+area+'/'+str(value)))
                    if ref:
                        ref['membership']['classes'].add(cp)
                        if aid is not None:ref['membership']['ascendancies'].add(aid)
    return dict(records=refs,declared=declared,class_values=class_values,asc_values=asc_values)

def collect(store,q):
    found={};issues={};key=q.strip().casefold()
    for rid,r in store.records.items():
        area=store.area[rid]
        if area not in ('nodes','skillOverrides'):continue
        raw=r['raw'];pinned=store.pinned.get(area,{}).get(str(r['source_key']),{})
        stats=raw.get('stats');reason=None
        if ('stats' in raw)!=('stats' in pinned) or stats!=pinned.get('stats'):reason='현재 stats 입력과 고정 공식 원문 불일치'
        elif stats is not None and (type(stats) is not list or any(type(x) is not str for x in stats)):reason='stats 추출/해석 미지원 구조'
        if reason:
            issues[rid]=dict(record_id=rid,status='link_validation_failed',reason=reason,pointer=r['pointer']+'/stats',stats_state=field(raw,'stats'))
            found[rid]=[];continue
        if type(stats) is not list:continue
        evidence=[]
        for i,text in enumerate(stats):
            if key=='*' or (key and key in text.casefold()):
                evidence.append(dict(space=area,record_id=rid,pointer=r['pointer']+'/stats/'+str(i),field='stats',array_index=i,value=text,
                    match='all' if key=='*' else 'exact' if key==text.casefold() else 'substring',normalization='query.strip + Unicode casefold; 원문은 유지',matched_owner=rid))
        if evidence:found[rid]=evidence
    return found,issues
