# 쉐도우 인필트레이터 덫 — 레벨업 찍는 순서 (Lv90 4차안 D "빙결 보강", 2026-12-12)

- 3차안 C(생존 보강)에 **Shattering**(빙결 축적 30%)·**Deep Freeze**(빙결 축적 20%, 언 적 냉기 저항 -8%)를 넣고 113점을 다시 계산했다(pcst_def.solve, 생존 하한 30, 필수 노드에 두 노터블 추가).
- 근거: 대곤님 6레벨 실플레이 소감 "보스를 얼리는 데 시간이 걸린다"(사실 장부 F146).
- 결과: 피해 가치 152.6 → 149.3, 생존 30.6 → 31.3. **3차안 C의 노터블은 하나도 빠지지 않았다.** 대신 소형 노드 몇 개가 바뀌었다(덫 재사용 회복 2·빙결 축적과 냉기 피해 2·위해 요소 피해 1 등이 빠지고, 빙결 축적 3·위해 요소 범위 2·속성 2 등이 들어옴).
- 순서: Shattering을 1단계 3번째(15~20레벨)로 당겼다. Deep Freeze는 경로상 속성 노드를 거쳐야 해서 Thin Ice 다음(40~47레벨)에 둔다. 그 결과 Engineering Enigma·Specialty Sapper가 3차안보다 약 3레벨 늦어진다(~28레벨).
- 속성 노드 34개(힘 18 / 민첩 8 / 지능 8). 빙결 표식(민첩·지능)과 Frost Bomb(지능) 요구를 위해 3차안보다 민첩·지능을 1개씩 더 배정했다.
- vaal.tools 링크: vaal-link-lv90-d.txt (가져오기 확인: 113/125, 전직 8/8). PoB 코드: shadow_trap_lv90_d.pobcode.
- 레벨 추정은 3차안과 같은 포인트→레벨 대응(0.x 기준)이다.

## 요약표

| 단계 | 포인트 | 레벨(추정) | 목표 (한글) | 찍는 순서(경로 → 목표) |
|---|---|---|---|---|
| 1단계 | 1–13 | 2–12 | **Paralysed in Fear** (공포로 마비됨) | Attack Damage×4 → Nimble Hands → Skill Speed → Careful Planning → Skill Speed → Attribute×3 → Immobilisation Buildup → Paralysed in Fear |
| 1단계 | 14–17 | 12–14 | **Concussive Attack** (충격적인 공격) | Attack Damage×3 → Concussive Attack |
| 1단계 | 18–23 | 15–20 | **Shattering** (산산조각의) | Attribute×2 → Freeze Buildup×3 → Shattering |
| 1단계 | 24–33 | 21–28 | **Engineering Enigma** (공학의 수수께끼) | Attribute×4 → Hazard Area of Effect×3 → Specialty Sapper → Hazard Area of Effect and Trap Cooldown Recovery Rate → Engineering Enigma |
| 2단계 | 34–35 | 28–28 | **Catalytic Trigger** (기폭 발동) | Surpassing Trap Rearm Chance → Catalytic Trigger |
| 2단계 | 36–39 | 29–32 | **Immaterial** (무형) | Evasion and Energy Shield×3 → Immaterial |
| 2단계 | 40–48 | 33–39 | **Thin Ice** (얇은 얼음) | Attribute×6 → Cold Damage×2 → Thin Ice |
| 2단계 | 49–58 | 40–47 | **Deep Freeze** (결빙) | Attribute×7 → Attack Cold Damage×2 → Deep Freeze |
| 2단계 | 59–59 | 47–47 | **Heavy Frost** (무거운 서리) | Heavy Frost |
| 2단계 | 60–67 | 47–52 | **Inner Faith** (내면의 믿음) | Attribute×5 → Evasion and Energy Shield×2 → Inner Faith |
| 2단계 | 68–70 | 53–55 | **Pliable Flesh** (순응적인 육체) | Life Recoup×2 → Pliable Flesh |
| 3단계 | 71–73 | 55–55 | **First Principle of the Hollow** (텅 빈 자의 첫 번째 원칙) | Deflection and Energy Shield Delay → Evasion and Energy Shield → First Principle of the Hollow |
| 3단계 | 74–80 | 55–57 | **Clever Construction** (교묘한 구조물) | Trap Damage×3 → Prospero's Pact → Trap Cooldown Recovery Rate×2 → Clever Construction |
| 3단계 | 81–89 | 58–66 | **Climate Change** (기후 변화) | Attribute×5 → Freeze Buildup → Cold and Fire Damage×2 → Climate Change |
| 3단계 | 90–95 | 67–72 | **Escalating Mayhem** (격화되는 아수라장) | Attribute×2 → Hazard Damage×3 → Escalating Mayhem |
| 3단계 | 96–97 | 73–74 | **Efficient Contraptions** (효율적인 장치) | Hazard Rearm Chance → Efficient Contraptions |
| 4단계 | 98–100 | 75–77 | **Echoing Frost** (메아리 서리) | Elemental Damage×2 → Echoing Frost |
| 4단계 | 101–103 | 78–80 | **Nature's Bite** (자연의 이빨) | Ailment Chance and Elemental Damage×2 → Nature's Bite |
| 4단계 | 104–106 | 81–83 | **Chakra of Life** (생명의 차크라) | Life Recoup×2 → Chakra of Life |
| 4단계 | 107–109 | 84–86 | **Coming Calamity** (다가오는 대재난) | Herald Damage×2 → Coming Calamity |
| 5단계 | 110–111 | 87–88 | **Mindful Awareness** | Evasion and Energy Shield → Mindful Awareness |
| 5단계 | 112–112 | 89–89 | **Hazard Damage** (위해 요소 피해) | Hazard Damage |
| 5단계 | 113–113 | 90–90 | **Physical Damage and Life Recoup** (물리 피해 및 생명력 회생) | Physical Damage and Life Recoup |

