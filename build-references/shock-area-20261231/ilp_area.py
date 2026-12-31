# 노드별 한계 가치(marg.json)로 연결 제약 정수계획 → 트리 후보
import json,re,sys,collections,pulp
MARG=sys.argv[1]; CUR=sys.argv[2]; OUT=sys.argv[3]; DEFMIN=float(sys.argv[4]) if len(sys.argv)>4 else 4550
AREAADD=float(sys.argv[6]) if len(sys.argv)>6 else 0
s=open('/home/claude/pathofbuildingcommunity/pathofbuilding-poe2/src/TreeData/1_0/tree.lua',encoding='utf-8').read()
N={};adj=collections.defaultdict(set);start=None
for m in re.finditer(r'\n\t\t\[(\d+)\]=\{(.*?)\n\t\t\}',s,re.S):
    b=m.group(2); nid=int(m.group(1))
    conn=[int(x) for x in re.findall(r'id=(\d+)',re.search(r'connections=\{(.*?)\n\t\t\t\}',b,re.S).group(1))] if 'connections=' in b else []
    N[nid]=dict(asc='ascendancyName' in b, sock='isJewelSocket=true' in b or 'expansionJewel' in b, conn=conn, start='classesStart' in b, shadow=('classesStart' in b and 'Shadow' in b), mastery='isMastery=true' in b)
    if N[nid]['shadow']: start=nid
for k,v in N.items():
    for c in v['conn']:
        if c in N and not N[c]['asc'] and not v['asc']: adj[k].add(c); adj[c].add(k)
M=json.load(open(MARG)); base=M['base']; mv={int(k):v for k,v in M['nodes'].items()}
cur=set(json.load(open(CUR)))
# 시작 노드: 현재 트리와 이웃한 classesStart
starts=[k for k,v in N.items() if v['start'] and (adj[k]&cur)]
start=starts[0]
reg=set(mv)|cur|{start}
reg={v for v in reg if v in N and not N[v]['asc'] and not N[v]['mastery']}
budget=len(cur)
arcs=[(u,w) for u in reg for w in adj[u] if w in reg and w!=start]
P=pulp.LpProblem('tree',pulp.LpMaximize)
x={v:pulp.LpVariable('x%d'%v,cat='Binary') for v in reg}
f={a:pulp.LpVariable('f%d_%d'%a,lowBound=0) for a in arcs}
val=lambda v: mv[v]['s'] if v in mv else 0.0
P+=pulp.lpSum(val(v)*x[v] for v in reg if v!=start)-0.0005*pulp.lpSum(x.values())
P+=x[start]==1
P+=pulp.lpSum(x[v] for v in reg if v!=start)<=budget
inn=collections.defaultdict(list);out=collections.defaultdict(list)
for (u,w) in arcs: out[u].append(f[(u,w)]); inn[w].append(f[(u,w)])
BM=budget+2
for (u,w) in arcs: P+=f[(u,w)]<=BM*x[u]; P+=f[(u,w)]<=BM*x[w]
for v in reg:
    if v!=start: P+=pulp.lpSum(inn[v])-pulp.lpSum(out[v])==x[v]
must=[v for v in cur if v in reg and ((v in mv and mv[v]['lock']) or v not in mv)]
for v in must: P+=x[v]==1
# 방어(생명력+보호막) 선형 근사
L0=base['life']+base['es']
P+=L0-sum(mv[v]['life']+mv[v]['es'] for v in cur if v in mv)+pulp.lpSum((mv[v]['life']+mv[v]['es'])*x[v] for v in reg if v in mv)>=DEFMIN
for a in ('str','dex','int'):
    P+=base[a]-sum(mv[v][a] for v in cur if v in mv)+pulp.lpSum(mv[v][a]*x[v] for v in reg if v in mv)>=base[a]-(15 if a=='str' else 0)
A0=base['area']
P+=A0-sum(mv[v]['area'] for v in cur if v in mv)+pulp.lpSum(mv[v]['area']*x[v] for v in reg if v in mv)>=A0+AREAADD
P.solve(pulp.HiGHS(msg=False,timeLimit=int(sys.argv[5]) if len(sys.argv)>5 else 240))
sel=sorted(v for v in reg if x[v].value()>0.5 and v!=start)
json.dump(sel,open(OUT,'w'))
add=[v for v in sel if v not in cur]; rem=[v for v in cur if v not in sel]
print(pulp.LpStatus[P.status],'nodes',len(sel),'pred +',round(sum(val(v) for v in add)-sum(val(v) for v in rem),2),'area pred',round(A0-sum(mv[v]['area'] for v in cur if v in mv)+sum(mv[v]['area'] for v in sel if v in mv),3))
print('ADD',[mv[v]['name'] if v in mv else v for v in add])
print('REM',[mv[v]['name'] if v in mv else v for v in rem])
