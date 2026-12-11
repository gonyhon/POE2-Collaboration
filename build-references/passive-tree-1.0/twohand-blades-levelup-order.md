# 듀얼리스트 기사 양손검 「칼날 무덤」 — 레벨업 찍는 순서 (Lv90 113점, 2026-12-12)

- 설계 문서: build-references/twohand-sword-1.0/knight-blade-grave.md / 메커니즘: build-references/two-hand-sword-mechanics-1.0.md
- 계산: gs_val.py(가치표) + gs_pcst.py(정수계획, 생존 하한 30, 속성 노드 30개 이상) → final-gs-lv90.json, 순서 gen_gs.py. 결과: 피해 가치 852.5, 생존 31.1~32.1, 속성 노드 31개(힘 16 / 민첩 15 번갈아).
- 노드 문구는 GGG 1.0 preview 트리 + 듀얼리스트 치환 30개 기준. PoB 0.25.0 1.0 트리와 노드 ID·이름이 모두 일치함(확인함).
- PoB 코드: twohand_blades_lv90.pobcode (XML: twohand_blades_lv90.xml). 단계 5개(30·69·96·107·113점), 기사 전직 8점 포함(PoB 0.25.0 트리 ID). vaal.tools 가져오기는 이번 세션에서 브라우저가 없어 **확인하지 못함**.
- 레벨 대응은 쉐도우 순서표와 같은 포인트→레벨 추정(캠페인 보너스 포인트 포함, 0.x 기준)이다.

## 노터블 순서

| 포인트 | 레벨(추정) | 목표 | 경로 |
|---|---|---|---|
| 1–5 | 2–6 | **Guts and Glory (듀얼리스트 치환 노드, 한국어 미확인)** | Attack Damage×4 |
| 6–12 | 7–11 | **Heavy Weaponry (무거운 무기)** | Attribute×4 → Melee Damage ×2 |
| 13–20 | 12–17 | **Overwhelm (압도)** | Attribute×2 → Two Handed Damage×5 |
| 21–29 | 18–24 | **Devastation (파괴)** | Attribute×5 → Attack Area Damage and Area×3 |
| 30–37 | 25–30 | **Brutal (잔인)** | Attribute×3 → Melee Damage×2 → Smash → Melee Damage |
| 38–39 | 31–32 | **Hard to Kill (처치 곤란)** | Life Regeneration |
| 40–47 | 33–38 | **Throne of Blades** | Attribute×4 → Damage while Buried Blade in Presence×3 |
| 48–48 | 39–39 | **Blademaster** | - |
| 49–53 | 40–44 | **Singular Purpose (단일 목적)** | Two Handed Damage×4 |
| 54–56 | 44–45 | **Cruel Methods (잔혹한 수법)** | Armour Break and Physical Damage → Physical Damage |
| 57–66 | 46–51 | **Flip the Script (상황 반전)** | Attribute×6 → Stun Buildup×3 |
| 67–69 | 52–54 | **Cranial Impact (두개골 충격)** | Attribute → Stun Buildup |
| 70–74 | 55–55 | **Crushing Verdict (타쇄하는 평결)** | Attribute → Attack Damage×3 |
| 75–79 | 55–56 | **Impact Force (충격 힘)** | Attribute → Attack Area → Area Damage×2 |
| 80–80 | 57–57 | **Shattering Blow (격파의 일격)** | - |
| 81–83 | 58–60 | **Unbending (굽히지 않음)** | Stun Threshold and Strength×2 |
| 84–85 | 61–62 | **Reverberating Impact (반향하는 충격)** | Area Damage |
| 86–88 | 63–65 | **Behemoth (거대괴수)** | Attack Area Damage and Area → Area Damage |
| 89–91 | 66–68 | **Blazing Arms (불길을 뿜는 팔)** | Fire Damage and Attack Damage×2 |
| 92–97 | 69–74 | **Battle Fever (전투의 열병)** | Attribute×2 → Physical Damage×3 |
| 98–104 | 75–81 | **Guided Hand (인도받는 손)** | Attribute×2 → Melee and Stun → Ancestral Boosted Attack Damage and Stun×3 |
| 105–105 | 82–82 | **Two Handed Damage** | - |
| 106–106 | 83–83 | **Two Handed Damage and Stun** | - |
| 107–107 | 84–84 | **Two Handed Damage and Stun** | - |
| 108–108 | 85–85 | **Two Handed Damage** | - |
| 109–109 | 86–86 | **Physical Damage** | - |
| 110–110 | 87–87 | **Melee Damage** | - |
| 111–111 | 88–88 | **Melee Damage** | - |
| 112–112 | 89–89 | **Melee Damage** | - |
| 113–113 | 90–90 | **Melee Damage** | - |

## 노터블 문구