## 노터블 문구

- **Paralysed in Fear** (공포로 마비됨): 20% increased Blind Duration / Enemies are Intimidated for 4 seconds when you Immobilise them / 20% increased Immobilisation Buildup
- **Concussive Attack** (충격적인 공격): 15% increased Stun Buildup / 25% increased Attack Damage
- **Shattering** (산산조각의): 30% increased Freeze Buildup / 20% increased Chill Duration on Enemies / 20% increased Magnitude of Chill you inflict
- **Engineering Enigma** (공학의 수수께끼): Skills which Throw Traps have +1 Cooldown Use
- **Catalytic Trigger** (기폭 발동): 10% chance per Ailment on Enemies you kill to gain a Cooldown use of your Traps
- **Immaterial** (무형): 50% increased Evasion Rating if Energy Shield Recharge has started in the past 2 seconds / 30% increased Evasion Rating while you have Energy Shield
- **Thin Ice** (얇은 얼음): 20% increased Freeze Buildup / 50% increased Damage with Hits against Frozen Enemies
- **Deep Freeze** (결빙): 20% increased Freeze Buildup / Enemies Frozen by you have -8% to Cold Resistance
- **Heavy Frost** (무거운 서리): 20% increased Freeze Buildup / Hits ignore non-negative Elemental Resistances of Frozen Enemies
- **Inner Faith** (내면의 믿음): 20% increased Evasion Rating / 20% increased maximum Energy Shield / 25% reduced effect of Curses on you
- **Pliable Flesh** (순응적인 육체): 8% of Damage taken Recouped as Life / 25% increased speed of Recoup Effects
- **First Principle of the Hollow** (텅 빈 자의 첫 번째 원칙): 20% increased Evasion Rating / 20% increased maximum Energy Shield / +5% to Cold Resistance / +5% to Lightning Resistance
- **Clever Construction** (교묘한 구조물): +1 to Level of all Trap Skills / +1 to Trap Limit
- **Climate Change** (기후 변화): Gain 25% of Cold Damage as Extra Fire Damage against Frozen targets / 20% increased Freeze Buildup
- **Escalating Mayhem** (격화되는 아수라장): 10% increased Damage for each Hazard triggered in the last 8 seconds, up to 50%
- **Efficient Contraptions** (효율적인 장치): Hazards have 15% Surpassing Chance to Rearm
- **Echoing Frost** (메아리 서리): 30% increased Elemental Damage if you've Chilled an Enemy Recently
- **Nature's Bite** (자연의 이빨): 20% increased Elemental Damage / 15% increased chance to inflict Ailments
- **Chakra of Life** (생명의 차크라): 3% increased maximum Life / 10% increased Life Recovery rate
- **Coming Calamity** (다가오는 대재난): 40% increased Cold Damage while affected by Herald of Ice / 40% increased Fire Damage while affected by Herald of Ash / 40% increased Lightning Damage while affected by Herald of Thunder
- **Mindful Awareness**: 24% increased Evasion Rating / 24% increased maximum Energy Shield

