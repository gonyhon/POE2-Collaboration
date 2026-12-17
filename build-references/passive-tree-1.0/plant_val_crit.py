# 치명타 식물(오라클 Forced Outcome) 가치표: plant_val 에 치명타 축을 더한다.
# Forced Outcome으로 모든 명중이 치명타 → "최근 치명타" 조건 노드는 상시(가정 C1).
import re,os,sys; sys.path.insert(0,'.')
import plant_val as B
from plan import *
LAM=float(os.environ.get('CRIT_LAM','0.8'))   # 치명타 피해 1% 증가의 가치(피해 1% 증가 대비)
NAMED=dict(B.NAMED)
NAMED.update({'Critical Overload':20*LAM+20*0.9,'Sudden Escalation':25*0.9+8*1.1,'Crashing Wave':35*0.9,
 'Barbaric Strength':35*LAM-2,'Direct Approach':40*LAM,'Calculated Hunter':50*LAM-5,'Cut to the Bone':25*LAM,
 'Exhaust All Power':0,'Erraticism':16*1.1-10*0.5,'Planned Departure':0,'Moment of Truth':0,'Sundering':0,'Stomped':25*LAM})
CRIT=[(r'(\d+)% increased Critical (?:Spell )?Damage Bonus$',LAM),(r'(\d+)% increased Critical Damage Bonus against Stunned',0.5*LAM),
 (r'(\d+)% increased Spell Damage if you\'ve dealt a Critical Hit Recently',0.9),(r'(\d+)% increased Critical Hit Chance(?! for Attacks| against| with)',0.5)]
def dmgval(k):
    nm=N[k].get('name','')
    if nm in NAMED and (N[k].get('isNotable') or N[k].get('isKeystone')): return NAMED[nm]
    if N[k].get('isKeystone'): return -100
    s=stats(k); tot=B._sum(B.DMG,k)
    for line in s.split(' / '):
        for p,w in CRIT:
            m=re.search(p,line)
            if m: tot+=float(m.group(1))*w; break
    return tot
defval=B.defval
