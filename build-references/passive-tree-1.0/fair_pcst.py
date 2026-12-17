# 지수 일관 최적화: 노드 가치 = 지수의 한계 기여(증가 피해 1%를 1로 환산). 비치명·치명 같은 방식으로 반복.
import sys,json,os,collections,pulp; sys.path.insert(0,'.')
from plan import *
import plant_val as V
from compare_crit import comp,index
CRIT=os.environ.get('CRIT')=='1'; PTS=int(os.environ.get('PTS',114 if CRIT else 115))
GI=int(os.environ.get('GINC',100)); CCG=int(os.environ.get('CCG',0)); FO=os.environ.get('FO','1')=='1'
def region(maxd=22):
    dist,prev=msbfs([START]); reg={START}
    for k,v in N.items():
        if k in dist and dist[k]<=maxd and v.get('isNotable'):
            u=k
            while u is not None: reg.add(u); u=prev[u]
    fr=set(reg)
    nf={w for u in fr for w in adj[u] if w not in reg and N[w].get('classStartIndex') is None}
    return reg|nf
REG=region()
NC={k:comp([k],CRIT) for k in REG}
def evalsel(sel):
    c=comp(sel,CRIT)
    if CRIT: v,ch,cm=index(c,GI,1.0,(12+CCG,0,FO,False))
    else: v,ch,cm=index(c,GI,1.30); 
    return v,c,ch,cm
def weights(sel):
    v,c,ch,cm=evalsel(sel)
    T=100+c['inc']+GI
    w={'inc':1.0,'cs':T/(100+c['cs']),'gain':T/(100+c['gain'])}
    if CRIT:
        cdb=1+c['cd']/100; frac=ch+0.5*ch*(1-ch) if FO else ch
        w['cd']=frac*T/(100*cm)
        dfr=(1+0.5-ch) if FO else 1   # d frac/d ch
        w['cc']=(0.10*dfr*cdb)*T/(100*cm)*1.0   # 치명 확률 증가 1%당
    else: w['cd']=0; w['cc']=0
    return w
def solve(w,dmin=40,tl=200):
    arcs=[(u,x) for u in REG for x in adj[u] if x in REG and x!=START]
    P=pulp.LpProblem('f',pulp.LpMaximize)
    x={v:pulp.LpVariable('x'+v,cat='Binary') for v in REG}
    f={a:pulp.LpVariable('f%s_%s'%a,lowBound=0) for a in arcs}
    val=lambda k: sum(w[t]*NC[k][t] for t in w)+0.05*max(V.dmgval(k),0)
    P+=pulp.lpSum(val(v)*x[v] for v in REG if v!=START)+0.3*pulp.lpSum(V.defval(v)*x[v] for v in REG if v!=START)
    P+=x[START]==1; P+=pulp.lpSum(x[v] for v in REG if v!=START)<=PTS
    inn=collections.defaultdict(list); out=collections.defaultdict(list)
    for (u,y) in arcs: out[u].append(f[(u,y)]); inn[y].append(f[(u,y)])
    for (u,y) in arcs: P+=f[(u,y)]<=(PTS+1)*x[u]; P+=f[(u,y)]<=(PTS+1)*x[y]
    for v in REG:
        if v!=START: P+=pulp.lpSum(inn[v])-pulp.lpSum(out[v])==x[v]
    for nm in ['Wildsurge Incantation','Boundless Growth']:
        P+=pulp.lpSum(x[k] for k in resolve(nm) if k in REG)>=1
    P+=pulp.lpSum(x[v] for v in REG if N[v].get('isGenericAttribute'))>=22
    P+=pulp.lpSum(V.defval(v)*x[v] for v in REG if v!=START)>=dmin
    P.solve(pulp.HiGHS(msg=False,timeLimit=tl))
    return [v for v in REG if x[v].value() and x[v].value()>0.5]
if __name__=="__main__":
    sel=json.load(open('sel-druid-plant-crit-r1.json' if CRIT else 'sel-druid-plant-r1.json'))
    best=None
    for it in range(4):
        w=weights(sel); sel=solve(w); v,c,ch,cm=evalsel(sel)
        print(it,{k:round(x,2) for k,x in w.items()},'→ 지수 %.2f'%v,c,flush=True)
        if best is None or v>best[0]: best=(v,sel)
    tag=os.environ.get('TAG','x')
    json.dump(best[1],open('fair_%s.json'%tag,'w')); print('BEST %.2f'%best[0])
    