## 포인트별 전체 목록

| 포인트 | 노드 | 속성 배정 |
|---|---|---|
| 1 | Attack Damage |  |
| 2 | Attack Damage |  |
| 3 | Attack Damage |  |
| 4 | Attack Damage |  |
| 5 | Nimble Hands |  |
| 6 | Skill Speed |  |
| 7 | Careful Planning |  |
| 8 | Skill Speed |  |
| 9 | Attribute | 힘 |
| 10 | Attribute | 힘 |
| 11 | Attribute | 힘 |
| 12 | Immobilisation Buildup |  |
| 13 | Paralysed in Fear |  |
| 14 | Attack Damage |  |
| 15 | Attack Damage |  |
| 16 | Attack Damage |  |
| 17 | Concussive Attack |  |
| 18 | Attribute | 힘 |
| 19 | Attribute | 힘 |
| 20 | Freeze Buildup |  |
| 21 | Freeze Buildup |  |
| 22 | Freeze Buildup |  |
| 23 | Shattering |  |
| 24 | Attribute | 힘 |
| 25 | Attribute | 힘 |
| 26 | Attribute | 힘 |
| 27 | Attribute | 민첩 |
| 28 | Hazard Area of Effect |  |
| 29 | Hazard Area of Effect |  |
| 30 | Hazard Area of Effect |  |
| 31 | Specialty Sapper |  |
| 32 | Hazard Area of Effect and Trap Cooldown Recovery Rate |  |
| 33 | Engineering Enigma |  |
| 34 | Surpassing Trap Rearm Chance |  |
| 35 | Catalytic Trigger |  |
| 36 | Evasion and Energy Shield |  |
| 37 | Evasion and Energy Shield |  |
| 38 | Evasion and Energy Shield |  |
| 39 | Immaterial |  |
| 40 | Attribute | 지능 |
| 41 | Attribute | 민첩 |
| 42 | Attribute | 지능 |
| 43 | Attribute | 힘 |
| 44 | Attribute | 민첩 |
| 45 | Attribute | 힘 |
| 46 | Cold Damage |  |
| 47 | Cold Damage |  |
| 48 | Thin Ice |  |
| 49 | Attribute | 지능 |
| 50 | Attribute | 힘 |
| 51 | Attribute | 힘 |
| 52 | Attribute | 민첩 |
| 53 | Attribute | 지능 |
| 54 | Attribute | 힘 |
| 55 | Attribute | 힘 |
| 56 | Attack Cold Damage |  |
| 57 | Attack Cold Damage |  |
| 58 | Deep Freeze |  |
| 59 | Heavy Frost |  |
| 60 | Attribute | 민첩 |
| 61 | Attribute | 지능 |
| 62 | Attribute | 힘 |
| 63 | Attribute | 민첩 |
| 64 | Attribute | 지능 |
| 65 | Evasion and Energy Shield |  |
| 66 | Evasion and Energy Shield |  |
| 67 | Inner Faith |  |
| 68 | Life Recoup |  |
| 69 | Life Recoup |  |
| 70 | Pliable Flesh |  |
| 71 | Deflection and Energy Shield Delay |  |
| 72 | Evasion and Energy Shield |  |
| 73 | First Principle of the Hollow |  |
| 74 | Trap Damage |  |
| 75 | Trap Damage |  |
| 76 | Trap Damage |  |
| 77 | Prospero's Pact |  |
| 78 | Trap Cooldown Recovery Rate |  |
| 79 | Trap Cooldown Recovery Rate |  |
| 80 | Clever Construction |  |
| 81 | Attribute | 힘 |
| 82 | Attribute | 힘 |
| 83 | Attribute | 민첩 |
| 84 | Attribute | 지능 |
| 85 | Attribute | 힘 |
| 86 | Freeze Buildup |  |
| 87 | Cold and Fire Damage |  |
| 88 | Cold and Fire Damage |  |
| 89 | Climate Change |  |
| 90 | Attribute | 민첩 |
| 91 | Attribute | 지능 |
| 92 | Hazard Damage |  |
| 93 | Hazard Damage |  |
| 94 | Hazard Damage |  |
| 95 | Escalating Mayhem |  |
| 96 | Hazard Rearm Chance |  |
| 97 | Efficient Contraptions |  |
| 98 | Elemental Damage |  |
| 99 | Elemental Damage |  |
| 100 | Echoing Frost |  |
| 101 | Ailment Chance and Elemental Damage |  |
| 102 | Ailment Chance and Elemental Damage |  |
| 103 | Nature's Bite |  |
| 104 | Life Recoup |  |
| 105 | Life Recoup |  |
| 106 | Chakra of Life |  |
| 107 | Herald Damage |  |
| 108 | Herald Damage |  |
| 109 | Coming Calamity |  |
| 110 | Evasion and Energy Shield |  |
| 111 | Mindful Awareness |  |
| 112 | Hazard Damage |  |
| 113 | Physical Damage and Life Recoup |  |

