# G3 (2026-12-19): 대혼란(언 적 원소 저항 반전)·얼음의 심장·압도적인 존재감·화살침 꿰뚫기 반영 재계산
# 사용: python3 ilp_g3.py R timelimit budget defmin defw
import sys, json, collections, re, os, pulp
sys.path.insert(0, '.')
os.environ['NOFIRE']='1'
import pcst_def, pcst, hybval
# --- NOFIRE 가정 적용 (ilp_h.py와 동일) ---
def _nf(r,k,c):
    if r=='increased Cold Damage': return 0.17
    if r==r'Penetrates \d+% Cold Resistance': return 0.77
    if r=='increased Fire Damage': return 0.02
    if r==r'Penetrates \d+% Fire Resistance': return 0.03
    if 'Ignite' in r and 'Ignited|Chilled' not in r: return 0.0
    return c
hybval.RULES[:]=[(r,k,_nf(r,k,c)) for (r,k,c) in hybval.RULES]
i=[j for j,(r,k,c) in enumerate(hybval.RULES) if 'Ignited|Chilled|Frozen' in r][0]
hybval.RULES[i:i+1]=[(r'Elemental Damage if you.ve (Chilled|Frozen)','d',0.19),(r'Elemental Damage if you.ve Ignited','d',0.03)]
hybval.MANUAL.update({'Intense Flames':(0,0),'Primed to Explode':(0,0),'Flamewalker':(0,0),'Cremation':(4,0),'Volcanic Skin':(4.5,1),'Molten Being':(3,0)})
# --- G3 변경 ---
def _g3(r,k,c):
    if 'Penetrates' in r and ('Cold' in r or 'Elemental' in r): return 0.15   # 언 보스엔 무효(대혼란), 얼기 전·맵핑만
    if r=='Exposure': return 0.0
    return c
hybval.RULES[:]=[(r,k,_g3(r,k,c)) for (r,k,c) in hybval.RULES]
NEW=[(r'Enemies .*have -\d+% to (Cold|Elemental|Fire|Lightning) Resistance','d',-0.35),   # 대혼란과 충돌
     (r'ignore non-negative .*Resistances of Frozen','x',0),
     (r'against Enemies with Exposure','x',0),
     (r'Aura.*Magnitude','d',0.06),        # 얼음의 심장·압도적인 존재감 한계치 감소 강화
     (r'Presence Area','u',0.01),
     (r'^\+\d+ to Intelligence$','u',0.1)] # 지능 147(얼음의 심장 19레벨)
hybval.RULES[0:0]=NEW
hybval.COMPILED[:]=[(re.compile(p,re.I),k,c) for p,k,c in hybval.RULES]
hybval.MANUAL.pop('Bond of the Owl',None)
if os.environ.get('FRZ2'):
    hybval.RULES[:]=[(r,k,(c*2 if 'Freeze' in r and c>0 else c)) for (r,k,c) in hybval.RULES]
    hybval.COMPILED[:]=[(re.compile(p,re.I),k,c) for p,k,c in hybval.RULES]
    hybval.MANUAL.update({'Climate Change':(9,0)})   # 성유 후보라 규칙대로(6% 추가 냉기 + 지능)
if os.environ.get('BOSS'):
    # 보스 딜 우선(2026-12-19 대곤님): 맵 전용(처치 시·범위·전령 연쇄)은 낮추고 재사용 회복 2배
    def _b(r,k,c):
        if 'Cooldown Recovery' in r or 'Cooldown Use' in r: return c*2
        if r=='Area of Effect': return 0.01
        if r=='Herald': return 0.0
        if 'Reservation Efficiency' in r and os.environ.get('NORES'): return 0.05
        return c
    hybval.RULES[:]=[(r,k,_b(r,k,c)) for (r,k,c) in hybval.RULES]
    hybval.RULES[0:0]=[(r'on Kill|when you Kill|Enemies you kill','x',0)]
    hybval.COMPILED[:]=[(re.compile(p,re.I),k,c) for p,k,c in hybval.RULES]
    hybval.MANUAL.update({'Catalytic Trigger':(0,0),'Honed Blade':(10,0)})
from plan import N, adj, START, name, resolve
R=int(sys.argv[1]); TL=int(sys.argv[2]); B=int(sys.argv[3]); DMIN=float(sys.argv[4]); DW=float(sys.argv[5])
G2=[str(k) for k in json.load(open('order-lv90-g2.json'))['order']]
reg=set(G2); fr=set(G2)
for _ in range(R):
    nf=set()
    for u in fr:
        for w in adj[u]:
            if w not in reg and N[w].get('classStartIndex') is None and not N[w].get('ascendancyName'): nf.add(w)
    reg|=nf; fr=nf
reg.add(START)
val={v:(hybval.node_values(v)[0]+DW*pcst_def.defval(v)) for v in reg}
arcs=[(u,w) for u in reg for w in adj[u] if w in reg and w!=START]
P=pulp.LpProblem('g3',pulp.LpMaximize)
x={v:pulp.LpVariable('x'+v,cat='Binary') for v in reg}
f={a:pulp.LpVariable('f%s_%s'%a,lowBound=0) for a in arcs}
P+=pulp.lpSum(val[v]*x[v] for v in reg if v!=START)-0.001*pulp.lpSum(x.values())
P+=x[START]==1
P+=pulp.lpSum(x[v] for v in reg if v!=START)<=B
inn=collections.defaultdict(list); out=collections.defaultdict(list)
for (u,w) in arcs:
    out[u].append(f[(u,w)]); inn[w].append(f[(u,w)])
    P+=f[(u,w)]<=(B+1)*x[u]; P+=f[(u,w)]<=(B+1)*x[w]
for v in reg:
    if v!=START: P+=pulp.lpSum(inn[v])-pulp.lpSum(out[v])==x[v]
pcst.MUST=[m for m in pcst.MUST if m!='Heavy Frost']
for nm in list(pcst.MUST):
    ks=[k for k in resolve(nm) if k in reg]
    if ks: P+=pulp.lpSum(x[k] for k in ks)>=1
for _k in os.environ.get('LOCKIDS','').split(','):
    if _k in x: P+=x[_k]==1
attr=[v for v in reg if N[v].get('isGenericAttribute')]
P+=pulp.lpSum(x[v] for v in attr)>=24
P+=pulp.lpSum(pcst_def.defval(v)*x[v] for v in reg if v!=START)>=DMIN
for v in reg: x[v].setInitialValue(1 if v in G2 else 0)
P.solve(pulp.HiGHS(msg=False,timeLimit=TL,warmStart=True))
sel=[v for v in reg if x[v].value() and x[v].value()>0.5]
tot=lambda S:(round(sum(hybval.node_values(v)[0] for v in S if v!=START),1),round(sum(pcst_def.defval(v) for v in S),1))
print('region',len(reg),'status',pulp.LpStatus[P.status],'n',len(sel)-1)
print('G2(새 가치표)',tot(G2),'→ G3',tot(sel))
NT=lambda k:N[k].get('isNotable') or N[k].get('isKeystone')
print('추가:',sorted(name(k) for k in set(sel)-set(G2) if NT(k)))
print('제거:',sorted(name(k) for k in set(G2)-set(sel) if NT(k)))
json.dump(sorted(sel,key=int),open(f"final-g3-b{B}-d{int(DMIN)}{os.environ.get('TAG','')}.json",'w'))
