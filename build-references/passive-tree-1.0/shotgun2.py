# 점화 뇌진탕 덫 「투사체 폭발」 중심 트리 ILP v2 (2026-12-24)
# v1 대비: 투사체 폭발 = 공격·범위·투사체 태그, 물리→화염 전환은 수정치 전(PoB 코드) → 전역 물리 0.
# 투사체 피해·범위 피해 0.25로, 효과 범위 0.2로 올림. 추가 투사체·점화 관련 투사체 노드 추가.
# 피해 = 한 번에 겹치는 타격 수 × 타격당 피해 (F374: 겹친 폭발은 모두 들어감, 개수에 비례).
# 단위: 가치 1 ≈ 보스 피해 1% 더(판단). 관통·인화성·생명력 회수는 상한이 있는 변수로 처리.
import sys,os,re,json,collections,pulp; sys.path.insert(0,'.')
from plan import *
import fdef
cl=lambda s: re.sub(r'\[([^\]|]+\|)?([^\]]+)\]',r'\2',s)
X=re.compile(r'Minion|Companion|Totem|Spell|Cast Speed|Melee|Bow|Crossbow|Spear|Mace|Sword|Axe|Flail|Quarterstaff|Wand|Sceptre|Shield|Block|Talisman|Unarmed|One Hand|Two Hand|Dual Wield|Bleed|Poison|Shock|Electrocut|Freeze|Frozen|Chill|Cold|Lightning|Chaos|Warcr|Rage|Glory|Combo|Banner|Curse|Offering|Remnant|Plant|Storm|Shapeshift|Grenade|Ammunition|Reload|Channel|Invocat|Archon|Infusion|Persistent|Command|Strike|Slam|Charm|Thorns|Parry|Armour Break|Fully Broken|Daze|Maim|Hinder|Pin|Cull|Leech|Critical|Impale|Herald|Ambush|Stealth|Shade|Mark|Fragment|Ice Crystal|Sand Disk|Buried|Quiver|Dagger|Undead|Demon|Beast|Construct|Frenzy|Endurance|Power Charge|Low Mana|Low Life|Surrounded|Readied|Ready Stance|Empowered|Heavy Stunned|Blinded|while moving|Sprinting|Life Flask|Mana Flask|if you.ve consumed')
D=[ # (패턴, 가중치/숫자1)
 (r'Enemies Ignited by you have -(\d+)% to Fire Resistance',1.2),
 (r'Gain (\d+)% of (?:Elemental |Physical )?Damage as Extra Fire',1.0),
 (r'(\d+)% increased Damage for each Hazard triggered',0.24),
 (r'(\d+)% increased Damage if you.ve Triggered a Skill Recently',0.15),
 (r'(\d+)% increased Damage with Hits against (?:Ignited|Burning)',0.25),
 (r'(\d+)% increased Damage with Hits against Enemies affected by (?:Elemental )?Ailments',0.25),
 (r'(\d+)% increased Elemental Damage if you.ve Ignited',0.25),
 (r'(\d+)% increased Damage for each type of Elemental Ailment',0.25),
 (r'(\d+)% increased Damage with Hits against Rare and Unique',0.12),
 (r'(\d+)% increased Attack Damage against Rare or Unique',0.12),
 (r'(\d+)% increased Damage with Hits against Enemies that are on Low Life',0.05),
 (r'(\d+)% increased Attack Damage while on Full Life',0.15),
 (r'(\d+)% increased (?:Fire|Elemental|Trap|Hazard) Damage$',0.25),
 (r'(\d+)% increased Elemental Damage with Attacks',0.25),
 (r'(\d+)% increased Attack Damage$',0.25),
 (r'(\d+)% increased Damage$',0.25),
 (r'(\d+)% increased (?:Attack )?Area Damage',0.25),
 (r'(\d+)% increased Projectile Damage$',0.25),
 (r'(\d+)% increased Physical Damage$',0.0),
 # 샷건: 겹치는 타격 수
 (r'\+(\d+)% Surpassing chance to fire an additional Projectile',0.3),
 (r'Projectiles have (\d+)% chance to Chain an additional time from terrain',0.08),
 (r'(\d+)% increased (?:Hazard )?Area of Effect(?: for Attacks)?$',0.2),
 (r'^Skills fire an additional Projectile$',25.0),
 (r'(\d+)% increased Area of Effect for Attacks per Enemy you.ve Ignited',0.08),
 (r'^Attack Damage Penetrates (\d+)% of Enemy Elemental',0.6),
 (r'Projectiles deal (\d+)% increased Damage with Hits against Enemies further',0.12),
 (r'(\d+)% increased Elemental Damage with Attack Skills if you.ve used a Flask',0.15),
 (r'(\d+)% more Area of Effect of Ground Surfaces',0.1),
 (r'(\d+)% increased Area of Effect if you.ve Killed Recently',0.08),
 (r'Detonator skills have (\d+)% increased Area of Effect',0.15),
 (r'(?:Traps|Hazards) have (\d+)% Surpassing Chance to Rearm',0.25),
 (r'(\d+)% increased Cooldown Recovery Rate',float(os.environ.get('CDRW',0.3))),
 (r'(\d+)% (?:reduced|increased) Trap Detonation Time',0.05),
 (r'(\d+)% increased Exposure Effect',0.05),
 (r'(\d+)% increased Attack Speed$',0.05),
 (r'(\d+)% increased Skill Speed$',0.08),
 (r'(\d+)% increased Presence Area of Effect',0.03),
 (r'(\d+)% increased Skill Effect Duration',0.01),
 (r'(\d+)% increased Duration of Damaging Ailments|Ignite Duration',0.01),
]
MAN={'Clever Construction':22,'Engineering Enigma':6,'Catalytic Trigger':8,"Prospero's Pact":0,'Devastating Devices':1,'Careful Planning':float(os.environ.get('CPV',4.9)),"Explosives Expert":1,
 'Escalating Mayhem':12,'Dynamism':6,'Killer Instinct':6,'Spray and Pray':4,'Finality':3,'Flamewalker':3,'Presence Present':0,'Thin Ice':0,'Avatar of Fire':float(__import__('os').environ.get('AOF',-20)),'Primed to Explode':-30,
 'Withering Disintegration':-10,'Self Immolation':-5,'Coming Calamity':float(__import__('os').environ.get('CCAL',0)),'Eternal Youth':0,'Heartstopper':0,'Jack of all Trades':5,'First Approach':2,'Chakra of Impact':5}
