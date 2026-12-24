# 「점화 뇌진탕 덫」(쉐도우 인필트레이터) 노드 가치표 (2026-12-24, 판단값)
# 전제(대곤님 지시: 미확인은 그렇게 된다고 가정): 화염 덫이 점화, 점화된 적에게 뇌진탕이 화염 폭발 투사체를 쏨(물리→화염 100%),
#   폭발 겹침은 곱연산, 화염구 폭발은 흔적 없애기 기폭 장치로 판정. 뇌진탕에 투사체 태그 있음(F371).
# 피해 구성: 화염 약 90%(뇌진탕 화염구·화염 덫), 물리 약 10%(점화 전 뇌진탕). 치명타 투자 없음.
# 1.0.1 반영: 27417 자리는 Explosives Expert, 그 군집의 덫 재사용 회복 소형은 기폭 시간 10% 감소로 취급.
# 척도: 모든 피해 1% 증가 ≈ 0.2.
import re
from graph import N, stats, clean, name
D,F,U='d','f','u'
RULES=[
 (r'Reservation Efficiency of (Herald Skills|Skills|non-Minion Skills)|Meta Skills have \d+% increased Reservation', U, 0.25),
 (r'against Blinded Enemies', D, 0.1),
 (r'Enemies Ignited by you have -\d+% to Fire Resistance', D, 0.8),
 (r'Lightning|Cold', 'x', 0),
 (r'Minion|Companion|Totem|Spell|Cast Speed|Melee|Bow|Crossbow|Spear|Mace|Sword|Axe|Flail|Quarterstaff|Staff|Wand|Sceptre|Shield|Block|Talisman|Unarmed|One Handed|Two Handed|Dual Wield|Bleed|Poison|Shock|Electrocut|Freeze|Frozen|Chill|Warcr|Rage|Glory|Combo|Banner|Curse|Offering|Remnant|Plant|Storm|Shapeshift|Bear|Wolf|Wyvern|Grenade|Ammunition|Reload|Channel|Invocat|Archon|Infusion|Persistent|Command|Strike|Slam|Charm|Thorns|Parry|Armour Break|Break .* Armour|Fully Broken|Daze|Maim|Hinder|Slow|Culling|Cull|Leech|Flask|Critical|Armour|Block|Ward', 'x', 0),
 (r'increased Damage with Hits against (Ignited|Burning)', D, 0.2),
 (r'increased Damage against (Ignited|Burning)', D, 0.18),
 (r'Elemental Damage if you.ve Ignited', D, 0.19),
 (r'increased Damage for each type of Elemental Ailment', D, 0.2),
 (r'increased Elemental Damage', D, 0.19),
 (r'increased Fire Damage', D, 0.19),
 (r'increased Attack Damage', D, 0.2),
 (r'increased (Hazard|Trap) Damage', D, 0.2),
 (r'increased Projectile Damage', D, 0.17),
 (r'^\d+% increased Damage$', D, 0.2),
 (r'increased Damage with Hits', D, 0.19),
 (r'increased (Attack )?Area Damage', D, 0.18),
 (r'Penetrates \d+% Fire Resistance', D, 0.7),
 (r'Penetrates \d+% Elemental Resistances', D, 0.7),
 (r'Gain \d+% of (Physical|Elemental) Damage as Extra Fire', D, 0.7),
 (r'Gain \d+% of Damage as Extra Fire', D, 0.7),
 (r'Flammability Magnitude|chance to Ignite', D, 0.06),
 (r'increased chance to inflict Ailments|increased chance to inflict Elemental Ailments', D, 0.06),
 (r'Ignite Magnitude|Magnitude of Ignite you inflict', D, 0.06),
 (r'Ignites you inflict deal Damage \d+% faster', D, 0.06),
 (r'Ignite Duration', D, 0.02),
 (r'Exposure', D, 0.03),
 (r'Cooldown Recovery Rate', D, 0.2),
 (r'Detonation Time', D, 0.04),
 (r'Surpassing Chance to Rearm|Rearm', D, 0.12),
 (r'Cooldown Use', D, 5.0),
 (r'increased Attack Speed', D, 0.06),
 (r'increased Skill Speed', D, 0.08),
 (r'Area of Effect', D, 0.04),
 (r'Stun Buildup', D, 0.01),
 (r'Physical Damage', D, 0.03),
 (r'Skill Effect Duration', D, 0.01),
 (r'Trap Limit|Hazard Limit', D, 3.0),
 (r'Level of all .*Trap|Level of all Skills|Level of all Fire', D, 6.0),
 (r'Recouped as Life', F, 0.6),
 (r'increased maximum Life', F, 0.5),
 (r'to maximum Life', F, 0.02),
 (r'Life Regeneration|Life Recovery', F, 0.05),
 (r'Deflection', F, 0.1),
 (r'increased Evasion Rating|Evasion Rating and|Evasion Rating /', F, 0.03),
 (r'maximum Energy Shield|Energy Shield Recharge', F, 0.03),
 (r'Ailment Threshold', F, 0.04),
 (r'Movement Speed', U, 0.15),
 (r'Resistance', F, 0.05),
 (r'Spirit', U, 0.3),
 (r'Attribute Requirements', U, 0.3),
 (r'Mana Regeneration|maximum Mana|Mana Cost', F, 0.01),
]
COMPILED=[(re.compile(p,re.I),k,c) for p,k,c in RULES]
MANUAL={
 "Prospero's Pact": (2.5, 0),        # 1.0.1: 이 자리는 Explosives Expert(덫 치명 피해 40%(치명 미투자→작음), 기폭 시간 15% 감소)
 'Primed to Explode': (-10, 0),      # 기폭기 피해 감소 → 금지
 'Avatar of Fire': (4, 0),           # 이미 화염 위주. 전환 효과는 검증 필요 → 보수적
 'Withering Disintegration': (-3, 0),
 'Self Immolation': (-2, -2),
 'Escalating Mayhem': (8, 0), 'Weak Points': (3, 0), 'Dynamism': (6, 0),
 'Distant Dreamer': (3, 0.5), 'Left Hand of Darkness': (3, 0),
 'Jack of all Trades': (5, 0), 'Brute Strength': (1, -0.2),
 'Resolute Technique': (0.5, 0), 'The Spring Hare': (3, 1),
 'Frantic Fighter': (6, 0), 'Killer Instinct': (4.8, 0),
 'Searing Heat': (7, 0), 'Fulmination': (11, 0), 'Firestarter': (15, 0), 'Incendiary': (9, 0),  # 1.0.1 화염 피해·점화 강도 추가분 +1.5 반영
 'Clever Construction': (14, 0), 'Devastating Devices': (1, 0),
 'Thin Ice': (0, 0), 'Finality': (4, 0), 'Spray and Pray': (3, 0), "Solaris' Wrath": (0, 0), 'Flamewalker': (3, 0),
 'Coming Calamity': (3, 0), 'Presence Present': (0, 0), 'Excruciation': (0, 0), 'Fate Finding': (0.5, 0), 'Efficient Inscriptions': (0.5, 0),
 'Stand and Deliver': (1, 0), 'Death from Afar': (3, 0), 'Catalytic Trigger': (10, 0), 'Engineering Enigma': (12, 0),
}
def line_value(line):
    for rx,kind,coef in COMPILED:
        if rx.search(line):
            if kind=='x': return 'x',0.0
            m=re.search(r'(\d+(?:\.\d+)?)',line); num=float(m.group(1)) if m else 1.0
            if coef>=3.0: num=1.0 if not m else min(num,3)
            return kind,coef*num
    return None,0.0
TRAPCDR={'27834','33964','34449','64295'}
def node_values(k):
    nm=name(k)
    if nm in MANUAL: return MANUAL[nm]
    if k in TRAPCDR: return (0.4,0)   # 1.0.1: 기폭 시간 10% 감소로 변경 가정
    d=f=0.0
    for s in N[k].get('stats',[]):
        kind,v=line_value(clean(s))
        if kind in (D,U): d+=v
        elif kind==F: f+=v
    return d,f
