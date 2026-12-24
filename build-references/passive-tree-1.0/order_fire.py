# 점화 뇌진탕 트리 찍기 순서: 목표 노터블 순서대로, 선택 트리 안에서만 경로를 잇는다 (2026-12-24)
import sys,json,collections; sys.path.insert(0,'.')
from plan import *
sel=set(json.load(open('final-fire-ignite-lv90.json')))
T=sys.argv[1].split('|')
alloc=[START]; order=[]
def bfs():
    d={a:0 for a in alloc};p={a:None for a in alloc};q=collections.deque(alloc)
    while q:
        u=q.popleft()
        for w in adj[u]:
            if w in sel and w not in d: d[w]=d[u]+1;p[w]=u;q.append(w)
    return d,p
def add(k):
    d,p=bfs(); path=[];u=k
    while p[u] is not None: path.append(u);u=p[u]
    for x in path[::-1]: order.append(x); alloc.append(x)
for t in T:
    ks=[k for k in resolve(t) if k in sel]
    if not ks: print('없음',t); continue
    if ks[0] not in alloc: add(ks[0])
while len(order)<len(sel)-1:
    d,p=bfs(); rest=[k for k in sel if k not in alloc]; add(min(rest,key=lambda x:d.get(x,999)))
O={'order':order,'attr':{}}; json.dump(O,open('order-fire-ignite-lv90.json','w')); print(len(order))
