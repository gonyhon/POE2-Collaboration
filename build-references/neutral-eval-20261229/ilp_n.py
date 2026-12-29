import json,re,sys,collections,pulp
MARG,CUR,OUT,START=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
BUDGET=int(sys.argv[5]); DEFMIN=float(sys.argv[6]); ALLOW=float(sys.argv[7]) if len(sys.argv)>7 else 60
s=open('/home/claude/pathofbuildingcommunity/pathofbuilding-poe2/src/TreeData/1_0/tree.lua',encoding='utf-8').read()
N={};adj=collections.defaultdict(set)
for m in re.finditer(r'\n\t\t\[(\d+)\]=\{(.*?)\n\t\t\}',s,re.S):
    b=m.group(2); nid=int(m.group(1))
    conn=[int(x) for x in re.findall(r'id=(\d+)',re.search(r'connections=\{(.*?)\n\t\t\t\}',b,re.S).group(1))] if 'connections=' in b else []
    N[nid]=dict(asc='ascendancyName' in b, conn=conn, mastery='isMastery=true' in b, start='classesStart' in b, sock='isJewelSocket=true' in b)
for k,v in N.items():
    for c in v['conn']:
        if c in N and not N[c]['asc'] and not v['asc']: adj[k].add(c); adj[c].add(k)
M=json.load(open(MARG)); base=M['base']; mv={int(k):v for k,v in M['nodes'].items()}
cur=set(json.load(open(CUR))) if CUR!='-' else set()
reg0={v for v in (set(mv)|cur|{START}) if v in N and not N[v]['asc'] and not N[v]['mastery'] and (not N[v]['start'] or v==START)}
from collections import deque
R=int(__import__('os').environ.get('RADIUS','45'))
seeds=[START]+[c for c in cur if c in reg0] if cur else [START]
dist={k:0 for k in seeds}; q=deque(seeds)
while q:
    u=q.popleft()
    for w in adj[u]:
        if w in reg0 and w not in dist: dist[w]=dist[u]+1; q.append(w)
reg={v for v in reg0 if v in dist and dist[v]<=R}|(cur&reg0)
arcs=[(u,w) for u in reg for w in adj[u] if w in reg and w!=START]
P=pulp.LpProblem('t',pulp.LpMaximize)
x={v:pulp.LpVariable('x%d'%v,cat='Binary') for v in reg}
f={a:pulp.LpVariable('f%d_%d'%a,lowBound=0) for a in arcs}
val=lambda v: mv[v]['s'] if v in mv else 0.0
P+=pulp.lpSum(val(v)*x[v] for v in reg if v!=START)-0.0005*pulp.lpSum(x.values())
P+=x[START]==1
P+=pulp.lpSum(x[v] for v in reg if v!=START)<=BUDGET
inn=collections.defaultdict(list);out=collections.defaultdict(list)
for (u,w) in arcs: out[u].append(f[(u,w)]); inn[w].append(f[(u,w)])
for (u,w) in arcs: P+=f[(u,w)]<=(BUDGET+2)*x[u]; P+=f[(u,w)]<=(BUDGET+2)*x[w]
for v in reg:
    if v!=START: P+=pulp.lpSum(inn[v])-pulp.lpSum(out[v])==x[v]
lin=lambda key: base[key]-sum(mv[v][key] for v in cur if v in mv)+pulp.lpSum(mv[v][key]*x[v] for v in reg if v in mv)
P+=lin('life')+lin('es')>=DEFMIN
P+=lin('str')>=base['rs']-ALLOW; P+=lin('dex')>=base['rd']-ALLOW; P+=lin('int')>=base['ri']-ALLOW
P.solve(pulp.HiGHS(msg=False,timeLimit=300))
sel=sorted(v for v in reg if x[v].value()>0.5 and v!=START)
json.dump(sel,open(OUT,'w'))
from collections import Counter
print(pulp.LpStatus[P.status],len(sel),'pred',round(sum(val(v) for v in sel if v not in cur)-sum(val(v) for v in cur if v not in sel),1))
print('notables',[mv[v]['name'] for v in sel if v in mv and mv[v]['s']>3][:25])
