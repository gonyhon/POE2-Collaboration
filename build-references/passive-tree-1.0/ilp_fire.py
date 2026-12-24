# 점화 뇌진탕 덫 Lv90 트리 ILP (2026-12-24). 사용: python3 ilp_fire.py BUDGET MAXD TL
import sys,json,collections,pulp,os; sys.path.insert(0,'.')
from plan import *
import firval, pcst_def, re as _re
_dv=pcst_def.defval
pcst_def.defval=__import__('fdef').fdef if os.environ.get('FDEF') else lambda k: 0 if _re.search(r'Shade|Minion|Pinned',stats(k)) else _dv(k)
B=int(sys.argv[1]); MAXD=int(sys.argv[2]); TL=int(sys.argv[3])
val={k:firval.node_values(k)[0]+0.25*pcst_def.defval(k)+0.3*firval.node_values(k)[1] for k in N}
dist,prev=msbfs([START]); reg={START}
for k,v in N.items():
    if k in dist and dist[k]<=MAXD and (v.get('isNotable') or v.get('isJewelSocket') or v.get('isKeystone')) and (val[k]>float(os.environ.get("VMIN",4)) or pcst_def.defval(k)>=2 or (v.get("isJewelSocket") and dist[k]<=MAXD-6)):
        u=k
        while u is not None: reg.add(u); u=prev[u]
fr=set(reg)
for _ in range(int(os.environ.get("HOPS",1))):
    nf={w for u in fr for w in adj[u] if w not in reg and N[w].get('classStartIndex') is None}
    reg|=nf; fr=nf
def jv(k): return 4.0 if N[k].get('isJewelSocket') else val[k]
arcs=[(u,w) for u in reg for w in adj[u] if w in reg and w!=START]
P=pulp.LpProblem('f',pulp.LpMaximize)
x={v:pulp.LpVariable('x'+v,cat='Binary') for v in reg}
f={a:pulp.LpVariable('f%s_%s'%a,lowBound=0) for a in arcs}
P+=pulp.lpSum(jv(v)*x[v] for v in reg if v!=START)-0.001*pulp.lpSum(x.values())
P+=x[START]==1
P+=pulp.lpSum(x[v] for v in reg if v!=START)<=B
inn=collections.defaultdict(list); out=collections.defaultdict(list)
for (u,w) in arcs:
    out[u].append(f[(u,w)]); inn[w].append(f[(u,w)]); P+=f[(u,w)]<=(B+1)*x[u]; P+=f[(u,w)]<=(B+1)*x[w]
for v in reg:
    if v!=START: P+=pulp.lpSum(inn[v])-pulp.lpSum(out[v])==x[v]
for nm in os.environ.get('MUST','Clever Construction,Engineering Enigma').split(','):
    ks=[k for k in resolve(nm) if k in reg]
    if ks: P+=pulp.lpSum(x[k] for k in ks)>=1
    else: print('MUST not in region',nm)
attr=[v for v in reg if N[v].get('isGenericAttribute')]
P+=pulp.lpSum(x[v] for v in attr)>=int(os.environ.get('ATTR',22))
P+=pulp.lpSum(pcst_def.defval(v)*x[v] for v in reg if v!=START)>=float(os.environ.get('DMIN',30))
P.solve(pulp.HiGHS(msg=False,timeLimit=TL))
sel=[v for v in reg if x[v].value() and x[v].value()>0.5]
print('region',len(reg),pulp.LpStatus[P.status],'n',len(sel)-1,'dmg',round(sum(firval.node_values(v)[0] for v in sel),1),'def',sum(pcst_def.defval(v) for v in sel),'attr',sum(1 for v in sel if N[v].get('isGenericAttribute')),'jewel',sum(1 for v in sel if N[v].get('isJewelSocket')))
print('notables:',sorted(name(k) for k in sel if N[k].get('isNotable') or N[k].get('isKeystone')))
json.dump(sorted(sel,key=int),open(os.environ.get('OUT','/tmp/fire_sel.json'),'w'))
