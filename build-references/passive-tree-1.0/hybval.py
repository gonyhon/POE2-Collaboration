# 혼합안(냉기 엔진 + 화염층) 노드 가치표: 모든 문구 줄을 규칙으로 분류 (2026-12-13)
# 값 = 문구 숫자 1당 가치(피해 환산, 판단값). 척도: 모든 피해 1% 증가 ≈ 0.2.
# 피해 구성 가정: 덫(공격·명중·위해 요소·대부분 범위), 냉기 약 55%, 화염 약 35%, 카오스·물리 약 10%.
import re, json
from graph import N, stats, clean, name

D = 'd'   # 피해
F = 'f'   # 생존
U = 'u'   # 운용(정신력·이동·속성 요구)
RULES = [
 (r'Fragment Skills fire \d+ additional Projectiles', D, 1.5),
 (r'Gain \d+% of (Cold|Elemental) [Dd]amage as Extra Lightning', D, 0.8),
 (r'^Gain \d+% of Damage as Extra Lightning Damage$', D, 0.8),
 (r'Reservation Efficiency of (Herald Skills|Skills|non-Minion Skills)|Meta Skills have \d+% increased Reservation', U, 0.25),
 (r'Mark Skills|Effect of your Mark', D, 0.08),
 (r'Enemies you Mark take \d+% increased Damage', D, 0.2),
 (r'against Blinded Enemies', D, 0.1),
 (r'Accuracy Rating', D, 0.01),
 (r'Lightning', 'x', 0),
 # --- 무시(이 빌드와 무관) : 먼저 걸러서 다른 규칙에 잘못 걸리지 않게 ---
 (r'Minion|Companion|Totem|Spell|Cast Speed|Melee|Bow|Crossbow|Spear|Mace|Sword|Axe|Flail|Quarterstaff|Staff|Wand|Sceptre|Shield|Block|Talisman|Unarmed|One Handed|Two Handed|Dual Wield|Projectile|Bleed|Poison|Shock|Electrocut|Warcr|Rage|Glory|Combo|Banner|Curse|Offering|Remnant|Plant|Storm|Shapeshift|Bear|Wolf|Wyvern|Grenade|Ammunition|Reload|Channel|Invocat|Archon|Infusion|Persistent|Totem|Command|Strike|Slam|Charm|Thorns|Parry|Armour Break|Break .* Armour|Fully Broken|Daze|Maim|Hinder|Slow|Culling|Cull|Life Leech|Leech|Mana Leech|Energy Shield Leech|Flask|Critical|Armour|Stun Threshold|Block|Ward', 'x', 0),
 # --- 피해 ---
 (r'increased Damage for each type of Elemental Ailment', D, 0.4),
 (r'Elemental Damage if you.ve (Ignited|Chilled|Frozen)', D, 0.19),
 (r'increased Elemental Damage', D, 0.19),
 (r'increased Attack Damage', D, 0.2),
 (r'increased (Hazard|Trap) Damage', D, 0.2),
 (r'increased Damage with Hits against Frozen', D, 0.1),
 (r'increased Damage against (Frozen|Chilled|Ignited)', D, 0.1),
 (r'^\d+% increased Damage$', D, 0.2),
 (r'increased Damage with Hits', D, 0.19),
 (r'increased (Attack )?Area Damage', D, 0.15),
 (r'increased Cold Damage', D, 0.11),
 (r'increased Fire Damage', D, 0.07),
 (r'increased Chaos Damage', D, 0.01),
 (r'Penetrates \d+% Cold Resistance', D, 0.5),
 (r'Penetrates \d+% Fire Resistance', D, 0.12),
 (r'Penetrates \d+% Elemental Resistances', D, 0.6),
 (r'Gain \d+% of (Cold|Elemental) Damage as Extra (Cold|Fire)', D, 0.7),
 (r'Gain \d+% of Damage as Extra (Cold|Fire)', D, 0.7),
 (r'Freeze Buildup', D, 0.08),
 (r'Immobilisation Buildup', D, 0.04),
 (r'Ignite Magnitude|Magnitude of Ignite you inflict', D, 0.03),
 (r'Flammability Magnitude|chance to Ignite', D, 0.01),
 (r'increased chance to inflict Ailments', D, 0.04),
 (r'Magnitude of Chill you inflict|Chill Duration on Enemies', D, 0.01),
 (r'Exposure', D, 0.02),
 (r'Elemental Ailment', D, 0.02),
 (r'Cooldown Recovery Rate', D, 0.25),
 (r'Surpassing Chance to Rearm|Rearm', D, 0.12),
 (r'Cooldown Use', D, 5.0),
 (r'increased Attack Speed', D, 0.08),
 (r'increased Skill Speed', D, 0.1),
 (r'Area of Effect', D, 0.03),
 (r'Herald', D, 0.02),
 (r'Stun Buildup', D, 0.005),
 (r'Physical Damage', D, 0.01),
 (r'Skill Effect Duration', D, 0.01),
 (r'Trap Limit|Hazard Limit', D, 3.0),
 (r'Level of all .*Trap|Level of all Skills', D, 6.0),
 # --- 생존 ---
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
COMPILED = [(re.compile(p, re.I), k, c) for p, k, c in RULES]

# 수동 판정(문구 규칙만으로 가치가 틀어지는 노드). 이름 기준.
MANUAL = {  # (피해, 생존) — 전문을 읽고 직접 정한 값
 'Escalating Mayhem': (10, 0),            # 상한 50% 증가, 위해 요소 상시 발동
 'Weak Points': (6.2, 0),                 # 꿰뚫기 추출 16% + 피해 상태이상(점화·다트 중독) 16% 거의 상시, 지속 10%
 'Dynamism': (6.0, 0),                    # 40% 증가 if 스킬을 발동시킴: Dart Traps 발동으로 상시 추정(검증 필요) → 75%만 반영
 'Distant Dreamer': (3.5, 0.5),           # 모든 피해 5% 카오스 추가
 'Left Hand of Darkness': (3.5, 0),       # 공격 피해 5% 카오스 추가
 'Rhythm of Ice': (8.2, 0),               # 냉기 20% + 보스 빙결 소모 +1회 확률(몬스터 강도당 5%) → Icy Blast 약 +20%
 'Shattering Claws': (1.0, 0),            # 파편 20% 재폭발
 'Avalanche': (1.5, 0),                   # 파편 투사체 +1
 'Brute Strength': (1.0, -0.2),           # 힘 약 100 → 6~7% 증가
 'Jack of all Trades': (5.0, 0),          # 최저 속성(민첩·지능 약 120) → 약 48% 증가? 보수적으로 25%
 'Primed to Explode': (-10, 0),           # 기폭기(화염 덫) 피해 80% 감소 → 금지
 'Avatar of Fire': (-50, 0),              # 냉기 엔진 붕괴
 'Withering Disintegration': (-3, 0),     # 지속 피해 불가 → 점화 상실
 'Self Immolation': (-2, -2),
 'Marked for Death': (2, 0),              # 징표 대상 컬링
 'Unsight': (0, 1),
 'Resolute Technique': (0.5, 0),
 'The Spring Hare': (3, 1),               # 명중 피해 20% 행운
 'Pefected Priming': (0.5, 0),            # 치명타 투자 없음
 'Perfect Opportunity': (0.5, 0), 'Easy Target': (0, 0), 'Heavy Contact': (0.5, 0),
 'Endless Blizzard': (2, 0),              # 냉기 스킬 +1레벨(동결의 덫·징표·전령)
 'Dark Entries': (0, 0),
 "Prospero's Pact": (2, 0),               # 은신 몰아치기 전용
 'Paralysed in Fear': (5, 0),
 'Polymathy': (0.5, 0),

 # 상위 노드 전문 검토 후 조건 충족률 반영(판단)
 'Climate Change': (6, 0),          # 언 대상에게만(보스 빙결 비율 약 35%) 냉기 25% 화염 추가 + 축적
 'Frantic Fighter': (6, 0), 'Killer Instinct': (4.8, 0),   # 포위 시 / 생명력 가득 시(ES 덕에 약 60% 추정)
 'Hail': (0, 0), 'Danger Close': (0.1, 0), 'Flamewalker': (1, 0), "Lunaris' Despair": (0, 0), "Solaris' Wrath": (0, 0),
 'Frostwalker': (0.5, 0), 'Flare': (0, 0), 'Last Stand': (1, 0), 'Finality': (4, 0), 'Spray and Pray': (4, 0),
 'Glaciation': (8, 0), 'Catalytic Trigger': (4, 0), 'Honed Blade': (8, 0), 'Giantslayer': (5.5, 0), 'Locked On': (4.5, 0),
 'Cremation': (6, 0), 'Presence Present': (2, 0), 'Volcanic Skin': (5.6, 1), 'Battle Dance': (3, 0),
 'Piercing Ice': (4, 0), 'Breath of Ice': (4, 0), 'Storm Swell': (4, 0), 'Primal Sundering': (5, 0),
 'Intense Flames': (5.6, 0), 'Hoarfrost': (4, 0), 'Efficient Inscriptions': (0, 0), 'Bond of the Owl': (4.2, 0),
 'Molten Being': (3.5, 0),
}

def line_value(line):
    for rx, kind, coef in COMPILED:
        if rx.search(line):
            if kind == 'x':
                return 'x', 0.0
            m = re.search(r'(\d+(?:\.\d+)?)', line)
            num = float(m.group(1)) if m else 1.0
            if coef >= 3.0:   # 정액형(사용 횟수·한도·레벨)
                num = 1.0 if not m else min(num, 3)
            return kind, coef * num
    return None, 0.0

def node_values(k):
    nm = name(k)
    if nm in MANUAL:
        return MANUAL[nm]
    d = f = 0.0
    for s in N[k].get('stats', []):
        kind, v = line_value(clean(s))
        if kind in (D, U): d += v
        elif kind == F: f += v
    return d, f

def unmatched_lines(keys):
    out = {}
    for k in keys:
        for s in N[k].get('stats', []):
            line = clean(s)
            kind, _ = line_value(line)
            if kind is None:
                key = re.sub(r'\d+(\.\d+)?', '#', line)
                out.setdefault(key, name(k))
    return out
