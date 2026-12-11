import sys,json,re,collections,pulp; sys.path.insert(0,'.')
from plan import *
MUST=['Mindful Awareness','Engineering Enigma','Specialty Sapper','Heavy Frost','Thin Ice','Immaterial','Inner Faith','First Principle of the Hollow','Clever Construction']
VAL={ # damage-equivalent % (judgment) ; defense in comparable "value" units (judgment)
 'Paralysed in Fear':6,'Careful Planning':5,'Weak Points':0,'Assassinate':0,'From the Shadows':1,'Reaping':0,'Nimble Hands':2,'Shadewalk':2,
 'Concussive Attack':5,'Shattering':4,'Echoing Frost':6,'Catalytic Trigger':5,'Harness the Elements':8,'Climate Change':22,
 'Escalating Mayhem':10,'Efficient Contraptions':8,"Nature's Bite":5,'Vile Wounds':7,'Coming Calamity':8,'Wild Storm':5,
 'Endless Blizzard':4,'Exploit the Elements':5,'Wasting':6,'Glaciation':3,'Fate Finding':3,'Exposed to the Cosmos':2,
 'Shimmering':3,'Chakra of Life':4,'Life from Death':3,'First Teachings of the Keeper':5,'The Hollowkeeper':4,'Embracing Frost':3,
 'Chakra of Breathing':4,'Enhanced Reflexes':5,'Spectral Ward':4,'Pure Energy':5,'Escape Velocity':4,'Shadow Dancing':3,
 'The Soul Meridian':4,'Dampening Shield':4,'Melding':4,'Kite Runner':3,'Mystic Stance':2,'Pefected Priming':1,'Delayed Danger':1,
 'Mechanical Genius':2,'Distracted Target':2,'Biting Frost':3,'Unbound Forces':2,'Lucidity':2,'Icebreaker':2,'Slippery Ice':1,
 'Shimmering Mirage':2,'Step Like Mist':2,'Flow Like Water':2,'Life Recoup':0,
}
SMALL=[(r'Trap Cooldown Recovery',1.5),(r'Hazard Damage',2.4),(r'Trap Damage',2.4),(r'increased Cold Damage',2.0),(r'increased Elemental Damage',1.8),
 (r'increased Attack Damage',1.8),(r'Freeze Buildup',0.8),(r'Immobilisation Buildup',0.8),(r'^\d+% increased Cooldown Recovery Rate$',1.5),(r'Rearm',1.5),(r'Evasion Rating / .*Energy Shield',1.0),(r'maximum Life',1.2),
 (r'to any Attribute',0.25),(r'Attack Cold Damage',2.0),(r'Elemental Damage with Attacks',2.0),(r'Herald',0.5)]
def nodeval(k):
    v=N[k]; nm=v.get('name','')
    if nm in VAL: return VAL[nm]
    if v.get('isNotable') or v.get('isKeystone'): return 0
    s=stats(k)
    for pat,val in SMALL:
        if re.search(pat,s): return val
    return 0
def solve(budget, hops=4, timelimit=300, extra_must=()):
    st=json.load(open('stages-123.json'))
    ref=st['S4A']; reg=set(ref); fr=set(ref)
    for _ in range(hops):
        nf=set()
        for u in fr:
            for w in adj[u]:
                if w not in reg and N[w].get('classStartIndex') is None: nf.add(w)
        reg|=nf; fr=nf
    reg.add(START)
    arcs=[(u,w) for u in reg for w in adj[u] if w in reg and w!=START]
    P=pulp.LpProblem('pc',pulp.LpMaximize)
    x={v:pulp.LpVariable('x'+v,cat='Binary') for v in reg}
    f={a:pulp.LpVariable('f%s_%s'%a,lowBound=0) for a in arcs}
    M=budget+1
    P+=pulp.lpSum(nodeval(v)*x[v] for v in reg if v!=START) - 0.001*pulp.lpSum(x.values())
    P+=x[START]==1
    P+=pulp.lpSum(x[v] for v in reg if v!=START)<=budget
    inn=collections.defaultdict(list); out=collections.defaultdict(list)
    for (u,w) in arcs: out[u].append(f[(u,w)]); inn[w].append(f[(u,w)])
    for (u,w) in arcs: P+=f[(u,w)]<=M*x[u]; P+=f[(u,w)]<=M*x[w]
    for v in reg:
        if v==START: continue
        P+=pulp.lpSum(inn[v])-pulp.lpSum(out[v])==x[v]
    for nm in list(MUST)+list(extra_must):
        ks=[k for k in resolve(nm) if k in reg]; P+=pulp.lpSum(x[k] for k in ks)>=1
    # attribute minimum
    attr=[v for v in reg if N[v].get('isGenericAttribute')]
    P+=pulp.lpSum(x[v] for v in attr)>=24
    P.solve(pulp.HiGHS(msg=False,timeLimit=timelimit))
    sel=[v for v in reg if x[v].value()>0.5]
    return pulp.LpStatus[P.status], sel, sum(nodeval(v) for v in sel)
