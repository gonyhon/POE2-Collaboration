# 석궁(듀얼리스트) 트리 정수계획. POE_CLASS=Duelist 로 실행.
import sys,json,collections,pulp; sys.path.insert(0,'.')
from plan import *
import plant_val_crit as X
def region(maxd=int(__import__('os').environ.get('XB_MAXD',22)),hops=int(__import__('os').environ.get('XB_HOPS',1))):
    dist,prev=msbfs([START]); reg={START}
    for k,v in N.items():
        if k in dist and dist[k]<=maxd and (v.get('isNotable')) and (X.dmgval(k)>0 or X.defval(k)>0):
            u=k
            while u is not None: reg.add(u); u=prev[u]
    import os
    for nm in [x for x in os.environ.get('XB_EXTRA','').split('|') if x]:
        for k in resolve(nm):
            if k in dist:
                u=k
                while u is not None: reg.add(u); u=prev[u]
    fr=set(reg)
    for _ in range(hops):
        nf={w for u in fr for w in adj[u] if w not in reg and N[w].get('classStartIndex') is None}
        reg|=nf; fr=nf
    return reg
def solve(budget,dmin,timelimit=400,must=(),attrmin=22):
    reg=region()
    arcs=[(u,w) for u in reg for w in adj[u] if w in reg and w!=START]
    P=pulp.LpProblem('x',pulp.LpMaximize)
    x={v:pulp.LpVariable('x'+v,cat='Binary') for v in reg}
    f={a:pulp.LpVariable('f%s_%s'%a,lowBound=0) for a in arcs}
    M=budget+1
    P+=pulp.lpSum(X.dmgval(v)*x[v] for v in reg if v!=START)+0.3*pulp.lpSum(X.defval(v)*x[v] for v in reg if v!=START)-0.001*pulp.lpSum(x.values())
    P+=x[START]==1
    P+=pulp.lpSum(x[v] for v in reg if v!=START)<=budget
    inn=collections.defaultdict(list); out=collections.defaultdict(list)
    for (u,w) in arcs: out[u].append(f[(u,w)]); inn[w].append(f[(u,w)])
    for (u,w) in arcs: P+=f[(u,w)]<=M*x[u]; P+=f[(u,w)]<=M*x[w]
    for v in reg:
        if v==START: continue
        P+=pulp.lpSum(inn[v])-pulp.lpSum(out[v])==x[v]
    for nm in must:
        ks=[k for k in resolve(nm) if k in reg]; P+=pulp.lpSum(x[k] for k in ks)>=1
    attr=[v for v in reg if N[v].get('isGenericAttribute')]
    P+=pulp.lpSum(x[v] for v in attr)>=attrmin
    P+=pulp.lpSum(X.defval(v)*x[v] for v in reg if v!=START)>=dmin
    P.solve(pulp.HiGHS(msg=False,timeLimit=timelimit))
    sel=[v for v in reg if x[v].value() and x[v].value()>0.5]
    return pulp.LpStatus[P.status],sel,sum(X.dmgval(v) for v in sel),sum(X.defval(v) for v in sel),len(reg)
if __name__=='__main__':
    d=float(sys.argv[1]); s,sel,dm,df,nr=solve(int(__import__('os').environ.get('PTS',114)),d,timelimit=int(__import__('os').environ.get('TL',300)),must=['Wildsurge Incantation','Boundless Growth'])
    print('DEF>=%g: %s dmg %.1f def %.1f n=%d region=%d'%(d,s,dm,df,len(sel)-1,nr),flush=True)
    json.dump(sel,open('sel-druid-plant-crit-%s-%s.json'%(sys.argv[1],__import__('os').environ.get('CRIT_LAM')),'w'))
