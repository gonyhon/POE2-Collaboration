# 3차안(생존 하한) 찍는 순서: 완성 트리 S 안에서만 경로를 잇는다.
import sys,json,collections; sys.path.insert(0,'.')
from plan import *
import pcst_def as P
def order(S,targets,log=True):
    S=set(S); alloc=[START]; seq=[]
    for t in targets:
        A=set(alloc); dist={a:0 for a in A}; prev={a:None for a in A}; q=collections.deque(A)
        while q:
            u=q.popleft()
            for w in adj[u]:
                if w in S and w not in dist: dist[w]=dist[u]+1; prev[w]=u; q.append(w)
        if isinstance(t,list): ks=[k for k in t if k in dist and k not in A]
        else: ks=[k for k in resolve(t) if k in dist]
        if not ks: continue
        k=min(ks,key=lambda x:dist[x])
        if dist[k]==0: continue
        p=[];u=k
        while prev[u] is not None: p.append(u);u=prev[u]
        p.reverse(); alloc+=p; seq.append((t if isinstance(t,str) else name(k),p))
    rest=[k for k in S if k not in set(alloc)]
    return alloc,seq,rest
if __name__=='__main__':
    S=json.load(open(sys.argv[1]))
    T=["Essence of the Mountain","Concussive Attack","Engineering Enigma","Specialty Sapper","Catalytic Trigger","Immaterial","Thin Ice","Heavy Frost","Inner Faith","Pliable Flesh","Harness the Elements","First Principle of the Hollow","Life from Death","Clever Construction","Climate Change","Escalating Mayhem","Efficient Contraptions","Echoing Frost","Chakra of Life","Coming Calamity"]
    alloc,seq,rest=order(S,T)
    n=0
    for t,p in seq:
        print('%3d-%3d %s: %s'%(n+1,n+len(p),t,' > '.join(name(x) for x in p))); n+=len(p)
    print('rest',[name(k) for k in rest])
