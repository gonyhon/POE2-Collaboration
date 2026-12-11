# 1.0.0 공식 트리 데이터와 전직 원문 모음 대조 (2026-12-11)

- 대조 기준: GGG 공식 트리 데이터 grindinggear/poe2-skilltree-export, 커밋 73854d1 "1.0.0 preview"(2026-12-11 00:09 UTC)
- 대조 대상: 이 폴더의 duelist.md / shadow.md (2026-12-08 공식 이미지 전사)
- 방법: 노드 문구를 소문자·기호 제거 후 문자열 포함 여부로 비교. "Grants Skill" 줄은 표기 차이라 제외. 아래는 트리 데이터 문구가 기존 모음에 그대로 없는 줄 전체.
- 해석: 공식 이미지(12-08) 이후 수치가 바뀐 경우와 단순 표기 차이가 섞여 있음. 수치가 다른 항목은 **변경**으로 표시.

## 수치·조건이 바뀐 노터블 (요약)
| 전직 | 노드 | 기존 모음(12-08 공식 이미지) | 1.0.0 트리 데이터(12-11) |
|---|---|---|---|
| Infiltrator | Expert Planning | Non-Instant Skills have +1 Cooldown Use | Non-Instant Skills **with Cooldowns** have +1 Cooldown Use |
| Assassin | Lethal Venom | 20% chance … unscalable duration of 20 seconds | **50%** chance … unscalable duration of **16** seconds |
| Assassin | Reaper's Touch | 15% more Damage against Unique enemies | 15% more Damage against **Rare and** Unique enemies |

- 나머지 줄은 ① 기존 모음에 없던 작은 노드 문구(이미지 전사에서 빠짐) ② 표기만 다른 문구(Deadly Current, Lightning Strikes)다.
- Master at Arms의 Manifold Master·Vaal Artefacts "속성 요구 감소" 줄, Warband 노드는 트리 데이터에만 있다. 해석은 듀얼리스트 문서에서 따로 다룬다.

## 전체 차이 목록

## Master at Arms (Duelist1)
- Attack Damage: 15% increased Attack Damage
- Attack Speed: 4% increased Attack Speed
- Deadly Current (노터블): Brinerot Arc Chains an additional time
- Deadly Current (노터블): Conduit of the Stormy Seas creates two Conduits
- Lightning Strikes (노터블): Conduit of the Stormy Seas also Triggers Brinerot Arc when you use a Strike within the its radius
- Manifold Master (노터블): Martial Weapons have 20% reduced Attribute Requirements
- Passive Points: Grants 1 Passive Skill Point
- Vaal Artefacts: Martial Weapons have 30% reduced Attribute Requirements
- Warband: Fighting (노터블): Select a Warband to reveal new Passive Skills
- Warband: Introduction (노터블): Select a Warband to reveal new Passive Skills
- Warband: Mastery (노터블): Select a Warband to reveal new Passive Skills
- Warband: Training (노터블): Select a Warband to reveal new Passive Skills

## Knight (Duelist2)
- Banner Area: Banner Skills have 15% increased Area of Effect

## Assassin (Shadow1)
- Ambush Damage: 20% increased Damage with Ambushing Skills
- Critical Hits against Unique Targets: 20% increased Critical Damage Bonus against Unique Enemies
- Damage against Unique Targets: 20% increased damage with Hits against Unique enemies
- Darkness Effect: Skills that consume Darkness count as consuming 8% increased amount of Darkness
- Lethal Venom (노터블): Non-Necrotic Poison you inflict has 50% chance to be re-inflicted as Necrotic Poison after expiring, with an unscalable duration of 16 seconds
- Life and Mana on Kill: Recover 1% of maximum Life on Kill
- Life and Mana on Kill: Recover 1% of maximum Mana on Kill
- Mark Effect: 12% increased Effect of your Mark Skills
- Movement Speed while Stealthed: 4% increased Movement Speed while in Stealth
- Poison Damage: 12% increased Magnitude of Poison you inflict
- Reaper's Touch (노터블): 15% more Damage against Rare and Unique enemies
- Reduced Enemy Detection Range: Enemies within 10 metres have 15% reduced Stealth detection range

## Infiltrator (Shadow2)
- Blind Effect: 15% increased Blind Effect
- Cooldown Recovery Rate: 8% increased Cooldown Recovery Rate
- Detonator Area: Detonator skills have 10% increased Area of Effect
- Expert Planning (노터블): Non-Instant Skills with Cooldowns have +1 Cooldown Use
- Hazard Damage: 20% increased Hazard Damage
- Hazard Damage: 20% increased Hazard Damage
- Impale Effect: 15% increased Impale Magnitude
- Impale Effect: 15% increased Impale Magnitude
- Runic Ward: 5% increased maximum Runic Ward
- Runic Ward: 5% increased maximum Runic Ward
- Shade Life: Shades have 20% increased maximum Life
