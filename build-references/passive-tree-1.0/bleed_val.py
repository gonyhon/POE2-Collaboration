# 「피의 결정 출혈」(용병) 노드 가치표(판단값, 2026-12-16). 출혈은 가장 큰 물리 명중에서, 결정은 남은 출혈 피해에 비례.
# 피해 비중: 빙결 창(근접 플라스마 3발·파편 소모)이 누적의 약 60~70%, 빙결 사이 원거리 플라스마가 나머지.
# 플라스마: 번개 80%·물리 20%, 파편 폭발: 냉기 100%(범위), 영구 결빙: 냉기 80%(빙결 축적).
import re,sys; sys.path.insert(0,'.')
from plan import *
NAMED={'Heavy Ammunition':34,'Specialised Shots':20,'Full Salvo':45,'Giantslayer':27,'Strike Fast':50,'Aggravation':25,'Crimson Assault':-100,
 'Cluster Bombs':0,'Repeating Explosives':0,'Danger Close':0,'Grenadier':0,'Volatile Grenades':0,'Utility Ordnance':-200,'Primed to Explode':-200,'Focused Channel':0,'Guided Hand':0,
 'Trarthan Ingenuity':0,'Power Shots':0,'Resolute Technique':-50,'Iron Reflexes':-20,'Vaal Pact':-20,'Eternal Youth':-50,'Chaos Inoculation':-100,'Blood Magic':-50,'Glancing Blows':-5,'Devastation':0,'Ancestral Bond':-100,'Lockdown':5,'Emergency Aid':0}
DMG=[(r'(\d+)% increased Damage with Crossbows',1.0),(r'(\d+)% increased Projectile Damage',1.0),(r'(\d+)% increased Attack Damage against Bleeding',0.9),(r'(\d+)% increased Attack Damage(?! against| while| if)',1.0),
 (r'(\d+)% increased Physical Damage',1.0),(r'(\d+)% increased Magnitude of Bleeding you inflict(?! with| if)',1.2),(r'(\d+)% increased Bleeding Magnitude',0.6),
 (r'Bleeding you inflict deals damage (\d+)% faster',0.6),(r'(\d+)% increased Bleeding Duration',0.6),(r'(\d+)% increased Damage over Time',0.8),(r'(\d+)% increased Physical Damage over Time',0.9),
 (r'(\d+)% increased (?:Attack )?Area Damage',0.2),(r'(\d+)% increased Attack Speed(?! while| with One| with Bows| with Quarterstaves| if)',0.3),(r'(\d+)% increased Skill Speed(?! if| while)',0.3),
 (r'(\d+)% increased Damage with Hits against Rare and Unique',0.9),(r'(\d+)% increased Attack Damage against Rare or Unique',0.9),
 (r'(\d+)% increased Flask Charges gained|Life Flasks gain ([\d.]+) charges per Second',0.15),(r'(\d+)% increased Damage if you\'ve killed a Bleeding',0.3),
 (r'(\d+)% increased Reload Speed',0.15),(r'(\d+)% increased Crossbow Reload',0.15),
 (r'(\d+)% increased Skill Effect Duration',0.05),(r'(\d+)% increased Damage(?! with| while| if| against| per| for| taken)',0.9)]
DEF=[(r'(\d+)% increased maximum Life',1.8),(r'Regenerate ([\d.]+)% of maximum Life per second(?! while)',3.0),(r'(\d+)% increased Armour and Evasion Rating(?! while| when| if)',0.06),
 (r'(\d+)% increased Armour$',0.04),(r'(\d+)% increased Evasion Rating$',0.04),(r'(\d+)% increased Stun Threshold(?! while| if| during)',0.03),
 (r'(\d+)% increased (?:Elemental )?Ailment Threshold',0.04),(r'(\d+)% of Damage taken Recouped as Life',0.75),(r'(\d+)% increased Life Recovery rate',0.1),
 (r'(\d+)% increased Flask Life Recovery|(\d+)% increased Life Recovery from Flasks',0.03),(r'(\d+)% reduced effect of Curses on you',0.06),
 (r'(\d+)% increased Life Regeneration rate',0.04),(r'Life per enemy killed|maximum Life on Kill',0.5),(r'\+(\d+)% to (?:Cold|Fire|Lightning|Chaos) Resistance',0.08),
 (r'\+(\d+)% to all Elemental Resistances',0.2),(r'(\d+)% reduced Movement Speed Penalty from using Skills',0.35),(r'(\d+)% increased Movement Speed(?! while| if)',0.4),
 (r'(\d+)% increased Deflection Rating',0.05),(r'Gain Deflection Rating equal to (\d+)%',0.1),(r'(\d+)% increased maximum Energy Shield',0.03),
 (r'(\d+)% increased Evasion Rating and maximum Energy Shield',0.05)]
EXCL=re.compile(r'Allies|Ally|Companion|Minion|Ballista Crit|Shade|Offering|Empowered|Dual Wield|Parry|Parried|Warcry|Melee|One Hand|Two Hand|Shield|Spell|Banner|Glory|Rage|Poison|Ignit|Flammab|Electrocut|Surrounded|Readied|Sand Disk|Buried|Quiver|Bows?\b|Spear|Mace|Sword|Axe|Dagger|Claw|Talisman|Quarterstaff|Flail|Grenade|Frenzy|Endurance|Power Charge|Low Life|Low Mana|Blinded|Maimed|Heavy Stunned|Stunned Recently|Leeching|Curse|Mark|Fire Damage|Chaos Damage|Critical|Shapeshift|Plant|Break|Fragment Skill|Trap|Hazard|Herald|Ambush|Stealth|Cast Speed(?! with)|Opening Blow')
def _sum(table,k):
    s=stats(k); tot=0
    for line in s.split(' / '):
        if EXCL.search(line) and not re.search(r'Attack and Cast Speed with (?:Lightning|Elemental) Skills',line): continue
        for p,w in table:
            m=re.search(p,line)
            if m:
                g=[x for x in m.groups() if x] if m.groups() else []
                v=float(g[0]) if g else 1.0
                tot+=v*w; break
    return tot
def dmgval(k):
    nm=N[k].get('name','')
    if N[k].get('isJewelSocket'): return 12
    if nm in NAMED and (N[k].get('isNotable') or N[k].get('isKeystone')): return NAMED[nm]
    if N[k].get('isKeystone'): return -100
    return _sum(DMG,k)
def defval(k):
    if N[k].get('isKeystone'): return 0
    return _sum(DEF,k)
