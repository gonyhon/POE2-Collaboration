# 혼합안 가치표(hybval)로 트리 F 주변 R칸 영역 전체를 ILP로 푼다 (2026-12-13)
# 사용: python3 ilp_h.py R timelimit [keep]
import sys, json, collections, pulp
sys.path.insert(0, '.')
import pcst_e, pcst_def, pcst, hybval, os
import re as _re
if os.environ.get('CDR2'):
    hybval.RULES[:]=[(r,k,(c*2 if ('Cooldown Recovery' in r or 'Rearm' in r) else c)) for (r,k,c) in hybval.RULES]
    hybval.COMPILED[:]=[(_re.compile(p,_re.I),k,c) for p,k,c in hybval.RULES]
if os.environ.get('FRZ2'):
    hybval.RULES[:]=[(r,k,(c*2 if 'Freeze' in r else c)) for (r,k,c) in hybval.RULES]
    hybval.MANUAL.update({'Climate Change':(9,0)})
hybval.COMPILED[:]=[(_re.compile(p,_re.I),k,c) for p,k,c in hybval.RULES]
from plan import N, adj, START, name, resolve

R = int(sys.argv[1]) if len(sys.argv) > 1 else 6
TL = int(sys.argv[2]) if len(sys.argv) > 2 else 600
KEEP = len(sys.argv) > 3 and sys.argv[3] == 'keep'
Fset = [str(k) for k in json.load(open('final-lv90-x-free.json'))]
reg = set(Fset); fr = set(Fset)
for _ in range(R):
    nf = set()
    for u in fr:
        for w in adj[u]:
            if w not in reg and N[w].get('classStartIndex') is None and not N[w].get('ascendancyName'):
                nf.add(w)
    reg |= nf; fr = nf
reg.add(START)
val = {v: (hybval.node_values(v)[0] + 0.2 * pcst_def.defval(v)) for v in reg}
arcs = [(u, w) for u in reg for w in adj[u] if w in reg and w != START]
P = pulp.LpProblem('h', pulp.LpMaximize)
x = {v: pulp.LpVariable('x' + v, cat='Binary') for v in reg}
f = {a: pulp.LpVariable('f%s_%s' % a, lowBound=0) for a in arcs}
M = 114
P += pulp.lpSum(val[v] * x[v] for v in reg if v != START) - 0.001 * pulp.lpSum(x.values())
P += x[START] == 1
P += pulp.lpSum(x[v] for v in reg if v != START) <= 113
inn = collections.defaultdict(list); out = collections.defaultdict(list)
for (u, w) in arcs:
    out[u].append(f[(u, w)]); inn[w].append(f[(u, w)])
    P += f[(u, w)] <= M * x[u]; P += f[(u, w)] <= M * x[w]
for v in reg:
    if v == START: continue
    P += pulp.lpSum(inn[v]) - pulp.lpSum(out[v]) == x[v]
for nm in list(pcst.MUST):
    ks = [k for k in resolve(nm) if k in reg]
    if ks: P += pulp.lpSum(x[k] for k in ks) >= 1
if KEEP:
    for k in json.load(open('order-lv90-f.json'))['order'][:30]:
        if str(k) in x: P += x[str(k)] == 1
for nm in os.environ.get('LOCK','').split(','):
    if nm:
        ks=[k for k in resolve(nm) if k in reg]; P += pulp.lpSum(x[k] for k in ks) >= 1
attr = [v for v in reg if N[v].get('isGenericAttribute')]
P += pulp.lpSum(x[v] for v in attr) >= 24
P += pulp.lpSum(pcst_def.defval(v) * x[v] for v in reg if v != START) >= 30
# 초기해 = 트리 F
for v in reg: x[v].setInitialValue(1 if v in Fset else 0)
P.solve(pulp.HiGHS(msg=False, timeLimit=TL, warmStart=True))
sel = [v for v in reg if x[v].value() and x[v].value() > 0.5]
tot = lambda S: (round(sum(hybval.node_values(v)[0] for v in S), 1), round(sum(pcst_def.defval(v) for v in S), 1))
print('region', len(reg), 'status', pulp.LpStatus[P.status])
print('F', tot(Fset), '→ ILP', tot(sel), 'n', len(sel) - 1, 'attr', sum(1 for v in sel if N[v].get('isGenericAttribute')))
add = sorted(name(k) for k in set(sel) - set(Fset) if N[k].get('isNotable') or N[k].get('isKeystone'))
rem = sorted(name(k) for k in set(Fset) - set(sel) if N[k].get('isNotable') or N[k].get('isKeystone'))
print('추가 노터블:', add); print('제거 노터블:', rem)
json.dump(sorted(sel, key=int), open(f'final-lv90-ilp-h-R{R}{os.environ.get('TAG','')}{"-keep" if KEEP else ""}.json', 'w'))
