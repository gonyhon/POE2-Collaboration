import sys,os,collections; sys.path.insert(0,'.')
import graph
from graph import N,adj,START,stats,name
def ok2(k):
    v=N[k]
    if v.get('ascendancyId') or v.get('isMastery'): return False
    uc=v.get('unlockConstraint')
    if uc and uc.get('ascendancy') and uc['ascendancy']!=os.environ.get('POE_ASC','Shadow2'): return False
    return True
adj.clear()
for k,v in N.items():
    for o in v.get('out',[])+v.get('in',[]):
        o=str(o)
        if o in N and ok2(k) and ok2(o): adj[k].add(o); adj[o].add(k)
byname=collections.defaultdict(list)
for k,v in N.items():
    if v.get('name'): byname[v['name']].append(k)
def msbfs(srcs):
    dist={s:0 for s in srcs}; prev={s:None for s in srcs}; q=collections.deque(srcs)
    while q:
        u=q.popleft()
        for w in adj[u]:
            if w in dist: continue
            if N[w].get('classStartIndex') is not None: continue
            uc=N[w].get('unlockConstraint')
            if uc and uc.get('nodes') and not uc.get('ascendancy'):
                if not any(str(x) in dist and dist[str(x)]<=dist[u] for x in uc['nodes']) and u not in [str(x) for x in uc['nodes']]: continue
            dist[w]=dist[u]+1; prev[w]=u; q.append(w)
    return dist,prev
def resolve(t):
    if t in N: return [t]
    return byname[t]
def grow(alloc, targets, log=True):
    alloc=list(alloc); seq=[]
    remaining=list(targets)
    while remaining:
        dist,prev=msbfs(alloc)
        best=None
        for t in remaining:
            for k in resolve(t):
                if k in dist and (best is None or dist[k]<best[0]): best=(dist[k],t,k)
        if best is None: print('UNREACHABLE',remaining); break
        d,t,k=best; path=[]; u=k
        while prev[u] is not None: path.append(u); u=prev[u]
        path.reverse(); alloc+=path; seq.append((t,path)); remaining.remove(t)
        if log: print(f'+{len(path):2d} (tot {len(alloc)-1:3d}) {t}: '+' > '.join(name(p) for p in path[:-1]))
    return alloc,seq
def grow_ordered(alloc, targets, log=True):
    alloc=list(alloc); seq=[]
    for t in targets:
        dist,prev=msbfs(alloc)
        ks=[k for k in resolve(t) if k in dist]
        if not ks: print('UNREACHABLE',t); continue
        k=min(ks,key=lambda x:dist[x])
        if dist[k]==0: continue
        path=[]; u=k
        while prev[u] is not None: path.append(u); u=prev[u]
        path.reverse(); alloc+=path; seq.append((t,path))
        if log: print(f'+{len(path):2d} (tot {len(alloc)-1:3d}) {t}: '+' > '.join(name(p) for p in path[:-1]))
    return alloc,seq