## 스킬·보조 젬 순서 (2026-12-12 플레이 소감 반영)
| 캐릭터 레벨 | 추가 | 운용 |
|---|---|---|
| 1 | 동결의 덫 + **Freeze** 보조(빙결 축적 50% 증폭) + **Ice Bite I**(얼리면 피해 25% 냉기 추가, 유니크 9초), Shrapnel Trap(덫 무기 기본), 연막 + Conceal | 보스: 동결의 덫 2개를 발밑에. 두 덫이 재사용 대기면 **Shrapnel Trap**으로 꿰뚫기를 깔아 둔다(다음 동결의 덫이 뽑으면 Ice Fragments) |
| 3~ | 연막에 Beguiling Shades | |
| 7 | 뇌진탕 덫 | 보스가 얼면 **4초 안에 뇌진탕 3연타**(유니크 빙결 3회 소모, Specialty Sapper 이후 4회) |
| 11 전후 | 동결의 덫에 **Cold Exposure**(티어 4) — Heavy Frost 전까지 | 얼리면 노출 |
| 정신력 | Herald of Ice + Ghost Dance, 여유가 생기면 **Overwhelming Presence**(적의 원소 이상 임계치 18~24% 감소 → 보스 빙결 가속, F112) | |
| 선택 | **Frost Bomb**(주문 티어 1, 재사용 6초) | 덫 재사용 대기 중 보스에게 원소 노출·냉각. 낮은 레벨 젬으로 유지(지능 요구가 젬 레벨에 따라 오름) |
| 15~20 | 트리 Shattering | 빙결 축적 30% |
| 22 | **빙결 표식(Freezing Mark)** | 보스에게 표식 → 70%에서 즉시 빙결, 빙결 축적 28~35% 증폭, 얼면 10초간 피해 30% 냉기 추가. 표식은 은신을 깨지 않는다 |
| 2차 전직 | Izaro's Prototype | 토템 → 동결 → 뇌진탕 |
| 32 | Detonate | 은신 중 기폭은 매복 |
| ~47 | Heavy Frost | 언 적의 원소 저항 무시 → 이 뒤로 **Cold Exposure를 Brittle Armour(티어 3)로 교체**(저항 감소가 무의미해짐) |
| 52 | Weaver's Trap | |

### 후보 (확인 후 결정)
- **Biting Frost**(패시브, 3차안 C 기준 +7점): 내가 얼린 적이 받는 냉기 피해 20% 증가, 빙결 지속 20% 감소. 보스는 4초 안에 깨므로 손해 작음.
- **매복 노드**(Detonate가 은신에서 매복이 되는지 32레벨 확인 후): From the Shadows(+2점, 매복 피해 30%), 매복 피해 소형, Distracted Target(+4점, 실명 적 20%·매복 20%), 최대 어둠 노드.
- Brittle Armour의 "완전 파괴"를 누가 내야 냉기 피해 증가가 붙는지 미확인.

