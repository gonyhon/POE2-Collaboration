# 석궁 「빙결 파쇄 사격」 — 듀얼리스트 마스터 앳 암즈, 레벨업 찍는 순서 (Lv90 113점, 2026-12-11)

트리 링크: vaal-link-crossbow-lv90.txt (30·69·96·107·113점 5단계). PoB: crossbow_freeze_lv90.pobcode. 설계: ../crossbow-1.0/crossbow-freeze-plan.md

- 듀얼리스트는 머시너리와 시작점을 같이 쓰며 시작 노드 30개가 듀얼리스트 문구로 바뀐다(예: 투사체 피해 소형 → 공격 피해·근접 피해). graph.py(POE_CLASS=Duelist)로 반영했다.
- 레벨 열은 vaal.tools의 0.x 캠페인 기준 추정이다. 순서는 그대로 유효하다.
- 가치표: xb_val.py(판단값). 생존 가치 ≥ 30 조건, 필수 노터블: 폐쇄·전탄발사·중량 탄약·특수 사격·끔찍한 상처.

## 요약표
| 포인트 | 레벨(추정) | 목표 (한글) | 찍는 순서(경로 → 목표) |
|---|---|---|---|
| 1–5 | 2–6 | **Guts and Glory** (배짱과 영광) | Attack Damage×4 → Guts and Glory |
| 6–11 | 7–10 | **Hard to Kill** (처치 곤란) | Attack Speed×2 → Armour and Evasion → Untouchable → Life Regeneration → Hard to Kill |
| 12–17 | 11–14 | **Specialised Shots** (특수 사격) | Attribute×4 → Bolt Speed → Specialised Shots |
| 18–23 | 15–20 | **Prolonged Assault** (지속되는 맹공) | Attribute×3 → Attack Damage and Skill Duration×2 → Prolonged Assault |
| 24–30 | 21–25 | **Short Shot** (단거리 사격) | Attribute×4 → Projectile Damage×2 → Short Shot |
| 31–35 | 26–28 | **Lockdown** (폐쇄) | Pin Duration → Pin Buildup → Pin their Motivation → Pin Duration → Lockdown |
| 36–53 | 29–44 | **Full Salvo** (전탄발사) | Attribute → Deflection×3 → Attribute×7 → Crossbow Damage×3 → Reusable Ammunition → Crossbow Reload Speed×2 → Full Salvo |
| 54–57 | 44–46 | **Unexpected Finesse** (뜻밖의 수완) | Attack Damage and Accuracy×3 → Unexpected Finesse |
| 58–61 | 47–48 | **Quick Sand** (유사) | Attack Speed → Physical Damage×2 → Quick Sand |
| 62–62 | 49–49 | **Brinerot Ferocity** () | Brinerot Ferocity |
| 63–68 | 50–53 | **Swift Flight** (재빠른 비행) | Attribute×2 → Projectile Speed and Physical Damage×3 → Swift Flight |
| 69–71 | 54–55 | **Passthrough Rounds** (통과하는 탄환) | Armour Break×2 → Passthrough Rounds |
| 72–73 | 55–55 | **Mutewind Agility** () | Deflection → Mutewind Agility |
| 74–83 | 55–60 | **Careful Aim** (신중한 조준) | Attribute×6 → Projectile Damage×3 → Careful Aim |
| 84–85 | 61–62 | **Heavy Ammunition** (중량 탄약) | Stun Buildup → Heavy Ammunition |
| 86–86 | 63–63 | **Blur** (흐릿함) | Blur |
| 87–91 | 64–68 | **Clean Shot** (깔끔한 사격) | Attribute×2 → Projectile Damage×2 → Clean Shot |
| 92–93 | 69–70 | **Vile Wounds** (끔찍한 상처) | Ailment Chance → Vile Wounds |
| 94–95 | 71–72 | **Catlike Agility** (고양이 같은 날렵함) | Evasion and Reduced Movement Penalty → Catlike Agility |
| 96–97 | 73–74 | **Shedding Skin** (탈피) | Ailment Threshold → Shedding Skin |
| 98–100 | 75–77 | **Saqawal's Hide** () | Armour and Evasion×2 → Saqawal's Hide |
| 101–102 | 78–79 | **Saqawal's Talon** () | Armour and Evasion → Saqawal's Talon |
| 103–105 | 80–82 | **Strong Chin** () | Armour and Evasion×2 → Strong Chin |
| 106–107 | 83–84 | **Insulated Treads** () | Armour and Evasion → Insulated Treads |
| 108–113 | 85–90 | 마무리 소형 | Projectile Damage×4 → Deflection → Elemental Attack Damage |

