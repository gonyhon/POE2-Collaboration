# 식물 주문(오라클) 노드 가치표(판단값). 줄 단위 정규식 + 이름 지정.
# 피해 가치 단위: "모든 피해 1% 증가" ≈ 1에 상당하는 판단값(실제 DPS 배율 아님).
# 딜 구성 가정(엔진 문서 2절): 얽어매기 균열·덩굴(식물 주문 명중) + 성장 폭발(지원 젬이 발동하는 물리 주문, 식물 태그 없음)
#   + 휘감는 덩굴(식물 주문 명중). 피해는 대부분 물리 주문 명중이다.
import re,sys; sys.path.insert(0,'.')
from plan import *
# 이름 지정(노터블·키스톤). 조건부 문구는 충족률을 곱해 낮췄다.
NAMED={
 'Wildsurge Incantation':80,   # 식물 주문 50% 증폭·비용 50% 감소(폭발에는 미적용 추정) → 필수
 'Boundless Growth':45,        # 식물 20% 즉시 과성장 → 폭발 발동 확률
 'Spring Forest':20,           # 플라스크 사용 시 존재 범위 식물 과성장
 'Autumn Forest':14,           # 지속시간 20%(와일드서지 단축 보정) + 물리 20%
 'Return to Nature':16,        # 최근 처치 시 피해 25%(맵), 지속시간 20%
 'Power of the Storm':45,      # 최근 발동한 스킬이 있으면 피해 50% 증가 — 성장 폭발이 상시 발동
 'Cower Before the First Ones':21, # 물리 30% 포함(다른 속성 무관)
 'Deadly Thorns':24,           # 물리 35%
 'Unquenchable Iron':36,       # 물리의 18% 추가 번개(증폭형) — 번개 증가가 없으면 약 +18% 상당이나 저항 적용
 "Night's Bite":24,            # 주문 12% 추가 카오스
 'Everlasting Bloom':8,        # 지속시간 30%
 'Relinquish Your Life':20,     # 21% 추가 카오스, 생명력 비용 53% 증가(위험)
 'Lunar Boon':0,'Hidden Forms':0,
 # 보류·부적합
 'Blood Magic':-60,'Mind Over Matter':0,'Eldritch Battery':-40,'Resolute Technique':-60,'Avatar of Fire':-100,
 'Primal Hunger':-20,'Lord of the Wilds':-30,'Zealot\'s Oath':-20,'Pain Attunement':-10,'Giant\'s Blood':-20,
 'Ancestral Bond':-20,'Unwavering Stance':0,'Scarred Faith':-30,'Bulwark':-10,'Conduit':-10,'Indomitable Will':0,
 'Necromantic Talisman':-30,'Blackflame Covenant':-30,'Whispers of Doom':0,'Ritual Cadence':-20,'Withering Disintegration':-20,
 'Elemental Equilibrium':0,
}
DMG=[
 (r'(\d+)% increased Damage with Plant Skills',0.75),
 (r'^(?:Spells )?Gain (\d+)% of (?:Physical )?Damage as (?:E|e)xtra [A-Za-z ]*Damage(?: of a random Element)?$',2.0),
 (r'(\d+)% increased Spell Damage(?! while| if| with Spells that cost)',0.9),
 (r'(\d+)% increased Spell Area Damage',0.9),
 (r'(\d+)% increased Physical Damage(?! with| while| if| against)',1.0),
 (r'(\d+)% increased Spell Physical Damage',1.0),
 (r'(\d+)% increased Area Damage',0.9),
 (r'(\d+)% increased Damage(?! with| while| if| against| per| for| taken| over)',0.9),
 (r'(\d+)% increased Cast Speed(?! while| if| when| for)',1.1),
 (r'(\d+)% increased Skill Speed(?! if| while)',1.0),
 (r'(\d+)% increased Skill Effect Duration(?! for| of)',0.25),
 (r'(\d+)% increased Skill Effect Duration for Plant Skills',0.3),
 (r'(\d+)% increased Spell Area of Effect|(\d+)% increased Area of Effect for Spells|Spell Skills have (\d+)% increased Area of Effect',0.35),
 (r'(\d+)% increased Area of Effect(?! for Attacks| while| if| of Curses| for Skills used by)',0.3),
 (r'(\d+)% increased Damage with Hits against Rare and Unique',0.5),
 (r'(\d+)% increased Damage with Hits(?! against)',0.9),
 (r'(\d+)% increased Mana Regeneration Rate(?! while)',0.12),
 (r'(\d+)% increased Cost Efficiency(?! of Attacks| of Totems)',0.15),
 (r'(\d+)% increased Mana Cost Efficiency',0.15),
 (r'(\d+)% increased maximum Mana',0.15),
 (r'(\d+)% increased Damage against Enemies with Fully Broken Armour',0.2),
 (r'Break (\d+)% increased Armour',0.08),
 (r'(\d+)% increased Armour Break',0.08),
 (r'(\d+)% increased Damage if you\'ve Killed Recently',0.5),
 (r'(\d+)% increased Spell Damage while',0.4),
 (r'(\d+)% increased Damage while',0.3),
 (r'(\d+)% increased Duration of Elemental Ailments|(\d+)% increased Shock Duration',0.0),
]
DEF=[(r'(\d+)% increased maximum Life',1.2),(r'Regenerate ([\d.]+)% of maximum Life per second(?! while)',3.0),
 (r'(\d+)% increased Armour(?! while| if| and Energy)',0.04),(r'(\d+)% increased Armour and Energy Shield',0.05),(r'(\d+)% increased maximum Energy Shield',0.05),
 (r'(\d+)% increased Stun Threshold(?! while| if| during)',0.03),(r'(\d+)% increased (?:Elemental )?Ailment Threshold',0.04),
 (r'(\d+)% of Damage taken Recouped as Life',0.75),(r'(\d+)% increased Life Recovery rate',0.1),
 (r'(\d+)% increased Life Recovery from Flasks',0.03),(r'(\d+)% reduced effect of Curses on you',0.06),
 (r'(\d+)% increased Life Regeneration rate',0.04),(r'Life per enemy killed|maximum Life on Kill',0.5),
 (r'\+(\d+)% to (?:Cold|Fire|Lightning|Chaos) Resistance',0.08),(r'\+(\d+)% to all Elemental Resistances',0.2),
 (r'(\d+)% reduced Movement Speed Penalty from using Skills',0.2),(r'(\d+)% increased Movement Speed(?! while| if)',0.4),
 (r'(\d+)% increased Block chance',0.05),(r'(\d+)% increased Energy Shield Recharge Rate',0.02),(r'(\d+)% faster start of Energy Shield Recharge',0.02),
 (r'(\d+)% of Damage is taken from Mana before Life',0.5),(r'\+(\d+)% of Armour also applies to Elemental Damage',0.08),(r'Hits against you have (\d+)% reduced Critical Damage Bonus',0.03),(r'(\d+)% increased Mana Recovery',0.0)]
