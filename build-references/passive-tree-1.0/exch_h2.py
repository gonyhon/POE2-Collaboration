# 혼합안(화염층) 가치표로 트리 F에서 출발하는 교환 탐색 (2026-12-13)
import json,sys,collections; sys.path.insert(0,'.')
import pcst_e, pcst_def, pcst
# 혼합안 가치표(판단값, 기존 척도: 증가 1% ≈ 0.2)
pcst.VAL.update({
 'Echoing Flames':6,        # 최근 점화 시 원소 피해 30% 증가(화염 덫이 상시 점화)
 'Stormbreaker':8,          # 원소 상태이상 종류당 모든 피해 20% 증가, 보통 2종(냉각·빙결 + 점화)
 'Harness the Elements':8,  # 같은 문구
 'Breath of Fire':2,        # 화염 관통 15%(원소 관통 보조와 겹침, 피나클에서만 유효)
 'Inescapable Cold':4,      # 빙결 축적 40%: 제곱근 수익(F199)으로 절반
 'Hoarfrost':3,
 'Shattering':2,
})
pcst.SMALL=[(p,(0.8 if p=='Freeze Buildup' else v)) for p,v in pcst.SMALL]
from plan import N,adj,START,name,msbfs,resolve
import hybval
def val(k):
    d,f=hybval.node_values(k)
    return d+0.2*pcst_def.defval(k)
D=[str(k) for k in json.load(open('final-lv90-x-free.json'))]
MUSTN=set()
for nm in list(pcst.MUST)+['Deep Freeze','Shattering','Paralysed in Fear','Concussive Attack']:
    MUSTN|=set(resolve(nm))
keep_early=set(json.load(open('order-lv90-f.json'))['order'][:30]) if (len(sys.argv)>1 and sys.argv[1]=='keep') else set()
cur=set(D)
def leaves(S):
    out=[]
    for k in S:
        if k==START or k in MUSTN or k in keep_early: continue
        deg=sum(1 for w in adj[k] if w in S)
        if deg==1: out.append(k)
    return out
def nattr(S): return sum(1 for k in S if N[k].get('isGenericAttribute'))
import collections as _c
_sc=json.load(open('/tmp/hyb_scope.json'))
CANDS=sorted({name(k) for k in _sc['keys'] if (N[k].get('isNotable') or N[k].get('isKeystone')) and _sc['dist'][k]<=20 and _sc['dist'][k]>0 and hybval.node_values(k)[0]>=2})
print('후보 노터블 수(제한 없음, 20칸·가치 2 이상):',len(CANDS))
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
tot=lambda S: (round(sum(hybval.node_values(v)[0] for v in S),1),sum(pcst_def.defval(v) for v in S))
print('F',tot(D)); print('X',tot(cur),'n',len(cur)-1,'attr',nattr(cur))
for l in log: print(' add',l)
tag=sys.argv[1] if len(sys.argv)>1 else 'free'
json.dump(sorted(cur,key=int),open(f'final-lv90-h2-{tag}.json','w'))
nd=set(cur)-set(D); od=set(D)-set(cur)
print('added notables:',sorted(name(k) for k in nd if N[k].get('isNotable')),'removed:',sorted(name(k) for k in od if N[k].get('isNotable')))
