# Lv90 트리 재계산: 생존 하한(DEF) 조건. pcst.py의 피해 가치표는 그대로 두고, 생존 가치표를 따로 둔다.
import sys,json,re,collections,pulp; sys.path.insert(0,'.')
from plan import *
import pcst
# 생존 가치(판단값). 생명력 회복·위협 대응 위주. 회피/에너지 보호막 소형은 이미 많아 낮게.
DEFN={'Pliable Flesh':6,'Reaping':1,'From the Shadows':1,'Life from Death':3,'Immortal Infamy':4,'Chakra of Life':4,'Mechanical Genius':2,
 'Shimmering Mirage':4,'Abasement':3,'Weary Traveller':3,'Spring Well':3,'Mending Deflection':3,'Icebreaker':2,
 'Chakra of Stability':2,'The Great Boar':2,'High Alert':1,'Mystic Stance':1,'Hale Traveller':2,'Lucidity':1,
 'Shimmering':1,'First Teachings of the Keeper':2,'The Hollowkeeper':2,'Inner Faith':1,'First Principle of the Hollow':1,
 'Enhanced Reflexes':2,'Escape Velocity':1,'Spectral Ward':2,'Pure Energy':2,'Dampening Shield':2,'Melding':2,'Kite Runner':1}
DSMALL=[(r'Recouped as Life',3),(r'Life Regeneration rate',1),(r'Life per enemy killed|maximum Life on Kill',1),
 (r'Life Recovery from Flasks',1),(r'Ailment Threshold',1.5),(r'Stun Threshold',0.8),(r'Freeze Threshold',0.5),
 (r'maximum Life',1.5),(r'Deflection Rating',0.8),(r'Evasion Rating / .*Energy Shield',0.5),(r'^\d+% increased Evasion Rating$',0.5),(r'Elemental Damage taken Recouped',1)]
def defval(k):
    v=N[k]; nm=v.get('name','')
    if nm in DEFN: return DEFN[nm]
    if v.get('isNotable') or v.get('isKeystone'): return 0
    s=stats(k)
    for p,val in DSMALL:
        if re.search(p,s): return val
    return 0
DEFNAMES=set(DEFN)
def dmgval(k):
    nm=N[k].get('name','')
    if nm in DEFNAMES: return 0
    s=stats(k)
    if any(re.search(p,s) for p,_ in DSMALL): return 0
    return pcst.nodeval(k)
def solve(budget,dmin,hops=5,timelimit=240,extra_must=()):
    st=json.load(open('stages-123.json')); ref=st['S4A']; reg=set(ref); fr=set(ref)
    for _ in range(hops):
        nf=set()
        for u in fr:
            for w in adj[u]:
                if w not in reg and N[w].get('classStartIndex') is None: nf.add(w)
        reg|=nf; fr=nf
    reg.add(START)
    arcs=[(u,w) for u in reg for w in adj[u] if w in reg and w!=START]
    P=pulp.LpProblem('d',pulp.LpMaximize)
    x={v:pulp.LpVariable('x'+v,cat='Binary') for v in reg}
    f={a:pulp.LpVariable('f%s_%s'%a,lowBound=0) for a in arcs}
    M=budget+1
    P+=pulp.lpSum(dmgval(v)*x[v] for v in reg if v!=START)+0.2*pulp.lpSum(defval(v)*x[v] for v in reg if v!=START)-0.001*pulp.lpSum(x.values())
    P+=x[START]==1
    P+=pulp.lpSum(x[v] for v in reg if v!=START)<=budget
    inn=collections.defaultdict(list); out=collections.defaultdict(list)
    for (u,w) in arcs: out[u].append(f[(u,w)]); inn[w].append(f[(u,w)])
    for (u,w) in arcs: P+=f[(u,w)]<=M*x[u]; P+=f[(u,w)]<=M*x[w]
    for v in reg:
        if v==START: continue
        P+=pulp.lpSum(inn[v])-pulp.lpSum(out[v])==x[v]
    for nm in list(pcst.MUST)+list(extra_must):
        ks=[k for k in resolve(nm) if k in reg]; P+=pulp.lpSum(x[k] for k in ks)>=1
    attr=[v for v in reg if N[v].get('isGenericAttribute')]
    P+=pulp.lpSum(x[v] for v in attr)>=24
    P+=pulp.lpSum(defval(v)*x[v] for v in reg if v!=START)>=dmin
    P.solve(pulp.HiGHS(msg=False,timeLimit=timelimit))
    sel=[v for v in reg if x[v].value()>0.5]
    return pulp.LpStatus[P.status],sel,sum(dmgval(v) for v in sel),sum(defval(v) for v in sel)
if __name__=='__main__':
    A=[str(k) for k in json.load(open('final-lv90.json'))['A']]
    print('current A: dmg %.1f def %.1f n=%d'%(sum(dmgval(v) for v in A),sum(defval(v) for v in A),len(A)-1))
    res={}
    for d in map(float,sys.argv[1:]):
        s,sel,dm,df=solve(113,d); res[d]=sel
        print('DEF>=%g: %s dmg %.1f def %.1f n=%d'%(d,s,dm,df,len(sel)-1),flush=True)
    json.dump({str(k):v for k,v in res.items()},open('/tmp/defsweep.json','w'))
