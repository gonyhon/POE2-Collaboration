# 트리 D에서 출발하는 교환 탐색(ILP가 시간 제한으로 D보다 낮은 해를 낸 경우 보완)
import json,sys,collections; sys.path.insert(0,'.')
import pcst_e, pcst_def, pcst
from plan import N,adj,START,name,msbfs,resolve
val=lambda k: pcst_def.dmgval(k)+0.2*pcst_def.defval(k)
D=[str(k) for k in json.load(open('final-lv90-d.json'))]
MUSTN=set()
for nm in list(pcst.MUST)+['Deep Freeze','Shattering','Paralysed in Fear','Concussive Attack']:
    MUSTN|=set(resolve(nm))
keep_early=set(json.load(open('order-lv90-d.json'))['order'][:30]) if (len(sys.argv)>1 and sys.argv[1]=='keep') else set()
cur=set(D)
def leaves(S):
    out=[]
    for k in S:
        if k==START or k in MUSTN or k in keep_early: continue
        deg=sum(1 for w in adj[k] if w in S)
        if deg==1: out.append(k)
    return out
def nattr(S): return sum(1 for k in S if N[k].get('isGenericAttribute'))
CANDS=['Exposed to the Cosmos','Glaciation','Inescapable Cold','Biting Frost','Hoarfrost','Overexposure','Brain Freeze','Coming Calamity','Harness the Elements']
def path_to(S,t):
    dist,prev=msbfs(list(S))
    best=None
    for k in resolve(t):
        if k in S: return None
        if k in dist and (best is None or dist[k]<dist[best]): best=k
    if best is None: return None
    p=[];u=best
    while prev.get(u) is not None and u not in S: p.append(u); u=prev[u]
    if u not in S: p.append(u)
    return [x for x in p if x not in S]
improved=True; log=[]
while improved:
    improved=False; best=None
    for t in CANDS:
        p=path_to(cur,t)
        if not p: continue
        gain=sum(val(k) for k in p)
        S=set(cur)|set(p); removed=[]; loss=0
        while len(S)-1>113:
            dsum=sum(pcst_def.defval(v) for v in S)
            L=[k for k in leaves(S) if k not in p and not (N[k].get('isGenericAttribute') and nattr(S)<=24) and dsum-pcst_def.defval(k)>=30]
            if not L: break
            r=min(L,key=val); S.discard(r); removed.append(r); loss+=val(r)
        if len(S)-1>113: continue
        net=gain-loss
        if net>0.05 and (best is None or net>best[0]): best=(net,t,p,removed,S)
    if best:
        net,t,p,removed,S=best; cur=S; improved=True
        log.append((t,len(p),round(net,2),[name(r) for r in removed if N[r].get('isNotable')]))
tot=lambda S: (sum(pcst_def.dmgval(v) for v in S),sum(pcst_def.defval(v) for v in S))
print('D',tot(D)); print('X',tot(cur),'n',len(cur)-1,'attr',nattr(cur))
for l in log: print(' add',l)
tag=sys.argv[1] if len(sys.argv)>1 else 'free'
json.dump(sorted(cur,key=int),open(f'final-lv90-x-{tag}.json','w'))
nd=set(cur)-set(D); od=set(D)-set(cur)
print('added notables:',sorted(name(k) for k in nd if N[k].get('isNotable')),'removed:',sorted(name(k) for k in od if N[k].get('isNotable')))