- **Guts and Glory (듀얼리스트 치환 노드, 한국어 미확인)**: 15% increased Attack Damage / 10% increased Damage if you've Killed Recently / +5 to Strength and Dexterity
- **Heavy Weaponry (무거운 무기)**: 15% increased Melee Damage / 15% increased Stun Buildup with Melee Damage / +15 to Strength
- **Overwhelm (압도)**: 15% increased Stun Buildup / 25% increased Damage with Two Handed Weapons
- **Devastation (파괴)**: 15% increased Attack Area Damage / 12% increased Area of Effect for Attacks
- **Smash (박살)**: 20% increased Melee Damage / 40% increased Melee Damage against Heavy Stunned enemies
- **Brutal (잔인)**: 10% increased Stun Buildup / 16% increased Melee Damage / +10 to Strength
- **Hard to Kill (처치 곤란)**: 40% increased Flask Life Recovery rate / Regenerate 0.75% of maximum Life per second
- **Throne of Blades**: 35% increased Damage while at least 5 Buried Blades are in your Presence
- **Blademaster**: +3 to Buried Blade Limit
- **Singular Purpose (단일 목적)**: 5% reduced Attack Speed / 20% increased Stun Buildup / 40% increased Damage with Two Handed Weapons
- **Cruel Methods (잔혹한 수법)**: Break 40% increased Armour / 15% increased Physical Damage
- **Flip the Script (상황 반전)**: Recover 50% of maximum Life when you Heavy Stun a Rare or Unique Enemy
- **Cranial Impact (두개골 충격)**: 30% increased Stun Buildup / Gain an Endurance Charge when you Heavy Stun a Rare or Unique Enemy
- **Crushing Verdict (타쇄하는 평결)**: 5% reduced Attack Speed / 30% increased Stun Buildup / 50% increased Attack Damage
- **Impact Force (충격 힘)**: 20% increased Stun Buildup / 25% increased Attack Area Damage / 5% Surpassing chance for Slam Skills you use yourself to cause an Aftershock
- **Shattering Blow (격파의 일격)**: 50% increased Melee Damage against Heavy Stunned enemies
- **Unbending (굽히지 않음)**: 3% increased maximum Life / 10% increased Stun Threshold for each time you've been Hit by an Enemy Recently, up to 100%
- **Reverberating Impact (반향하는 충격)**: Break 25% increased Armour / 12% increased Area of Effect for Attacks
- **Behemoth (거대괴수)**: 3% increased maximum Life / 8% increased Area of Effect for Attacks / 10% Surpassing chance for Slam Skills you use yourself to cause an Aftershock
- **Blazing Arms (불길을 뿜는 팔)**: 16% increased Fire Damage / 30% increased Flammability Magnitude / 16% increased Attack Damage
- **Battle Fever (전투의 열병)**: 4% increased Skill Speed / 25% increased Physical Damage
- **Guided Hand (인도받는 손)**: The next Attack you use within 4 seconds after Heavy Stunning a Rare or Unique Enemy is Ancestrally Boosted / Ancestrally Boosted Attacks deal 30% increased Damage

## 전직 (기사, PoB 0.25.0 트리 ID)

| 순서 | 노드 | 효과 |
|---|---|---|
| 1 | Glory Generation 60949 | 영광 요구 스킬이 2초마다 영광 1 |
| 2 | Glorious Entrance 7040 | Liberator's Chariot |
| 3 | Glory Generation 62406 | 2초마다 영광 1 |
| 4 | Lead the Crusade 52121 | 2초마다 영광 3 + ① 단일 레어·유니크 상대 15% 더 / 포위 시 15% 덜 받음 |
| 5 | Companion Damage 15395 | 동료 피해 15% |
| 6 | Esteemed Mentor 52006 | 종자 소환 |
| 7 | Armour and Evasion 55891 | 방어구·회피 15% |
| 8 | Honourbound 39210 | 용맹 → 타격이 정의의 파동 |

## 스킬·보조 젬 순서

| 캐릭터 레벨 | 추가 | 운용 |
|---|---|---|
| 1 | 모래 휩쓸기(Sand Scour), 충전 베기(Charged Slash) | 모래 휩쓸기를 누르고 있으면 준비 자세 |
| 7 | 균열 가르기(Earthrend) | 맵핑 주력 |
| 9 | Agnar(고유 양손검) | 흡수 8% |
| 15 전후 | 칼날 내리꽂기(Blade Plunge), 찢는 질주(Rending Dash) | 깔고 터뜨리기 완성 |
| 보조 젬 | Galvanising Blades II(칼날 내리꽂기), Cleaving Stance·Defensive Stance(모래 휩쓸기) | 설계 문서 4절 |
| 52 | 강철 비(Rain of Steel) | 영광 40, 칼날 15개 |
| 47 / 76 | Chieftain / Ancestral Sword | 칼날 선조 강화 |

## 속성
- 검 젬은 힘·민첩을 같이 요구한다(20레벨 86/86). 속성 노드는 힘·민첩 번갈아. 모자라면 장비로 채운다.
