# 화염 빌드 생존 가치표(2026-12-24, 판단값): 회피 위주 + 에쉴 보조 + 생명력 확보(약점 보완)
# 지능 요구가 줄어 속성 노드는 힘(+2 생명력/힘) 위주로 배분한다고 가정 → 속성 노드 1개 ≈ 생명력 +10.
import re
from graph import N, stats
EXCL=re.compile(r'Minion|Shade|Companion|Offering|Remnant|Ally|Allies|Spell|Mana Cost|Sprinting|Focus|Helmet|Body Armour|Curse|Poison|Impale|Decay|Archon|Light Radius|Armour(?! and Evasion)')
RULES=[
 (r'(\d+)% increased maximum Life', 1.2),
 (r'\+(\d+) to maximum Life', 0.05),
 (r'(\d+)% of Damage [Tt]aken Recouped as Life', 0.45),
 (r'(\d+)% of (?:Physical|Elemental) Damage taken Recouped as Life', 0.15),
 (r'(\d+)% increased speed of Recoup', 0.04),
 (r'Recover (\d+)% of maximum Life on Kill', 1.0),
 (r'(\d+)% increased Life Recovery rate', 0.06),
 (r'(\d+)% increased Life Regeneration rate', 0.02),
 (r'(\d+)% increased Life Recovery from Flasks', 0.03),
 (r'(\d+)% increased Evasion Rating if|(\d+)% increased Evasion Rating while|(\d+)% increased Evasion Rating when', 0.03),
 (r'(\d+)% increased Evasion Rating', 0.06),
 (r'(\d+)% increased Deflection Rating', 0.06),
 (r'Deflection Rating equal to (\d+)%', 0.15),
 (r'(\d+)% increased maximum Energy Shield', 0.025),
 (r'(\d+)% faster start of Energy Shield Recharge', 0.02),
 (r'(\d+)% increased (?:Elemental )?Ailment Threshold|to your Ailment Threshold', 0.02),
 (r'\+(\d+)% to all Elemental Resistances', 0.15),
 (r'\+(\d+)% to (?:Fire|Cold|Lightning|Chaos) Resistance', 0.06),
 (r'(\d+)% increased Stun Threshold|to your Stun Threshold', 0.01),
 (r'(\d+)% increased Movement Speed', 0.2),
]
MANUAL={'Pliable Flesh':4.6,'Flow of Life':4.8,'Infused Flesh':5.5,'Chakra of Life':4.2,'Immortal Infamy':2.6,'Reaping':1.3,'Life from Death':3,
 'Endured Suffering':1.8,'Taut Flesh':3,'Loose Flesh':3,'Glazed Flesh':1.8,'Blood Transfusion':0.3,'Adverse Growth':-1,'Apostle of Decay':-3,
 'Mindful Awareness':2.0,'Inner Faith':2.0,'First Principle of the Hollow':1.8,'Escape Velocity':2.4,'High Alert':1.5,'Heavy Buffer':0.6,'Patient Barrier':0.8}
def fdef(k):
    v=N[k]; nm=v.get('name','')
    if nm in MANUAL and (v.get('isNotable') or v.get('isKeystone')): return MANUAL[nm]
    if v.get('isKeystone'): return 0
    if v.get('isGenericAttribute'): return 0.5
    tot=0
    for line in v.get('stats',[]):
        line=re.sub(r'\[([^\]|]+\|)?([^\]]+)\]',r'\2',line)
        if EXCL.search(line): continue
        for p,w in RULES:
            m=re.search(p,line)
            if m:
                g=[x for x in m.groups() if x]; tot+=(float(g[0]) if g else 1)*w; break
    return tot