PEN=re.compile(r'Penetrates (\d+)% (?:Fire Resistance|Elemental Resistances|of Enemy Elemental Resistances)')
FLM=re.compile(r'(\d+)% increased (?:Flammability Magnitude|chance to inflict Ailments(?! against Rare)|chance to inflict Ailments against Rare or Unique)')
REC=re.compile(r'(\d+)% of Damage [Tt]aken Recouped as Life')
CRIT=bool(os.environ.get('CRIT')); CW=float(os.environ.get('CW',0.144))
CRD=re.compile(r'^(\d+)% increased Critical Damage Bonus$')
CRU=re.compile(r'(\d+)% increased Critical Damage Bonus against Unique')
CRC=re.compile(r'^(\d+)% reduced Critical Hit Chance$')
if CRIT: MAN.update({"Prospero's Pact":7,'Pefected Priming':8})
KDEF={'Eternal Youth':float(os.environ.get('EY',0)),'Heartstopper':float(os.environ.get('HS',0))}
NEW=os.environ.get('TREEDATA','').endswith('1.0.1-pob.json')
TRAPCDR=set() if NEW else {'33964','64295'}  # 12/24 사용자 확인: 교묘한 구조물 왼쪽 2개만 기폭 시간 10%, 오른쪽 27834·34449는 덫 회복 10% 유지
def q(k):
    v=N[k]; nm=v.get('name',''); d=pen=flm=rec=0.0
    if k in TRAPCDR: return 0.5,0,0,0
    if k=='47994': return 0,0,0,0  # 쉐도우판 Careful Planning(은신 매복 전용)
    if nm in MAN and (v.get('isNotable') or v.get('isKeystone')): d=MAN[nm]
    elif v.get('isKeystone'): return -50,0,0,0
    else:
        for s in v.get('stats',[]):
            s=cl(s)
            m=PEN.search(s)
            if m: pen+=float(m.group(1)); continue
            if CRIT:
                m=CRD.search(s)
                if m: d+=float(m.group(1))*CW; continue
                m=CRU.search(s)
                if m: d+=float(m.group(1))*CW*0.5; continue
                m=CRC.search(s)
                if m: d+=-float(m.group(1))*CW*1.3; continue
            m=FLM.search(s)
            if m: flm+=float(m.group(1)); continue
            m=REC.search(s)
            if m: rec+=float(m.group(1)); continue
            if X.search(s): continue
            for p,w in D:
                m=re.search(p,s)
                if m:
                    g=[x for x in m.groups() if x]; d+=(float(g[0]) if g else 1)*w; break
    if nm=='Firestarter' and v.get('isNotable') and not NEW: d+=12  # 1.0.1 원문 -15%(트리 데이터는 -5%)
    return d,pen,flm,rec
