import json,sys,collections
t=json.load(open('tree.json'))
N={}
for n in t['nodes']:
    if isinstance(n,dict) and 'skill' in n: N[n['skill']]=n
adj=collections.defaultdict(set)
for k,n in N.items():
    if n.get('ascendancyName') : continue
    for c in n.get('connections',[]):
        j=c['id']
        if j in N and not N[j].get('ascendancyName'):
            adj[k].add(j);adj[j].add(k)
def isstart(n): return 'classesStart' in n or n.get('isClassStart') or 'classStartIndex' in n
starts={k:n for k,n in N.items() if isstart(n)}
def bfs(src):
    d={src:0};p={};q=collections.deque([src])
    while q:
        u=q.popleft()
        for v in adj[u]:
            if v in d: continue
            # don't path through other class starts
            d[v]=d[u]+1;p[v]=u;q.append(v)
    return d,p
if __name__=='__main__':
    for k,n in starts.items(): print(k,n.get('name'),n.get('classesStart'),n.get('classStartIndex'))
