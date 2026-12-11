# 석궁 「빙결 파쇄 사격」 — 듀얼리스트 마스터 앳 암즈, 레벨업 찍는 순서 (Lv90 113점, 2026-12-12 개정)

트리 링크: vaal-link-crossbow-lv90.txt (30·69·96·107·113점 5단계). PoB: crossbow_freeze_lv90.pobcode. 설계: ../crossbow-1.0/crossbow-freeze-plan.md

- 개정(12-12): 빙결 축적·빙결 지속·빙결된 적 대상 피해의 가치를 올려 다시 풀었다(xb_val.py). 듀얼리스트 시작에서 닿는 빙결 노드는 대담한 화신(Emboldened Avatar, 빙결 축적 25%)뿐이었다. 끝없는 빙결(20칸)·산산조각(26칸)·얇은 얼음·무거운 서리(31칸)·피할 수 없는 추위(37칸)는 경로 비용 때문에 들어가지 않았다. "Fragment 스킬" 노드(Hoarfrost 등)는 영구 결빙 볼트에 Fragment 태그가 없어 뺐다.
- 듀얼리스트 시작 노드 30개 치환 반영(graph.py, POE_CLASS=Duelist). 레벨은 vaal.tools 0.x 기준 추정.
- 생존 가치 ≥ 30, 필수 노터블: 폐쇄·전탄발사·중량 탄약·특수 사격·끔찍한 상처.