def dv(k):
    v=N[k]
    if v.get('name') in KDEF: return KDEF[v.get('name')]
    if v.get('isGenericAttribute'): return 0.4
    s=' / '.join(cl(x) for x in v.get('stats',[]))
    if REC.search(s): # 회수는 상한 변수로 따로
        base=fdef.fdef(k)-0.45*sum(float(x) for x in REC.findall(s)); return max(base,0)
    return fdef.fdef(k)
if __name__=='__main__':
    B=int(sys.argv[1]); MAXD=int(sys.argv[2]); TL=int(sys.argv[3]); LAM=float(os.environ.get('LAM',0.5))
    Q={k:q(k) for k in N}; DV={k:dv(k) for k in N}
    dist,prev=msbfs([START]); reg={START}
    for k,v in N.items():
        if k in dist and dist[k]<=MAXD and (v.get('isNotable') or v.get('isJewelSocket') or v.get('isKeystone')):
            d,p,f,r=Q[k]
            if d+0.6*p+0.05*f>=3 or DV[k]+0.45*r>=2 or (v.get('isJewelSocket') and dist[k]<=MAXD-6):
                u=k
                while u is not None: reg.add(u); u=prev[u]
    if os.environ.get('SEED'):
        for fn in os.environ['SEED'].split(','): reg|=set(json.load(open(fn)))
    fr=set(reg)
    nf={w for u in fr for w in adj[u] if w not in reg and N[w].get('classStartIndex') is None}; reg|=nf
    arcs=[(u,w) for u in reg for w in adj[u] if w in reg and w!=START]
    P=pulp.LpProblem('s',pulp.LpMaximize)
    x={v:pulp.LpVariable('x'+v,cat='Binary') for v in reg}
    f={a:pulp.LpVariable('f%s_%s'%a,lowBound=0) for a in arcs}
    pc=pulp.LpVariable('pc',0,float(os.environ.get('PENCAP',20))); fc=pulp.LpVariable('fc',0,250); rc=pulp.LpVariable('rc',0,60)
    P+=pc<=pulp.lpSum(Q[v][1]*x[v] for v in reg); P+=fc<=pulp.lpSum(Q[v][2]*x[v] for v in reg); P+=rc<=pulp.lpSum(Q[v][3]*x[v] for v in reg)
    JW=float(os.environ.get('JW',4.0)); FLW=float(os.environ.get('FLW',0.05))
    dm=pulp.lpSum((JW if N[v].get('isJewelSocket') else Q[v][0])*x[v] for v in reg if v!=START)+0.6*pc+FLW*fc
    df=pulp.lpSum(DV[v]*x[v] for v in reg if v!=START)+0.45*rc
    P+=dm+LAM*df-0.001*pulp.lpSum(x.values())
    P+=x[START]==1; P+=pulp.lpSum(x[v] for v in reg if v!=START)<=B
    inn=collections.defaultdict(list); out=collections.defaultdict(list)
    for (u,w) in arcs:
        out[u].append(f[(u,w)]); inn[w].append(f[(u,w)]); P+=f[(u,w)]<=(B+1)*x[u]; P+=f[(u,w)]<=(B+1)*x[w]
    for v in reg:
        if v!=START: P+=pulp.lpSum(inn[v])-pulp.lpSum(out[v])==x[v]
    if os.environ.get('DMIN'): P+=df>=float(os.environ['DMIN'])
    for nm in [m for m in os.environ.get('MUST','').split(',') if m]:
        ks=[k for k in resolve(nm) if k in reg]; P+=pulp.lpSum(x[k] for k in ks)>=1
    P.solve(pulp.HiGHS(msg=False,timeLimit=TL))
    sel=[v for v in reg if x[v].value() and x[v].value()>0.5]
    print('region',len(reg),pulp.LpStatus[P.status],'n',len(sel)-1,'dmg',round(pulp.value(dm),1),'def',round(pulp.value(df),1),'pen',sum(Q[v][1] for v in sel),'flam',sum(Q[v][2] for v in sel),'recoup',sum(Q[v][3] for v in sel),'attr',sum(1 for v in sel if N[v].get('isGenericAttribute')),'jewel',sum(1 for v in sel if N[v].get('isJewelSocket')))
    print('notables:',sorted(name(k) for k in sel if N[k].get('isNotable') or N[k].get('isKeystone')))
    json.dump(sorted(sel,key=int),open(os.environ.get('OUT','/tmp/sg.json'),'w'))
