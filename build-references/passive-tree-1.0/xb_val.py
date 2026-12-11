# 석궁 「빙결 파쇄 사격」 노드 가치표(판단값). 줄 단위 정규식 + 이름 지정.
# 피해 가치 단위: 피해 증가 %에 상당하는 판단값. 생존 가치: pcst_def와 비슷한 척도.
import re,sys; sys.path.insert(0,'.')
from plan import *
NAMED={'Thin Ice':40,'Heavy Frost':12,'Biting Frost':10,'Deep Freeze':14,'Climate Change':10,'Full Salvo':40,'Specialised Shots':22,'Efficient Loading':5,'Rapid Reload':6,'Reusable Ammunition':10,
 'Heavy Ammunition':30,'Lockdown':35,'Vile Wounds':22,'Wasting':20,'Exploit':18,'Harness the Elements':25,
 'Fearful Paralysis':6,'Power Shots':0,'Resolute Technique':-50,'Iron Reflexes':-20,'Vaal Pact':-20,'Eternal Youth':-50,
 'Chaos Inoculation':-100,'Blood Magic':-50,'Glancing Blows':-5,'Utility Ordnance':0,'Trarthan Ingenuity':0}
DMG=[(r'(\d+)% increased Damage with Crossbows',1.0),(r'(\d+)% increased Projectile Damage',0.9),(r'(\d+)% increased Attack Damage(?! against| while| if)',0.8),
 (r'(\d+)% increased Attack Speed(?! while| with One| if)',1.0),(r'(\d+)% increased Skill Speed(?! if| while)',1.0),(r'(\d+)% increased Physical Damage',0.7),
 (r'(\d+)% increased Cold Damage',0.35),(r'(\d+)% increased Freeze Buildup',1.0),(r'(\d+)% increased (?:Chill and )?Freeze Duration on Enemies',0.8),(r'(\d+)% increased Damage with Hits against Frozen',0.8),(r'(\d+)% increased Immobilisation Buildup',0.5),
 (r'(\d+)% increased Elemental Damage with Attacks',0.3),(r'(\d+)% increased Damage with Two Handed Weapons',0.4),(r'(\d+)% increased Bolt Speed',0.2),
 (r'(\d+)% increased Projectile Speed',0.15),(r'(\d+)% increased Accuracy Rating(?! with Melee| while Dual| with One)',0.08),(r'(\d+)% chance to Pierce',0.1),
 (r'(\d+)% increased Crossbow Reload speed',0.15),(r'(\d+)% increased Damage with Hits against Rare and Unique',0.4),(r'(\d+)% increased Magnitude of Chill',0.05),
 (r'Penetrates (\d+)% Cold Resistance',0.3),(r'Penetrate (\d+)% of Enemy Elemental',0.15),(r'(\d+)% increased Damage(?! with| while| if| against| per| for| taken)',0.7)]
DEF=[(r'(\d+)% increased maximum Life',1.2),(r'Regenerate ([\d.]+)% of maximum Life per second(?! while)',3.0),(r'(\d+)% increased Armour and Evasion Rating(?! while| when| if)',0.06),
 (r'(\d+)% increased Armour$',0.04),(r'(\d+)% increased Evasion Rating$',0.04),(r'(\d+)% increased Stun Threshold(?! while| if| during)',0.03),
 (r'(\d+)% increased (?:Elemental )?Ailment Threshold',0.04),(r'(\d+)% of Damage taken Recouped as Life',0.75),(r'(\d+)% increased Life Recovery rate',0.1),
 (r'(\d+)% increased Flask Life Recovery|(\d+)% increased Life Recovery from Flasks',0.03),(r'\+(\d+) to Strength',0.05),(r'(\d+)% reduced effect of Curses on you',0.06),
 (r'(\d+)% increased Life Regeneration rate',0.04),(r'Life per enemy killed|maximum Life on Kill',0.5),(r'\+(\d+)% to (?:Cold|Fire|Lightning|Chaos) Resistance',0.08),
 (r'(\d+)% reduced Movement Speed Penalty from using Skills',0.2),(r'(\d+)% increased Movement Speed(?! while| if)',0.4),(r'(\d+)% increased Deflection Rating',0.05),
 (r'Gain Deflection Rating equal to (\d+)%',0.1),(r'(\d+)% increased Freeze Threshold',0.01)]
EXCL=re.compile(r'Allies|Ally|Companion|Minion|Totem|Ballista|Shade|Offering|Empowered|Dual Wield|Parry|Parried|Herald|Warcry|Melee|One Hand|Shield|Spell|Banner|Glory|Rage|Bleed|Poison|Ignit|Flammab|Electrocut|Shock|Surrounded|Readied|Sand Disk|Buried|Quiver|Bows?\\b|Spear|Mace|Sword|Axe|Dagger|Claw|Talisman|Quarterstaff|Flail|Grenade|Frenzy|Endurance|Power Charge|Low Life|Blinded|Maimed|Heavy Stunned|Stunned Recently|Leeching|Curse|Mark|Fire Damage|Lightning Damage|Chaos Damage|Critical|Shapeshift|Plant|Break|Sand Disk|Fragment Skill')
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
