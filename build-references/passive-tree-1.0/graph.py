import json,re,collections,heapq,os
d=json.load(open(os.environ.get('TREEDATA','data-1.0.0-preview.json')))  # 12/24: TREEDATA=data-1.0.1-pob.json 이면 1.0.1 실서버 트리
N=d['nodes']
clean=lambda s: re.sub(r'\[([^\]|]+\|)?([^\]]+)\]',r'\2',s).replace('\n',' ')
import os
CLASS=os.environ.get('POE_CLASS','Shadow')
START={'Shadow':'44683','Monk':'44683','Duelist':'50986','Mercenary':'50986','Ranger':'50459','Huntress':'50459','Witch':'54447','Sorceress':'54447','Marauder':'47175','Warrior':'47175','Templar':'61525','Druid':'61525'}[CLASS]
def ok(k):
    v=N[k]
    if v.get('ascendancyId'): return False
    if v.get('isMastery'): return False
    uc=v.get('unlockConstraint')
    if uc and uc.get('ascendancy') not in (os.environ.get('POE_ASC','Shadow2'),): return False
    return True
adj=collections.defaultdict(set)
for k,v in N.items():
    for o in v.get('out',[])+v.get('in',[]):
        o=str(o)
        if o in N and ok(k) and ok(o):
            adj[k].add(o); adj[o].add(k)
def bfs(src):
    dist={src:0}; prev={src:None}; q=collections.deque([src])
    while q:
        u=q.popleft()
        for w in adj[u]:
            if w not in dist:
                # can't path through other class start nodes
                if N[w].get('classStartIndex') is not None and w!=src: continue
                dist[w]=dist[u]+1; prev[w]=u; q.append(w)
    return dist,prev
def name(k): return N[k].get('name')
def stats(k): return ' / '.join(clean(s) for s in N[k].get('stats',[]))
# 2026-12-11 수정(환경변수 POE_CLASS로 직업 지정, 기본 Shadow): 쉐도우는 몽크와 시작점을 같이 쓰고, 시작 지역 노드 35개가 쉐도우 전용 문구로 바뀐다
# (data.json classes[Shadow].overridePairs → skillOverrides). 이전 계산은 이 치환 없이 몽크 문구로 평가했다.
_ov=[c for c in d['classes'] if c['name']==CLASS][0].get('overridePairs') or {}
OVERRIDDEN={}
for _a,_b in _ov.items():
    if str(_a) not in N or str(_b) not in d['skillOverrides']: continue
    _o=d['skillOverrides'][str(_b)]; _n=N[str(_a)]
    OVERRIDDEN[str(_a)]=(_n.get('name'),_o.get('name'))
    for _f in ('name','stats','isNotable','icon'):
        if _f in _o: _n[_f]=_o[_f]
        elif _f=='isNotable': _n.pop('isNotable',None)
