# 연결 유지 1:1 교체 국소 탐색 (ILP 시간 제한 보완, 2026-12-24)
import json,sys,os,re;sys.path.insert(0,'.')
import shotgun2 as S
from plan import *
JW=8;FLW=0.1;LAM=0.5
Q={k:S.q(k) for k in N}; DV={k:S.dv(k) for k in N}
def obj(sel):
    b=sum((JW if N[k].get('isJewelSocket') else Q[k][0]) for k in sel if k!=START)
    b+=0.6*min(20,sum(Q[k][1] for k in sel))+FLW*min(250,sum(Q[k][2] for k in sel))
    df=sum(DV[k] for k in sel if k!=START)+0.45*min(60,sum(Q[k][3] for k in sel))
    return b+LAM*df,b,df
must=[k for nm in os.environ.get('MUST','').split(',') if nm for k in resolve(nm)]
def conn(s):
    seen={START};st=[START]
    while st:
        u=st.pop()
        for w in adj[u]:
            if w in s and w not in seen: seen.add(w);st.append(w)
    return len(seen)==len(s)
sel=set(json.load(open(sys.argv[1]))); DMIN=float(os.environ.get('DMIN',55))
cur=obj(sel)
for it in range(400):
    best=None
    leaves=[k for k in sel if k!=START and k not in must and conn(sel-{k})]
    front={w for u in sel for w in adj[u] if w not in sel and N[w].get('classStartIndex') is None}
    for a in front:
        for r in leaves:
            if r in adj[a] and len([x for x in adj[a] if x in sel])==1: continue
            s2=(sel-{r})|{a}
            o=obj(s2)
            if o[2]<DMIN: continue
            if o[0]>cur[0]+1e-6 and (best is None or o[0]>best[0][0]) :
                if conn(s2): best=(o,a,r)
    if not best: break
    cur,a,r=best; sel=(sel-{r})|{a}
    print(it,'+',N[a]['name'],'-',N[r]['name'],[round(x,1) for x in cur])
json.dump(sorted(sel,key=int),open(os.environ.get('OUT','/tmp/ls.json'),'w'))
cdr=sum(int(x) for k in sel for s in N[k].get('stats',[]) for x in re.findall(r'(\d+)% increased Cooldown Recovery Rate',s))
print('final',[round(x,1) for x in cur],'CDR%',cdr)
