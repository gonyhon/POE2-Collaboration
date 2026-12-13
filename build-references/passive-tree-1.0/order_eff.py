# 트리 G 레벨업 순서 효율 비교: 같은 113점 집합 안에서 포인트당 가치(hybval 피해 + 0.2×방어)가 큰 쪽부터 찍는 탐욕 순서
import json,sys,collections; sys.path.insert(0,'.')
from plan import *
import hybval, pcst_def as P
O=json.load(open('order-lv90-g.json')); S=set(O['order'])
val=lambda k: hybval.node_values(k)[0]+0.2*P.defval(k)
def path_to(alloc,t):
    prev={a:None for a in alloc}; q=collections.deque(alloc)
    while q:
        u=q.popleft()
        if u==t: break
        for w in adj[u]:
            if w in S and w not in prev: prev[w]=u; q.append(w)
    p=[];u=t
    while prev[u] is not None: p.append(u); u=prev[u]
    return p[::-1]
def greedy():
    alloc={START}; seq=[]
    while len(seq)<len(S):
        best=None
        for k in S-alloc:
            p=path_to(alloc,k); v=sum(val(x) for x in p)/len(p)
            if best is None or v>best[0]+1e-9: best=(v,k,p)
        for x in best[2]: alloc.add(x); seq.append(x)
    return seq
def area(seq,upto=113):
    c=0;a=0
    for x in seq[:upto]: c+=val(x); a+=c
    return round(a,0), round(c,1)
G=O['order']; g=greedy()
print('current G order  area/value@40,@66,@113:', area(G,40),area(G,66),area(G))
print('greedy           area/value@40,@66,@113:', area(g,40),area(g,66),area(g))
n=0;last=None
for i,k in enumerate(g):
    if N[k].get('isNotable'): print(i+1, name(k), round(val(k),1))
json.dump(g,open('/tmp/greedy_g.json','w'))
