import json,collections,re
d=json.load(open('tree10.json')); N={int(k):v for k,v in d['nodes'].items()}
def ok(v): return not v.get('ascendancyName') and not v.get('isMastery') and not v.get('isAscendancyStart')
adj=collections.defaultdict(set)
for k,v in N.items():
    if not ok(v): continue
    for c in v.get('connections',[]) or []:
        o=c['id'] if isinstance(c,dict) else c
        if o in N and ok(N[o]): adj[k].add(o); adj[o].add(k)
STARTS={'Ranger':50459,'Duelist':50986,'Shadow':44683,'Templar':61525,'Witch':54447,'Warrior':47175}
SN=set(STARTS.values())
def bfs(s):
    dist={s:0};q=collections.deque([s])
    while q:
        u=q.popleft()
        for w in adj[u]:
            if w in dist: continue
            if w in SN and w!=s: continue
            dist[w]=dist[u]+1;q.append(w)
    return dist
D={c:bfs(s) for c,s in STARTS.items()}
json.dump({c:{str(k):v for k,v in dd.items()} for c,dd in D.items()},open('dist.json','w'))
print({c:len(v) for c,v in D.items()})
