# 트리 E (2026-12-13): 딜 엔진 기준 가치표 + 넓힌 탐색 영역.
# 근거: build-references/shadow-trap-engine-2026-12-13.md, freeze-amplifiers-2026-12-13.md
# - 보스 딜 ≈ 빙결 횟수 × 소모 횟수 × Icy Blast + 꿰뚫기·파편 상시 딜 → 빙결 축적·냉기 관통 가치 상향
# - 기본 운용이 '은신 없음'으로 바뀜 → 은신 해제 덫 노터블 하향
# - 속성 노드: 민첩·지능은 장비로 보충(대곤님 2026-12-13) → 기존 힘 우선 유지
import sys,json,re,collections,pulp; sys.path.insert(0,'.')
from plan import *
import pcst, pcst_def

# 이름 기준 가치(피해 환산 %, 판단값). 기존 pcst.VAL을 덮어쓴다.
pcst.VAL.update({
 'Exposed to the Cosmos':10,   # 냉기 관통 18%: 얼기 전 명중(빙결 축적)·파편·뇌진탕 충격파 모두
 'Glaciation':11,              # 냉기 관통 18% + 원소 피해 6% 냉기 추가
 'Inescapable Cold':9,         # 빙결 축적 40%
 'Hoarfrost':6,                # Fragment 스킬(동결의 덫) 빙결 축적 25%
 'Biting Frost':7,             # 언 적 받는 냉기 피해 20% 증가(빙결 지속 20% 감소는 4초 창 안에서 손해 작음)
 'Overexposure':4,             # 노출 효과 40%(냉기 노출·서리 폭탄 전제)
 'Brain Freeze':3,             # 냉기 20%, 언 적 냉기 저항 -8%는 Heavy Frost와 겹침
 'From the Shadows':1.5,
})
# 같은 이름이 둘인 노드는 id로 따로 준다.
IDVAL={
 '47994':2,   # Careful Planning(은신 해제 덫) — 은신 몰아치기 때만
 '27417':2,   # Prospero's Pact — 은신 해제 덫, 행운 확률
 '37688':2,   # Devastating Devices — 은신 해제 덫 재무장
}
pcst.SMALL[:0]=[(r'Fragment Skill Freeze Buildup',1.2),(r'Fragment Skill Detonation Time',0.0),
                (r'Cold Penetration|Penetrates \d+% Cold Resistance',1.5),(r'Exposure Effect',0.8)]
pcst.SMALL=[(p,(1.6 if p=='Freeze Buildup' else v)) for p,v in pcst.SMALL]
_orig=pcst.nodeval
def nodeval(k):
    if k in IDVAL: return IDVAL[k]
    return _orig(k)
pcst.nodeval=nodeval

def region(extra_targets, hops=5, pad=1):
    st=json.load(open('stages-123.json')); ref=st['S4A']; reg=set(ref); fr=set(ref)
    for _ in range(hops):
        nf=set()
        for u in fr:
            for w in adj[u]:
                if w not in reg and N[w].get('classStartIndex') is None: nf.add(w)
        reg|=nf; fr=nf
    # 후보 노터블까지 최단 경로와 그 주변 pad칸을 영역에 더한다
    dist,prev=msbfs(list(reg))
    for t in extra_targets:
        for k in resolve(t):
            u=k; path=[]
            while u is not None and u not in reg: path.append(u); u=prev.get(u)
            reg|=set(path)
            fr=set(path)
            for _ in range(pad):
                nf={w for u in fr for w in adj[u] if N[w].get('classStartIndex') is None}
                reg|=nf; fr=nf
    reg.add(START)
    return reg

def solve(budget,dmin,timelimit=600,extra_must=(),targets=()):
    reg=region(targets)
    arcs=[(u,w) for u in reg for w in adj[u] if w in reg and w!=START]
    P=pulp.LpProblem('e',pulp.LpMaximize)
    x={v:pulp.LpVariable('x'+v,cat='Binary') for v in reg}
    f={a:pulp.LpVariable('f%s_%s'%a,lowBound=0) for a in arcs}
    M=budget+1
    dv=pcst_def.dmgval; df=pcst_def.defval
    P+=pulp.lpSum(dv(v)*x[v] for v in reg if v!=START)+0.2*pulp.lpSum(df(v)*x[v] for v in reg if v!=START)-0.001*pulp.lpSum(x.values())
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
    P+=pulp.lpSum(df(v)*x[v] for v in reg if v!=START)>=dmin
    P.solve(pulp.HiGHS(msg=False,timeLimit=timelimit))
    sel=[v for v in reg if x[v].value()>0.5]
    return pulp.LpStatus[P.status],sel,sum(dv(v) for v in sel),sum(df(v) for v in sel),len(reg)

if __name__=='__main__':
    T=['Exposed to the Cosmos','Biting Frost','Inescapable Cold','Hoarfrost','Glaciation','Overexposure','Brain Freeze']
    D=[str(k) for k in json.load(open('final-lv90-d.json'))]
    print('D under new values: dmg %.1f def %.1f'%(sum(pcst_def.dmgval(v) for v in D),sum(pcst_def.defval(v) for v in D)),flush=True)
    s,sel,dm,dfv,nreg=solve(113,30,timelimit=int(sys.argv[1]) if len(sys.argv)>1 else 600,extra_must=('Deep Freeze','Shattering','Paralysed in Fear','Concussive Attack'),targets=T)
    print('E: %s dmg %.1f def %.1f n=%d region=%d'%(s,dm,dfv,len(sel)-1,nreg))
    json.dump({'nodes':sel},open('final-lv90-e.json','w'))
    nd=set(sel)-set(D); od=set(D)-set(sel)
    print('added:',sorted(name(k) for k in nd if N[k].get('isNotable')),' removed:',sorted(name(k) for k in od if N[k].get('isNotable')))
