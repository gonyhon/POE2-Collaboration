# 화염 덫 극대화 트리 ILP (2026-12-25): 노드 가치 = PoB 1.0 한계 계산(marg.json), 방어·지능 제약
import os,sys,json,re,collections,pulp
os.environ.setdefault('TREEDATA','data-1.0.1-pob.json'); sys.path.insert(0,'.')
from graph import *
M=json.load(open(os.environ.get('MARG','/home/claude/screen/marg.json'))); b=M['base']
W=float(os.environ.get('W',2.55)); S=lambda o: W*o['hit']+o['ign']; S0=S(b)
HS=W*b['hit']/S0; CDRT=float(os.environ.get('CDRT',1.26))
DEF0=b['life']+b['es']; DEFMIN=float(os.environ.get('DEFMIN',4500)); INT0=b['int']; INTMIN=float(os.environ.get('INTMIN',137))
B=int(sys.argv[1]); TL=int(sys.argv[2]) if len(sys.argv)>2 else 120
cl=lambda s: re.sub(r'\[([^\]|]+\|)?([^\]]+)\]',r'\2',s)
def manual(k):
    v=0.0
    for s in N[k].get('stats',[]):
        s=cl(s)
        m=re.search(r'(\d+)% increased Cooldown Recovery Rate(?! for (?:Grenade|Warcry|Command|Banner))',s)
        if m and ('Trap' in s or 'Hazard' in s or s.startswith(m.group(0)) ): v+=float(m.group(1))*HS*100/(1+CDRT)
        if re.search(r'Skills which Throw Traps have \+1 Cooldown Use|\+1 Cooldown Use',s): v+=2
    if N[k].get('isJewelSocket'): v+=float(os.environ.get('JV',6))
    return v
val={};dfn={};inn={}
for k in N:
    if k in M['add']:
        o=M['add'][k]; val[k]=(S(o)-S0)/S0*100; dfn[k]=o['life']+o['es']-DEF0; inn[k]=o['int']-INT0
    elif k in M['rem']:
        o=M['rem'][k]; val[k]=(S0-S(o))/S0*100; dfn[k]=DEF0-(o['life']+o['es']); inn[k]=INT0-o['int']
    else: val[k]=0;dfn[k]=0;inn[k]=0
    val[k]=max(val[k],-5)+manual(k)
cur=set(M['rem'].keys())
dist,prev=bfs(START)
reg={k for k,d in dist.items() if d<=int(os.environ.get('MAXD',40))}
arcs=[(u,w) for u in reg for w in adj[u] if w in reg and w!=START]
P=pulp.LpProblem('t',pulp.LpMaximize)
x={v:pulp.LpVariable('x'+v,cat='Binary') for v in reg}
f={a:pulp.LpVariable('f%s_%s'%a,lowBound=0) for a in arcs}
dm=pulp.lpSum(val[v]*x[v] for v in reg if v!=START)
P+=dm-0.001*pulp.lpSum(x.values())
P+=x[START]==1; P+=pulp.lpSum(x[v] for v in reg if v!=START)<=B
P+=DEF0+pulp.lpSum(dfn[v]*x[v] for v in reg if v!=START)-sum(dfn[v] for v in cur if v in dfn)>=DEFMIN
P+=INT0+pulp.lpSum(inn[v]*x[v] for v in reg if v!=START)-sum(inn[v] for v in cur if v in inn)>=INTMIN
I=collections.defaultdict(list);O=collections.defaultdict(list)
for (u,w) in arcs:
    O[u].append(f[(u,w)]); I[w].append(f[(u,w)]); P+=f[(u,w)]<=(B+1)*x[u]; P+=f[(u,w)]<=(B+1)*x[w]
for v in reg:
    if v!=START: P+=pulp.lpSum(I[v])-pulp.lpSum(O[v])==x[v]
P.solve(pulp.HiGHS(msg=False,timeLimit=TL))
sel=[v for v in reg if x[v].value() and x[v].value()>0.5]
d=DEF0+sum(dfn[v] for v in sel if v!=START)-sum(dfn[v] for v in cur if v in dfn)
i=INT0+sum(inn[v] for v in sel if v!=START)-sum(inn[v] for v in cur if v in inn)
print(pulp.LpStatus[P.status],'n',len(sel)-1,'value',round(pulp.value(dm),1),'def≈',round(d),'int≈',round(i),'jewels',sum(1 for v in sel if N[v].get('isJewelSocket')))
print('added:',sorted(name(k) for k in sel if k not in cur and (N[k].get('isNotable') or N[k].get('isKeystone'))))
print('removed:',sorted(name(k) for k in cur if k not in sel and (N[k].get('isNotable') or N[k].get('isKeystone'))))
json.dump(sorted(sel,key=int),open(os.environ.get('OUT','/tmp/fire_pob.json'),'w'))
