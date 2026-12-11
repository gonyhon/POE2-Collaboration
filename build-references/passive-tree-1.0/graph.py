import json,re,collections,heapq
d=json.load(open('data-1.0.0-preview.json'))
N=d['nodes']
clean=lambda s: re.sub(r'\[([^\]|]+\|)?([^\]]+)\]',r'\2',s).replace('\n',' ')
START='44683'
def ok(k):
    v=N[k]
    if v.get('ascendancyId'): return False
    if v.get('isMastery'): return False
    uc=v.get('unlockConstraint')
    if uc and uc.get('ascendancy') not in ('Shadow2',): return False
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
