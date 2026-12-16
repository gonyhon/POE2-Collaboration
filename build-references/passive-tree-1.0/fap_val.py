# 「빙결 접근 플라스마」(용병 젬링) 노드 가치표(판단값, 2026-12-16).
# 피해 비중: 빙결 창(근접 플라스마 3발·파편 소모)이 누적의 약 60~70%, 빙결 사이 원거리 플라스마가 나머지.
# 플라스마: 번개 80%·물리 20%, 파편 폭발: 냉기 100%(범위), 영구 결빙: 냉기 80%(빙결 축적).
import re,sys; sys.path.insert(0,'.')
from plan import *
W_WIN=0.65   # 빙결 창에서만 켜지는 효과
NAMED={'Full Salvo':45,'Heavy Ammunition':30,'Specialised Shots':22,'Lockdown':60*W_WIN,'Thin Ice':50*W_WIN+6,'Heavy Frost':45*W_WIN+6,
 'Rhythm of Ice':14,'Harness the Elements':12,'Exploit':25*W_WIN,'Vile Wounds':33*W_WIN,'Wasting':30*W_WIN,'Biting Frost':6,'Deep Freeze':10,
 'Climate Change':12,'Coming Calamity':18,'Efficient Loading':3,'Rapid Reload':3,'Reusable Ammunition':4,'Power Shots':0,'Utility Ordnance':0,'Trarthan Ingenuity':0,
 'Resolute Technique':-50,'Iron Reflexes':-20,'Vaal Pact':-20,'Eternal Youth':-50,'Chaos Inoculation':-100,'Blood Magic':-50,'Glancing Blows':-5,'Devastation':0}
DMG=[(r'(\d+)% increased Damage with Crossbows',1.0),(r'(\d+)% increased Projectile Damage',0.9),(r'(\d+)% increased Attack Damage(?! against| while| if)',0.8),
 (r'(\d+)% increased Attack Speed(?! while| with One| with Bows| with Quarterstaves| if)',1.25),(r'(\d+)% increased Skill Speed(?! if| while)',1.25),
 (r'(\d+)% increased Attack and Cast Speed with (?:Lightning|Elemental) Skills',1.0),
 (r'(\d+)% increased Lightning Damage',0.5),(r'(\d+)% increased Cold Damage',0.45),(r'(\d+)% increased Elemental Damage with Attacks',0.95),(r'(\d+)% increased Elemental Damage(?! with| while| if)',0.95),
 (r'(\d+)% increased Physical Damage',0.2),(r'(\d+)% increased Freeze Buildup',0.6),(r'(\d+)% increased (?:Chill and )?Freeze Duration on Enemies',0.8),
 (r'(\d+)% increased Damage with Hits against Frozen',W_WIN),(r'(\d+)% increased Damage (?:with Hits )?against Immobilised',W_WIN),(r'(\d+)% increased Immobilisation Buildup',0.3),
 (r'(\d+)% increased Damage with Hits against Enemies affected by (?:Elemental )?Ailments',W_WIN),(r'(\d+)% increased (?:Attack )?Area Damage',0.35),
 (r'(\d+)% increased Damage with Hits against Rare and Unique',0.8),(r'(\d+)% increased Attack Damage against Rare or Unique',0.8),
 (r'Projectiles deal (\d+)% increased Damage with Hits against Enemies within',0.45),(r'Projectiles deal (\d+)% increased Damage with Hits against Enemies further',0.35),
 (r'Penetrates (\d+)% Lightning Resistance',0.3),(r'Penetrates (\d+)% Cold Resistance',0.3),(r'Penetrates (\d+)% of Enemy Elemental',0.45),
 (r'Gain (\d+)% of Elemental Damage as Extra',1.8),(r'Gain (\d+)% of Damage as Extra (?:Cold|Lightning)',2.0),(r'(\d+)% increased Exposure Effect',0.15),
 (r'(\d+)% increased Bolt Speed',0.1),(r'(\d+)% increased Projectile Speed',0.1),(r'(\d+)% increased Accuracy Rating(?! with Melee| while Dual| with One)',0.08),
 (r'(\d+)% increased Crossbow Reload speed',0.1),(r'(\d+)% increased Skill Effect Duration',0.15),(r'(\d+)% increased Damage(?! with| while| if| against| per| for| taken)',0.7)]
DEF=[(r'(\d+)% increased maximum Life',1.2),(r'Regenerate ([\d.]+)% of maximum Life per second(?! while)',3.0),(r'(\d+)% increased Armour and Evasion Rating(?! while| when| if)',0.06),
 (r'(\d+)% increased Armour$',0.04),(r'(\d+)% increased Evasion Rating$',0.04),(r'(\d+)% increased Stun Threshold(?! while| if| during)',0.03),
 (r'(\d+)% increased (?:Elemental )?Ailment Threshold',0.04),(r'(\d+)% of Damage taken Recouped as Life',0.75),(r'(\d+)% increased Life Recovery rate',0.1),
 (r'(\d+)% increased Flask Life Recovery|(\d+)% increased Life Recovery from Flasks',0.03),(r'(\d+)% reduced effect of Curses on you',0.06),
 (r'(\d+)% increased Life Regeneration rate',0.04),(r'Life per enemy killed|maximum Life on Kill',0.5),(r'\+(\d+)% to (?:Cold|Fire|Lightning|Chaos) Resistance',0.08),
 (r'\+(\d+)% to all Elemental Resistances',0.2),(r'(\d+)% reduced Movement Speed Penalty from using Skills',0.35),(r'(\d+)% increased Movement Speed(?! while| if)',0.4),
 (r'(\d+)% increased Deflection Rating',0.05),(r'Gain Deflection Rating equal to (\d+)%',0.1),(r'(\d+)% increased maximum Energy Shield',0.03),
 (r'(\d+)% increased Evasion Rating and maximum Energy Shield',0.05)]
EXCL=re.compile(r'Allies|Ally|Companion|Minion|Totem|Ballista|Shade|Offering|Empowered|Dual Wield|Parry|Parried|Warcry|Melee|One Hand|Two Hand|Shield|Spell|Banner|Glory|Rage|Bleed|Poison|Ignit|Flammab|Electrocut|Surrounded|Readied|Sand Disk|Buried|Quiver|Bows?\b|Spear|Mace|Sword|Axe|Dagger|Claw|Talisman|Quarterstaff|Flail|Grenade|Frenzy|Endurance|Power Charge|Low Life|Low Mana|Blinded|Maimed|Heavy Stunned|Stunned Recently|Leeching|Curse|Mark|Fire Damage|Chaos Damage|Critical|Shapeshift|Plant|Break|Fragment Skill|Trap|Hazard|Herald|Ambush|Stealth|Cast Speed(?! with)|Opening Blow')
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
