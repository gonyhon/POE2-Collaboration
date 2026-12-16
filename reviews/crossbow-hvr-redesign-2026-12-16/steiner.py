from bfs import *
import sys
def nid(nm):
    return [k for k,n in N.items() if n.get('name')==nm and not n.get('ascendancyName') and (n.get('isNotable') or n.get('isKeystone'))]
def plan(start,targets):
    have={start};order=[]
    rem=[nid(t)[0] for t in targets]
    while rem:
        # multi-source bfs from have
        d={h:0 for h in have};p={};q=collections.deque(have)
        while q:
            u=q.popleft()
            for v in adj[u]:
                if v not in d: d[v]=d[u]+1;p[v]=u;q.append(v)
        best=min(rem,key=lambda r:d.get(r,999));rem.remove(best)
        path=[];x=best
        while x not in have: path.append(x);x=p[x]
        have|=set(path);order.append((N[best]['name'],len(path),len(have)-1))
    return have,order
if __name__=='__main__':
    start=int(sys.argv[1]);T=sys.argv[2].split(',')
    have,order=plan(start,T)
    for o in order: print(o)
    print('total points',len(have)-1)
    nots=[N[k]['name'] for k in have if N[k].get('isNotable')]
    print('notables on path:',nots)