EXCL=re.compile(r'Allies|Ally|Companion|Minion|Totem|Shade|Offering|Empowered|Dual Wield|Parry|Herald|Warcry|Melee|One Hand|Shield|Banner|Glory|Rage|Bleed|Poison|Ignit|Flammab|Electrocut|Shock|Surrounded|Quiver|Bows?\b|Spear|Mace|Sword|Axe|Dagger|Claw|Talisman|Quarterstaff|Flail|Grenade|Crossbow|Frenzy|Endurance|Power Charge|Low Life|Blinded|Maimed|Leeching|Curse(?:d)? Enem|Mark|Fire Damage|Cold Damage|Lightning Damage|Chaos Damage|Critical|Shapeshift|Attack|Projectile|Trap|Hazard|Remnant|Infusion|Archon|Invocation|Command|Channelling|Stealth|Darkness|Sprint|Dodge|Charm|Jewel|Fragment|Buried|Jagged|Martial|Thorns|Wielding|Sigil|Storm Skill|Ward|Volatil|Elemental Damage|Cooldown|Blind|Pin|Corpse|Slam|Strike|Aftershock|Fissure(?! )|Exposure|Unarmed')
def _sum(table,k):
    s=stats(k); tot=0
    for line in s.split(' / '):
        if EXCL.search(line) and not re.search(r'Plant|^(?:Spells )?Gain \d+% of (?:Physical )?Damage as (?:E|e)xtra [A-Za-z ]*Damage(?: of a random Element)?$',line): continue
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
def unmatched(k):
    s=stats(k); out=[]
    for line in s.split(' / '):
        hit=any(re.search(p,line) for p,_ in DMG+DEF)
        if not hit: out.append(line)
    return out