## 포인트별 전체 목록
| 포인트 | 레벨(추정) | 노드 | 효과 |
|---|---|---|---|
| 1 | 2 | Attack Damage | 10% increased Attack Damage |
| 2 | 3 | Attack Damage | 8% increased Attack Damage |
| 3 | 4 | Attack Damage | 8% increased Attack Damage |
| 4 | 5 | Attack Damage | 10% increased Attack Damage |
| 5 | 6 | Guts and Glory | 15% increased Attack Damage / 10% increased Damage if you've Killed Recently / +5 to Strength and Dexterity |
| 6 | 7 | Attack Speed | 3% increased Attack Speed |
| 7 | 8 | Attack Speed | 3% increased Attack Speed |
| 8 | 9 | Armour and Evasion | 12% increased Armour and Evasion Rating |
| 9 | 9 | Untouchable | 15% increased Armour / 10% increased Block chance / +5 to Strength and Dexterity |
| 10 | 10 | Life Regeneration | Regenerate 0.2% of maximum Life per second |
| 11 | 10 | Hard to Kill | 40% increased Flask Life Recovery rate / Regenerate 0.75% of maximum Life per second |
| 12 | 11 | Attribute (힘) | +5 to any Attribute |
| 13 | 12 | Attribute (민첩) | +5 to any Attribute |
| 14 | 12 | Attribute (힘) | +5 to any Attribute |
| 15 | 12 | Attribute (민첩) | +5 to any Attribute |
| 16 | 13 | Bolt Speed | 8% increased Bolt Speed |
| 17 | 14 | Specialised Shots | 15% increased Bolt Speed / 20% increased Damage with Crossbows |
| 18 | 15 | Attribute (힘) | +5 to any Attribute |
| 19 | 16 | Attribute (민첩) | +5 to any Attribute |
| 20 | 17 | Attribute (힘) | +5 to any Attribute |
| 21 | 18 | Attack Damage and Skill Duration | 8% increased Attack Damage / 8% increased Skill Effect Duration |
| 22 | 19 | Attack Damage and Skill Duration | 8% increased Attack Damage / 8% increased Skill Effect Duration |
| 23 | 20 | Prolonged Assault | 16% increased Attack Damage / 16% increased Skill Effect Duration / Buffs on you expire 10% slower |
| 24 | 21 | Attribute (민첩) | +5 to any Attribute |
| 25 | 21 | Attribute (힘) | +5 to any Attribute |
| 26 | 21 | Attribute (민첩) | +5 to any Attribute |
| 27 | 22 | Attribute (힘) | +5 to any Attribute |
| 28 | 23 | Projectile Damage | 10% increased Projectile Damage |
| 29 | 24 | Projectile Damage | 10% increased Projectile Damage |
| 30 | 25 | Short Shot | 10% reduced Projectile Speed / 20% increased Projectile Damage |
| 31 | 26 | Pin Duration | 10% increased Pin Duration |
| 32 | 27 | Pin Buildup | 15% increased Pin Buildup |
| 33 | 28 | Pin their Motivation | 20% increased Pin Duration / Enemies Pinned by you cannot deal Critical Hits |
| 34 | 28 | Pin Duration | 15% increased Pin Duration |
| 35 | 28 | Lockdown | 60% increased Damage against Immobilised Enemies |
| 36 | 29 | Attribute (민첩) | +5 to any Attribute |
| 37 | 30 | Deflection | Gain Deflection Rating equal to 8% of Evasion Rating |
| 38 | 31 | Deflection | Gain Deflection Rating equal to 8% of Evasion Rating |
| 39 | 32 | Deflection | Gain Deflection Rating equal to 8% of Evasion Rating |
| 40 | 33 | Attribute (힘) | +5 to any Attribute |
| 41 | 34 | Attribute (민첩) | +5 to any Attribute |
| 42 | 34 | Attribute (힘) | +5 to any Attribute |
| 43 | 34 | Attribute (민첩) | +5 to any Attribute |
| 44 | 35 | Attribute (힘) | +5 to any Attribute |
| 45 | 36 | Attribute (민첩) | +5 to any Attribute |
| 46 | 37 | Attribute (힘) | +5 to any Attribute |
| 47 | 38 | Crossbow Damage | 12% increased Damage with Crossbows |
| 48 | 39 | Crossbow Damage | 12% increased Damage with Crossbows |
| 49 | 40 | Crossbow Damage | 12% increased Damage with Crossbows |
| 50 | 41 | Reusable Ammunition | Bolts fired by Crossbow Attacks have 30% chance to not expend Ammunition if you've Reloaded Recently |
| 51 | 42 | Crossbow Reload Speed | 15% increased Crossbow Reload speed |
| 52 | 43 | Crossbow Reload Speed | 15% increased Crossbow Reload speed |
| 53 | 44 | Full Salvo | 25% increased Damage with Crossbows for each type of Ammunition fired in the past 10 seconds |
| 54 | 44 | Attack Damage and Accuracy | 8% increased Attack Damage / 5% increased Accuracy Rating |
| 55 | 44 | Attack Damage and Accuracy | 8% increased Attack Damage / 5% increased Accuracy Rating |
| 56 | 45 | Attack Damage and Accuracy | 8% increased Attack Damage / 5% increased Accuracy Rating |
| 57 | 46 | Unexpected Finesse | 20% increased Attack Damage / 30% increased Accuracy Rating while moving |
| 58 | 47 | Attack Speed | 3% increased Attack Speed |
| 59 | 47 | Physical Damage | 12% increased Physical Damage |
| 60 | 47 | Physical Damage | 12% increased Physical Damage |
| 61 | 48 | Quick Sand | 15% increased Sand Disk Travel Distance / 20% increased Physical Damage |
| 62 | 49 | Brinerot Ferocity | 4% increased Attack Speed / +8% to Lightning Resistance / +30% of Armour also applies to Lightning Damage |
| 63 | 50 | Attribute (민첩) | +5 to any Attribute |
| 64 | 51 | Attribute (힘) | +5 to any Attribute |
| 65 | 51 | Projectile Speed and Physical Damage | 5% increased Projectile Speed / 8% increased Physical Damage |
| 66 | 51 | Projectile Speed and Physical Damage | 5% increased Projectile Speed / 8% increased Physical Damage |
| 67 | 52 | Projectile Speed and Physical Damage | 5% increased Projectile Speed / 8% increased Physical Damage |
| 68 | 53 | Swift Flight | 15% increased Projectile Speed / 20% increased Physical Damage |
| 69 | 54 | Armour Break | Break 10% increased Armour / 6% increased Physical Damage |
| 70 | 55 | Armour Break | Break 10% increased Armour / 6% increased Physical Damage |
| 71 | 55 | Passthrough Rounds | Projectiles Pierce enemies with Fully Broken Armour / 20% increased Physical Damage |
| 72 | 55 | Deflection | Gain Deflection Rating equal to 8% of Evasion Rating |
| 73 | 55 | Mutewind Agility | 3% increased Movement Speed / +8% to Cold Resistance / +30% of Armour also applies to Cold Damage |
| 74 | 55 | Attribute (민첩) | +5 to any Attribute |
| 75 | 55 | Attribute (힘) | +5 to any Attribute |
| 76 | 55 | Attribute (민첩) | +5 to any Attribute |
| 77 | 56 | Attribute (힘) | +5 to any Attribute |
| 78 | 56 | Attribute (민첩) | +5 to any Attribute |
| 79 | 56 | Attribute (지능) | +5 to any Attribute |
| 80 | 57 | Projectile Damage | 10% increased Projectile Damage |
| 81 | 58 | Projectile Damage | 10% increased Projectile Damage |
| 82 | 59 | Projectile Damage | 10% increased Projectile Damage |
| 83 | 60 | Careful Aim | 15% increased Accuracy Rating / 20% increased Projectile Damage |
| 84 | 61 | Stun Buildup | 15% increased Stun Buildup |
| 85 | 62 | Heavy Ammunition | 5% reduced Attack Speed / 40% increased Projectile Damage / 40% increased Projectile Stun Buildup |
| 86 | 63 | Blur | 4% increased Movement Speed / 20% increased Evasion Rating / +10 to Dexterity |
| 87 | 64 | Attribute (지능) | +5 to any Attribute |
| 88 | 65 | Attribute (지능) | +5 to any Attribute |
| 89 | 66 | Projectile Damage | 10% increased Projectile Damage |
| 90 | 67 | Projectile Damage | 10% increased Projectile Damage |
| 91 | 68 | Clean Shot | 15% chance to Pierce an Enemy / 15% increased Projectile Damage |
| 92 | 69 | Ailment Chance | 10% increased chance to inflict Ailments |
| 93 | 70 | Vile Wounds | 33% increased Damage with Hits against Enemies affected by Ailments |
| 94 | 71 | Evasion and Reduced Movement Penalty | 10% increased Evasion Rating / 2% reduced Movement Speed Penalty from using Skills while moving |
| 95 | 72 | Catlike Agility | 25% increased Evasion Rating / 40% increased Evasion Rating if you've Dodge Rolled Recently / 3% reduced Movement Speed Penalty from using Skills while moving |
| 96 | 73 | Ailment Threshold | 15% increased Elemental Ailment Threshold |
| 97 | 74 | Shedding Skin | 40% increased Elemental Ailment Threshold / 10% reduced duration of Ailments on you |
| 98 | 75 | Armour and Evasion | 12% increased Armour and Evasion Rating |
| 99 | 76 | Armour and Evasion | +2% to Lightning Resistance / 8% increased Armour and Evasion Rating |
| 100 | 77 | Saqawal's Hide | +5% to Lightning Resistance / 25% increased Armour and Evasion Rating |
| 101 | 78 | Armour and Evasion | +2% to Cold Resistance / 8% increased Armour and Evasion Rating |
| 102 | 79 | Saqawal's Talon | +5% to Cold Resistance / 25% increased Armour and Evasion Rating |
| 103 | 80 | Armour and Evasion | 12% increased Armour and Evasion Rating |
| 104 | 81 | Armour and Evasion | 12% increased Armour and Evasion Rating |
| 105 | 82 | Strong Chin | Gain Stun Threshold equal to the lowest of Evasion and Armour on your Helmet / 25% increased Armour and Evasion Rating |
| 106 | 83 | Armour and Evasion | 12% increased Armour and Evasion Rating |
| 107 | 84 | Insulated Treads | Gain Ailment Threshold equal to the lowest of Evasion and Armour on your Boots / 25% increased Armour and Evasion Rating |
| 108 | 85 | Projectile Damage | 10% increased Projectile Damage |
| 109 | 86 | Projectile Damage | 10% increased Projectile Damage |
| 110 | 87 | Projectile Damage | 10% increased Projectile Damage |
| 111 | 88 | Projectile Damage | 10% increased Projectile Damage |
| 112 | 89 | Deflection | 10% increased Armour / Gain Deflection Rating equal to 5% of Evasion Rating |
| 113 | 90 | Elemental Attack Damage | 12% increased Elemental Damage with Attacks |
