# 양손검 「칼날 무덤」(듀얼리스트 기사) 노드 가치표(판단값). 줄 단위 정규식 + 이름 지정. POE_CLASS=Duelist.
# 피해 가치 단위: 피해 증가 %에 상당하는 판단값. 생존 가치: xb_val과 같은 척도.
import re,sys; sys.path.insert(0,'.')
from plan import *
NAMED={'Throne of Blades':35,'Blademaster':10,'Thrill of the Fight':25,'Glorious Anticipation':12,'Everlasting Glory':10,'Knight of Tarcus':8,
 'Smash':25,'Shattering Blow':18,'Perfect Opportunity':15,'Mauling Stuns':12,'Easy Target':4,'Guided Hand':10,'Initiative':8,'Deadly Flourish':3,
 'Greatsword':6,'Frenetic':12,'The Frenzied Bear':12,'Combat Prowess':6,'Heavy Contact':6,'Press the Advantage':8,'Shockwaves':9,'Breaking Blows':8,
 'Last Stand':6,'Bladekeeper':0,'Blade Capacitor':0,'Blade Transistor':0,'Lead by Example':0,'Rallying Icon':0,'For Honour':0,
 'Giant\'s Blood':-100,'Vaal Pact':-20,'Resolute Technique':-50,'Iron Reflexes':-20,'Eternal Youth':-50,'Chaos Inoculation':-100,'Blood Magic':-50,
 'Unwavering Stance':0,'Primal Hunger':-10,'Tribal Fury':0,'Spirit of Daresso':0,'Heavy Blade':10,'Ripping Blade':8,
 'First Approach':8,'Bolstering Yell':0,'Crushing Fear':0,'Primed to Explode':-50,'Devastation':16}
DMG=[(r'(\d+)% increased Damage with Two Handed Weapons',1.0),(r'Ancestrally Boosted Attacks deal (\d+)% increased Damage',0.5),(r'(\d+)% increased Melee Damage(?! against| while| with Spears| with Hits on)',0.9),
 (r'(\d+)% increased Melee Damage against Heavy Stunned',0.4),(r'(\d+)% increased Attack Damage(?! against| while| if)',0.8),(r'(\d+)% increased Attack Area Damage',0.8),(r'(\d+)% increased Area Damage',0.7),
 (r'(\d+)% increased Physical Damage',0.8),(r'(\d+)% increased Attack Speed(?! while| with One| if| with Swords per)',0.6),(r'(\d+)% increased Skill Speed(?! if| while)',0.6),
 (r'(\d+)% increased Stun Buildup(?! with Critical| if| against enemies within| with Melee)',0.25),(r'(\d+)% increased Stun Buildup with Melee',0.25),
 (r'(\d+)% increased Area of Effect(?! if| for| of)',0.4),(r'(\d+)% increased Area of Effect for Attacks',0.4),(r'(\d+)% increased Glory generation',0.5),
 (r'(\d+)% increased Damage while at least 5 Buried',1.0),(r'(\d+)% increased Damage while a Buried Blade',0.8),(r'\+(\d+) to Buried Blade Limit',2.0),
 (r'(\d+)% increased Damage if you\'ve used a Ready Stance',0.4),(r'(\d+)% increased Accuracy Rating(?! with One| while Dual)',0.08),(r'(\d+)% increased Accuracy Rating with Melee',0.08),
 (r'\+([\d.]+) metres to Melee Strike Range(?! if| with One)',8),(r'(\d+)% increased Damage(?! with| while| if| against| per| for| taken)',0.7),(r'(\d+)% increased Damage if you\'ve Killed',0.4)]
DEF=[(r'(\d+)% increased maximum Life',1.2),(r'Regenerate ([\d.]+)% of maximum Life per second(?! while)',3.0),(r'(\d+)% increased Armour and Evasion Rating(?! while| when| if)',0.06),
 (r'(\d+)% increased Armour$',0.04),(r'(\d+)% increased Evasion Rating$',0.04),(r'(\d+)% increased Stun Threshold(?! while| if| during)',0.03),
 (r'(\d+)% increased (?:Elemental )?Ailment Threshold',0.04),(r'(\d+)% of Damage taken Recouped as Life',0.75),(r'(\d+)% increased Life Recovery rate',0.1),
 (r'(\d+)% increased Flask Life Recovery|(\d+)% increased Life Recovery from Flasks',0.03),(r'\+(\d+) to Strength',0.05),(r'(\d+)% reduced effect of Curses on you',0.06),
 (r'(\d+)% increased Life Regeneration rate',0.04),(r'Life per enemy killed|maximum Life on Kill',0.5),(r'\+(\d+)% to (?:Cold|Fire|Lightning|Chaos) Resistance',0.08),
 (r'(\d+)% reduced Movement Speed Penalty',0.1),(r'(\d+)% increased Movement Speed(?! while| if)',0.4),(r'(\d+)% increased Deflection Rating',0.05),
 (r'Gain Deflection Rating equal to (\d+)%',0.1),(r'(\d+)% increased amount of Life Leeched(?! if)',0.08),(r'(\d+)% increased Armour and Evasion Rating while Leeching',0.04),
 (r'Recover (\d+)% of maximum Life when you Heavy Stun',0.3),(r'(\d+)% of Armour also applies to Elemental',0.1)]
EXCL=re.compile(r'Empowered|Opening Blow|Allies|Ally|Companion|Minion|Totem|Ballista|Shade|Offering|Dual Wield|Parry|Parried|Spell|Banner(?! Skills)|Poison|Ignit|Flammab|Electrocut|Shock|Quiver|Bows?\b|Spear|Mace|Axe|Dagger|Claw|Talisman|Quarterstaff|Flail|Grenade|Crossbow|Projectile|Endurance|Power Charge|Low Life|Blinded|Maimed|Curse(?!s on you)|Mark|Fire Damage|Lightning Damage|Cold Damage|Chaos Damage|Shapeshift|Plant|Energy Shield|Mana|Block|Shield|One Hand|Bleed|Rage|Thorns|Spirit|Charm|Herald|Remnant|Jagged')
def _sum(table,k):
    s=stats(k); tot=0
    for line in s.split(' / '):
        if EXCL.search(line): continue
        for p,w in table:
            m=re.search(p,line)
            if m:
                g=[x for x in m.groups() if x] if m.groups() else []
                v=float(g[0]) if g else 1.0
                tot+=v*w; break
    return tot
def dmgval(k):
    nm=N[k].get('name','')
    if nm in NAMED and (N[k].get('isNotable') or N[k].get('isKeystone')): return NAMED[nm]
    if N[k].get('isKeystone'): return -100
    return _sum(DMG,k)
def defval(k):
    if N[k].get('isKeystone'): return 0
    return _sum(DEF,k)