## 요약표
| 포인트 | 레벨(추정) | 목표 (한글) | 찍는 순서(경로 → 목표) |
|---|---|---|---|
| 1–5 | 2–6 | **Guts and Glory** (배짱과 영광) | Attack Damage×4 → Guts and Glory |
| 6–11 | 7–10 | **Hard to Kill** (처치 곤란) | Attack Speed×2 → Armour and Evasion → Untouchable → Life Regeneration → Hard to Kill |
| 12–17 | 11–14 | **Specialised Shots** (특수 사격) | Attribute×4 → Bolt Speed → Specialised Shots |
| 18–27 | 15–22 | **Lockdown** (폐쇄) | Attribute×5 → Pin Duration → Pin Buildup → Pin their Motivation → Pin Duration → Lockdown |
| 28–32 | 23–27 | **Short Shot** (단거리 사격) | Attribute×2 → Projectile Damage×2 → Short Shot |
| 33–35 | 28–28 | **Emboldened Avatar** () | Elemental Attack Damage×2 → Emboldened Avatar |
| 36–49 | 29–40 | **Full Salvo** (전탄발사) | Attribute×7 → Crossbow Damage×3 → Reusable Ammunition → Crossbow Reload Speed×2 → Full Salvo |
| 50–52 | 41–43 | **Prolonged Assault** (지속되는 맹공) | Attack Damage and Skill Duration×2 → Prolonged Assault |
| 53–56 | 44–45 | **Swift Flight** (재빠른 비행) | Projectile Speed and Physical Damage×3 → Swift Flight |
| 57–60 | 46–47 | **Quick Sand** (유사) | Attack Speed → Physical Damage×2 → Quick Sand |
| 61–63 | 48–50 | **Passthrough Rounds** (통과하는 탄환) | Armour Break×2 → Passthrough Rounds |
| 64–73 | 51–55 | **Careful Aim** (신중한 조준) | Attribute×6 → Projectile Damage×3 → Careful Aim |
| 74–75 | 55–55 | **Heavy Ammunition** (중량 탄약) | Stun Buildup → Heavy Ammunition |
| 76–76 | 55–55 | **Blur** (흐릿함) | Blur |
| 77–81 | 56–58 | **Clean Shot** (깔끔한 사격) | Attribute×2 → Projectile Damage×2 → Clean Shot |
| 82–83 | 59–60 | **Vile Wounds** (끔찍한 상처) | Ailment Chance → Vile Wounds |
| 84–85 | 61–62 | **Catlike Agility** (고양이 같은 날렵함) | Evasion and Reduced Movement Penalty → Catlike Agility |
| 86–87 | 63–64 | **Shedding Skin** (탈피) | Ailment Threshold → Shedding Skin |
| 88–90 | 65–67 | **Saqawal's Hide** () | Armour and Evasion×2 → Saqawal's Hide |
| 91–91 | 68–68 | **Saqawal's Talon** () | Saqawal's Talon |
| 92–94 | 69–71 | **Succour** () | Life Flask Recovery×2 → Succour |
| 95–98 | 72–75 | **Mutewind Agility** () | Attribute → Deflection×2 → Mutewind Agility |
| 99–100 | 76–77 | **Brinerot Ferocity** () | Deflection → Brinerot Ferocity |
| 101–103 | 78–80 | **Redblade Discipline** () | Deflection×2 → Redblade Discipline |
| 104–113 | 81–90 | 마무리 소형 | Projectile Damage×6, Armour and Evasion, Attribute×2, Deflection |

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
| 21 | 18 | Attribute (민첩) | +5 to any Attribute |
| 22 | 19 | Attribute (힘) | +5 to any Attribute |
| 23 | 20 | Pin Duration | 10% increased Pin Duration |
| 24 | 21 | Pin Buildup | 15% increased Pin Buildup |
| 25 | 21 | Pin their Motivation | 20% increased Pin Duration / Enemies Pinned by you cannot deal Critical Hits |
| 26 | 21 | Pin Duration | 15% increased Pin Duration |
| 27 | 22 | Lockdown | 60% increased Damage against Immobilised Enemies |
| 28 | 23 | Attribute (민첩) | +5 to any Attribute |
| 29 | 24 | Attribute (힘) | +5 to any Attribute |
| 30 | 25 | Projectile Damage | 10% increased Projectile Damage |
| 31 | 26 | Projectile Damage | 10% increased Projectile Damage |
| 32 | 27 | Short Shot | 10% reduced Projectile Speed / 20% increased Projectile Damage |
| 33 | 28 | Elemental Attack Damage | 12% increased Elemental Damage with Attacks |
| 34 | 28 | Elemental Attack Damage | 12% increased Elemental Damage with Attacks |
| 35 | 28 | Emboldened Avatar | 50% increased Flammability Magnitude / 25% increased Freeze Buildup / 25% increased chance to Shock / 25% increased Electrocute Buildup |
| 36 | 29 | Attribute (민첩) | +5 to any Attribute |
| 37 | 30 | Attribute (힘) | +5 to any Attribute |
| 38 | 31 | Attribute (민첩) | +5 to any Attribute |
| 39 | 32 | Attribute (힘) | +5 to any Attribute |
| 40 | 33 | Attribute (민첩) | +5 to any Attribute |
| 41 | 34 | Attribute (힘) | +5 to any Attribute |
| 42 | 34 | Attribute (민첩) | +5 to any Attribute |
| 43 | 34 | Crossbow Damage | 12% increased Damage with Crossbows |
| 44 | 35 | Crossbow Damage | 12% increased Damage with Crossbows |
| 45 | 36 | Crossbow Damage | 12% increased Damage with Crossbows |
| 46 | 37 | Reusable Ammunition | Bolts fired by Crossbow Attacks have 30% chance to not expend Ammunition if you've Reloaded Recently |
| 47 | 38 | Crossbow Reload Speed | 15% increased Crossbow Reload speed |
| 48 | 39 | Crossbow Reload Speed | 15% increased Crossbow Reload speed |
| 49 | 40 | Full Salvo | 25% increased Damage with Crossbows for each type of Ammunition fired in the past 10 seconds |
| 50 | 41 | Attack Damage and Skill Duration | 8% increased Attack Damage / 8% increased Skill Effect Duration |
| 51 | 42 | Attack Damage and Skill Duration | 8% increased Attack Damage / 8% increased Skill Effect Duration |
| 52 | 43 | Prolonged Assault | 16% increased Attack Damage / 16% increased Skill Effect Duration / Buffs on you expire 10% slower |
| 53 | 44 | Projectile Speed and Physical Damage | 5% increased Projectile Speed / 8% increased Physical Damage |
| 54 | 44 | Projectile Speed and Physical Damage | 5% increased Projectile Speed / 8% increased Physical Damage |
| 55 | 44 | Projectile Speed and Physical Damage | 5% increased Projectile Speed / 8% increased Physical Damage |
| 56 | 45 | Swift Flight | 15% increased Projectile Speed / 20% increased Physical Damage |
| 57 | 46 | Attack Speed | 3% increased Attack Speed |
| 58 | 47 | Physical Damage | 12% increased Physical Damage |
| 59 | 47 | Physical Damage | 12% increased Physical Damage |
| 60 | 47 | Quick Sand | 15% increased Sand Disk Travel Distance / 20% increased Physical Damage |
| 61 | 48 | Armour Break | Break 10% increased Armour / 6% increased Physical Damage |
| 62 | 49 | Armour Break | Break 10% increased Armour / 6% increased Physical Damage |
| 63 | 50 | Passthrough Rounds | Projectiles Pierce enemies with Fully Broken Armour / 20% increased Physical Damage |
| 64 | 51 | Attribute (힘) | +5 to any Attribute |
| 65 | 51 | Attribute (민첩) | +5 to any Attribute |
| 66 | 51 | Attribute (힘) | +5 to any Attribute |
| 67 | 52 | Attribute (민첩) | +5 to any Attribute |
| 68 | 53 | Attribute (힘) | +5 to any Attribute |
| 69 | 54 | Attribute (민첩) | +5 to any Attribute |
| 70 | 55 | Projectile Damage | 10% increased Projectile Damage |
| 71 | 55 | Projectile Damage | 10% increased Projectile Damage |
| 72 | 55 | Projectile Damage | 10% increased Projectile Damage |
| 73 | 55 | Careful Aim | 15% increased Accuracy Rating / 20% increased Projectile Damage |
| 74 | 55 | Stun Buildup | 15% increased Stun Buildup |
| 75 | 55 | Heavy Ammunition | 5% reduced Attack Speed / 40% increased Projectile Damage / 40% increased Projectile Stun Buildup |
| 76 | 55 | Blur | 4% increased Movement Speed / 20% increased Evasion Rating / +10 to Dexterity |
| 77 | 56 | Attribute (힘) | +5 to any Attribute |
| 78 | 56 | Attribute (민첩) | +5 to any Attribute |
| 79 | 56 | Projectile Damage | 10% increased Projectile Damage |
| 80 | 57 | Projectile Damage | 10% increased Projectile Damage |
| 81 | 58 | Clean Shot | 15% chance to Pierce an Enemy / 15% increased Projectile Damage |
| 82 | 59 | Ailment Chance | 10% increased chance to inflict Ailments |
| 83 | 60 | Vile Wounds | 33% increased Damage with Hits against Enemies affected by Ailments |
| 84 | 61 | Evasion and Reduced Movement Penalty | 10% increased Evasion Rating / 2% reduced Movement Speed Penalty from using Skills while moving |
| 85 | 62 | Catlike Agility | 25% increased Evasion Rating / 40% increased Evasion Rating if you've Dodge Rolled Recently / 3% reduced Movement Speed Penalty from using Skills while moving |
| 86 | 63 | Ailment Threshold | 15% increased Elemental Ailment Threshold |
| 87 | 64 | Shedding Skin | 40% increased Elemental Ailment Threshold / 10% reduced duration of Ailments on you |
| 88 | 65 | Armour and Evasion | 12% increased Armour and Evasion Rating |
| 89 | 66 | Armour and Evasion | 12% increased Armour and Evasion Rating |
| 90 | 67 | Saqawal's Hide | +5% to Lightning Resistance / 25% increased Armour and Evasion Rating |
| 91 | 68 | Saqawal's Talon | +5% to Cold Resistance / 25% increased Armour and Evasion Rating |
| 92 | 69 | Life Flask Recovery | 20% increased Life Recovery from Flasks |
| 93 | 70 | Life Flask Recovery | 20% increased Life Recovery from Flasks |
| 94 | 71 | Succour | 40% increased Life Regeneration rate if you've used a Life Flask in the past 8 seconds |
| 95 | 72 | Attribute (지능) | +5 to any Attribute |
| 96 | 73 | Deflection | Gain Deflection Rating equal to 8% of Evasion Rating |
| 97 | 74 | Deflection | Gain Deflection Rating equal to 8% of Evasion Rating |
| 98 | 75 | Mutewind Agility | 3% increased Movement Speed / +8% to Cold Resistance / +30% of Armour also applies to Cold Damage |
| 99 | 76 | Deflection | Gain Deflection Rating equal to 8% of Evasion Rating |
| 100 | 77 | Brinerot Ferocity | 4% increased Attack Speed / +8% to Lightning Resistance / +30% of Armour also applies to Lightning Damage |
| 101 | 78 | Deflection | Gain Deflection Rating equal to 8% of Evasion Rating |
| 102 | 79 | Deflection | Gain Deflection Rating equal to 8% of Evasion Rating |
| 103 | 80 | Redblade Discipline | +8% to Fire Resistance / 20% increased Stun Threshold / +30% of Armour also applies to Fire Damage |
| 104 | 81 | Projectile Damage | 10% increased Projectile Damage |
| 105 | 82 | Projectile Damage | 10% increased Projectile Damage |
| 106 | 83 | Projectile Damage | 10% increased Projectile Damage |
| 107 | 84 | Projectile Damage | 10% increased Projectile Damage |
| 108 | 85 | Armour and Evasion | +2% to Lightning Resistance / 8% increased Armour and Evasion Rating |
| 109 | 86 | Attribute (지능) | +5 to any Attribute |
| 110 | 87 | Attribute (지능) | +5 to any Attribute |
| 111 | 88 | Projectile Damage | 10% increased Projectile Damage |
| 112 | 89 | Projectile Damage | 10% increased Projectile Damage |
| 113 | 90 | Deflection | 10% increased Armour / Gain Deflection Rating equal to 5% of Evasion Rating |
