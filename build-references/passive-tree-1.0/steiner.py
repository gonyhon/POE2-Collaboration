import sys,json,collections,pulp; sys.path.insert(0,'.')
from plan import *
def steiner(targets, region_hops=3, base_alloc=None, fixed=None, timelimit=120):
    # terminals: one node id per target (choose nearest instance)
    st=json.load(open('stages-123.json'))
    ref=base_alloc or st['S4A']
    # region: nodes within region_hops of ref
    reg=set(ref); frontier=set(ref)
    for _ in range(region_hops):
        nf=set()
        for u in frontier:
            for w in adj[u]:
                if w not in reg and N[w].get('classStartIndex') is None: nf.add(w)
        reg|=nf; frontier=nf
    reg.add(START)
    term=[]
    for t in targets:
        ks=[k for k in resolve(t) if k in reg]
        term.append(ks)
    arcs=[(u,w) for u in reg for w in adj[u] if w in reg and w!=START]
    P=pulp.LpProblem('st',pulp.LpMinimize)
    x={v:pulp.LpVariable('x'+v,cat='Binary') for v in reg}
    K=len(targets)
    f={a:pulp.LpVariable('f%s_%s'%a,lowBound=0) for a in arcs}
    P+=pulp.lpSum(x[v] for v in reg if v!=START)
    P+=x[START]==1
    inflow=collections.defaultdict(list); outflow=collections.defaultdict(list)
    for (u,w) in arcs: outflow[u].append(f[(u,w)]); inflow[w].append(f[(u,w)])
    for (u,w) in arcs:
        P+=f[(u,w)]<=K*x[w]; P+=f[(u,w)]<=K*x[u]
    # each target: exactly one instance chosen as terminal demand
    y={}
    for i,ks in enumerate(term):
        for k in ks: y[(i,k)]=pulp.LpVariable(f'y{i}_{k}',cat='Binary'); P+=y[(i,k)]<=x[k]
        P+=pulp.lpSum(y[(i,k)] for k in ks)==1
    dem=collections.defaultdict(list)
    for (i,k),var in y.items(): dem[k].append(var)
    for v in reg:
        if v==START: continue
        P+=pulp.lpSum(inflow[v])-pulp.lpSum(outflow[v])==pulp.lpSum(dem[v])
        # selected non-terminal nodes must be connected: inflow>= x (ensures reachable)
        P+=pulp.lpSum(inflow[v])>=x[v]
    if fixed:
        for v in fixed: P+=x[v]==1
    P.solve(pulp.HiGHS(msg=False,timeLimit=timelimit))
    sel=[v for v in reg if x[v].value()>0.5]
    return pulp.LpStatus[P.status], len(sel)-1, sel
