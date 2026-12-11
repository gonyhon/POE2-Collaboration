# 쉐도우 인필트레이터 덫 — 레벨업 찍는 순서 (Lv90 완성 3차안 "생존 보강", 2026-12-11)

트리: shadow-trap-plan-lv90.md 의 "3차안 C". 완성 트리 안에서만 이어 찍으므로 중간 리스펙이 없다. vaal.tools 링크: vaal-link-lv90-c.txt (PageUp/PageDown으로 30·69·96·107·113점 단계 이동).

## 2차안과 달라진 점
- **쉐도우 전용 노드 치환 적용.** 쉐도우는 몽크와 시작점을 같이 쓰며, 시작 지역 노드 35개가 쉐도우일 때 다른 문구가 된다(data.json classes[Shadow].overridePairs → skillOverrides). 2차안까지는 이 치환 없이 몽크 문구로 평가했다. 예: Essence of the Mountain(냉기 5% 추가) → **Paralysed in Fear**(실명 지속 20%, 고정시킨 적 4초 위협, 고정 축적 20%), Flow Like Water → Nimble Hands(같은 효과), Step Like Mist → Shadewalk(같은 효과), Flow State → **Careful Planning**(스킬 속도 5%, 재사용 대기시간 회복 15%), Life from Death → Reaping(처치 시 생명력 1%), Freeze Buildup 소형 → Immobilisation Buildup.
- **생존 하한.** pcst_def.py로 생존 가치 합 30 이상을 조건으로 113점 트리를 다시 풀었다. 피해 가치 152.6 / 생존 30.6. 비교: 2차안(치환 적용 후 재평가) 피해 147.7 / 생존 13.4, 생존 조건 없음 166.8 / 6.3. 가치표는 Claude의 판단값이다(pcst.py, pcst_def.py).
- 생존 쪽으로 추가: 순응적인 육체(Pliable Flesh, 받은 피해 8% 회수), 생명력 회수 소형 4개(각 4%), 생명의 차크라(최대 생명력 3%, 회복 10%), 철저한 계획(재사용 15%). 합계 **받은 피해의 24%를 생명력으로 회수**.
- 빠진 것: 원소 조종(Harness the Elements), 일렁임(Shimmering), 수호자의 첫 번째 가르침, 동혈수호자(The Hollowkeeper, 저주 효과 50% 감소). 동혈수호자는 Lv90 이후 1순위로 되살린다(4점).
- 속성 노드 37 → 32개(힘 18 / 민첩 7 / 지능 7). 민첩·지능을 장비로 조금 더 채워야 한다.

## 레벨 추정에 대한 주의
- 레벨 열은 2차안 때 vaal.tools가 "포인트 수 → 레벨"로 보여 준 값을 그대로 썼다(0.x 캠페인 기준). 1.0의 퀘스트 포인트 시점은 다를 수 있으니 대략적인 위치로만 본다. 찍는 순서는 그대로 유효하다.

## 요약표
| 단계 | 포인트 | 레벨(추정) | 목표 (한글) | 찍는 순서(경로 → 목표) |
|---|---|---|---|---|
| 1단계 | 1–11 | 2–10 | **Paralysed in Fear** (공포로 마비됨) | Attack Damage×4 → Nimble Hands → Evasion and Energy Shield → Mindful Awareness → Evasion and Energy Shield → Shadewalk → Immobilisation Buildup → Paralysed in Fear |
| 1단계 | 12–20 | 11–17 | **Concussive Attack** (충격적인 공격) | Skill Speed → Careful Planning → Skill Speed → Attribute×2 → Attack Damage×3 → Concussive Attack |
| 1단계 | 21–28 | 18–23 | **Engineering Enigma** (공학의 수수께끼) | Attribute×4 → Hazard Area of Effect → Trap Cooldown Recovery Rate×2 → Engineering Enigma |
| 1단계 | 29–30 | 24–25 | **Specialty Sapper** (공병 특기) | Hazard Area of Effect and Trap Cooldown Recovery Rate → Specialty Sapper |
| 2단계 | 31–32 | 26–27 | **Catalytic Trigger** (기폭 발동) | Surpassing Trap Rearm Chance → Catalytic Trigger |
| 2단계 | 33–36 | 28–29 | **Immaterial** (무형) | Evasion and Energy Shield×3 → Immaterial |
| 2단계 | 37–45 | 30–36 | **Thin Ice** (얇은 얼음) | Attribute×6 → Cold Damage×2 → Thin Ice |
| 2단계 | 46–46 | 37–37 | **Heavy Frost** (무거운 서리) | Heavy Frost |
| 2단계 | 47–58 | 38–47 | **Inner Faith** (내면의 믿음) | Attribute×3 → Elemental Damage×3 → Attribute×3 → Evasion and Energy Shield×2 → Inner Faith |
| 2단계 | 59–61 | 47–48 | **Pliable Flesh** (순응적인 육체) | Life Recoup×2 → Pliable Flesh |
| 2단계 | 62–66 | 49–51 | **First Principle of the Hollow** (텅 빈 자의 첫 번째 원칙) | Attribute×2 → Deflection and Energy Shield Delay → Evasion and Energy Shield → First Principle of the Hollow |
| 2단계 | 67–73 | 52–55 | **Clever Construction** (교묘한 구조물) | Trap Damage×3 → Prospero's Pact → Trap Cooldown Recovery Rate×2 → Clever Construction |
| 3단계 | 74–82 | 55–59 | **Climate Change** (기후 변화) | Attribute×5 → Freeze Buildup → Cold and Fire Damage×2 → Climate Change |
| 3단계 | 83–93 | 60–70 | **Escalating Mayhem** (격화되는 아수라장) | Attribute×7 → Hazard Damage×3 → Escalating Mayhem |
| 3단계 | 94–95 | 71–72 | **Efficient Contraptions** (효율적인 장치) | Hazard Rearm Chance → Efficient Contraptions |
| 3단계 | 96–96 | 73–73 | **Echoing Frost** (메아리 서리) | Echoing Frost |
| 4단계 | 97–99 | 74–76 | **Nature's Bite** (자연의 이빨) | Ailment Chance and Elemental Damage×2 → Nature's Bite |
| 4단계 | 100–102 | 77–79 | **Chakra of Life** (생명의 차크라) | Life Recoup×2 → Chakra of Life |
| 4단계 | 103–105 | 80–82 | **Coming Calamity** (다가오는 대재난) | Herald Damage×2 → Coming Calamity |
| 4단계 | 106–107 | 83–84 | **Hazard Damage** (위해 요소 피해) | Hazard Damage → Hazard Damage |
| 5단계 | 108–108 | 85–85 | **Attack Cold Damage** (공격 냉기 피해) | Attack Cold Damage |
| 5단계 | 109–110 | 86–87 | **Freeze Buildup and Cold Damage** (동결 축적 및 냉기 피해) | Freeze Buildup and Cold Damage → Freeze Buildup and Cold Damage |
| 5단계 | 111–111 | 88–88 | **Cold Damage** (냉기 피해) | Cold Damage |
| 5단계 | 112–112 | 89–89 | **Stun Threshold if not Stunned recently** (최근에 기절하지 않았을 경우 기절 한계치) | Stun Threshold if not Stunned recently |
| 5단계 | 113–113 | 90–90 | **Life on Kill** () | Life on Kill |

- 전직(트라이얼마다 2점): ① Hazard Damage → Target: The Lord's Labyrinth ② Hazard Damage → The Grand Heist(Izaro's Prototype) ③ Cooldown Recovery Rate → Expert Planning ④ Blind Effect → Stolen Sight. 2차안과 같다.
- 속성(Attribute) 노드: 처음 8개는 힘 위주, 이후 "젬 요구치가 모자라면 민첩·지능, 아니면 힘". 아래 표의 배정은 그 원칙을 적용한 한 예다. 누적(힘/민첩/지능): 28점 6/0/0, 45점 8/2/2, 58점 12/3/3, 66점 12/4/4, 82점 15/5/5, 93점 이후 18/7/7.
- Lv90 이후(114점~): 동혈수호자(흘려내기·ES 지연×2 → 수호자의 첫 번째 가르침 → 동혈수호자, 4점) → 원소 조종.

## 포인트별 전체 목록
| 포인트 | 레벨(추정) | 단계 | 노드 | 한글 | 효과 |
|---|---|---|---|---|---|
| 1 | 2 | 1단계 | Attack Damage |  | 10% increased Attack Damage |
| 2 | 3 | 1단계 | Attack Damage |  | 10% increased Attack Damage |
| 3 | 4 | 1단계 | Attack Damage |  | 8% increased Attack Damage |
| 4 | 5 | 1단계 | Attack Damage |  | 8% increased Attack Damage |
| 5 | 6 | 1단계 | Nimble Hands | 재빠른 손 | 8% increased Skill Speed / +5 to Dexterity and Intelligence |
| 6 | 7 | 1단계 | Evasion and Energy Shield |  | 12% increased Evasion Rating / 12% increased maximum Energy Shield |
| 7 | 8 | 1단계 | Mindful Awareness |  | 24% increased Evasion Rating / 24% increased maximum Energy Shield |
| 8 | 9 | 1단계 | Evasion and Energy Shield |  | 12% increased Evasion Rating / 12% increased maximum Energy Shield |
| 9 | 9 | 1단계 | Shadewalk | 그늘걸음 | 4% increased Movement Speed / 15% increased Mana Regeneration Rate / +5 to Dexterity and Intelligence |
| 10 | 10 | 1단계 | Immobilisation Buildup |  | 15% increased Immobilisation Buildup |
| 11 | 10 | 1단계 | Paralysed in Fear | 공포로 마비됨 | 20% increased Blind Duration / Enemies are Intimidated for 4 seconds when you Immobilise them / 20% increased Immobilisation Buildup |
| 12 | 11 | 1단계 | Skill Speed |  | 3% increased Skill Speed |
| 13 | 12 | 1단계 | Careful Planning | 철저한 계획 | 5% increased Skill Speed / 15% increased Cooldown Recovery Rate |
| 14 | 12 | 1단계 | Skill Speed |  | 3% increased Skill Speed |
| 15 | 12 | 1단계 | Attribute (힘) | 능력치 | +5 to any Attribute |
| 16 | 13 | 1단계 | Attribute (힘) | 능력치 | +5 to any Attribute |
| 17 | 14 | 1단계 | Attack Damage | 공격 피해 | 10% increased Attack Damage |
| 18 | 15 | 1단계 | Attack Damage | 공격 피해 | 10% increased Attack Damage |
| 19 | 16 | 1단계 | Attack Damage | 공격 피해 | 10% increased Attack Damage |
| 20 | 17 | 1단계 | Concussive Attack | 충격적인 공격 | 15% increased Stun Buildup / 25% increased Attack Damage |
| 21 | 18 | 1단계 | Attribute (힘) | 능력치 | +5 to any Attribute |
| 22 | 19 | 1단계 | Attribute (힘) | 능력치 | +5 to any Attribute |
| 23 | 20 | 1단계 | Attribute (힘) |  | +5 to any Attribute |
| 24 | 21 | 1단계 | Attribute (힘) | 능력치 | +5 to any Attribute |
| 25 | 21 | 1단계 | Hazard Area of Effect |  | 6% increased Hazard Area of Effect |
| 26 | 21 | 1단계 | Trap Cooldown Recovery Rate |  | 10% increased Cooldown Recovery Rate for throwing Traps |
| 27 | 22 | 1단계 | Trap Cooldown Recovery Rate |  | 10% increased Cooldown Recovery Rate for throwing Traps |
| 28 | 23 | 1단계 | Engineering Enigma |  | Skills which Throw Traps have +1 Cooldown Use |
| 29 | 24 | 1단계 | Hazard Area of Effect and Trap Cooldown Recovery Rate |  | 6% increased Cooldown Recovery Rate for throwing Traps / 4% increased Hazard Area of Effect |
| 30 | 25 | 1단계 | Specialty Sapper |  | Electrocute you inflict with Hazards can be Consumed an additional time / Freeze you inflict with Hazards can be Consumed an additional time / Hazards have 10% Surpassing Chance to Rearm |
| 31 | 26 | 2단계 | Surpassing Trap Rearm Chance |  | Traps have 5% Surpassing Chance to Rearm |
| 32 | 27 | 2단계 | Catalytic Trigger |  | 10% chance per Ailment on Enemies you kill to gain a Cooldown use of your Traps |
| 33 | 28 | 2단계 | Evasion and Energy Shield | 회피 및 에너지 보호막 | 12% increased Evasion Rating / 12% increased maximum Energy Shield |
| 34 | 28 | 2단계 | Evasion and Energy Shield | 회피 및 에너지 보호막 | 12% increased Evasion Rating / 12% increased maximum Energy Shield |
| 35 | 28 | 2단계 | Evasion and Energy Shield | 회피 및 에너지 보호막 | 12% increased Evasion Rating / 12% increased maximum Energy Shield |
| 36 | 29 | 2단계 | Immaterial | 무형 | 50% increased Evasion Rating if Energy Shield Recharge has started in the past 2 seconds / 30% increased Evasion Rating while you have Energy Shield |
| 37 | 30 | 2단계 | Attribute (힘) | 능력치 | +5 to any Attribute |
| 38 | 31 | 2단계 | Attribute (힘) | 능력치 | +5 to any Attribute |
| 39 | 32 | 2단계 | Attribute (민첩) | 능력치 | +5 to any Attribute |
| 40 | 33 | 2단계 | Attribute (지능) | 능력치 | +5 to any Attribute |
| 41 | 34 | 2단계 | Attribute (민첩) | 능력치 | +5 to any Attribute |
| 42 | 34 | 2단계 | Attribute (지능) | 능력치 | +5 to any Attribute |
| 43 | 34 | 2단계 | Cold Damage | 냉기 피해 | 12% increased Cold Damage |
| 44 | 35 | 2단계 | Cold Damage | 냉기 피해 | 12% increased Cold Damage |
| 45 | 36 | 2단계 | Thin Ice | 얇은 얼음 | 20% increased Freeze Buildup / 50% increased Damage with Hits against Frozen Enemies |
| 46 | 37 | 2단계 | Heavy Frost | 무거운 서리 | 20% increased Freeze Buildup / Hits ignore non-negative Elemental Resistances of Frozen Enemies |
| 47 | 38 | 2단계 | Attribute (힘) | 능력치 | +5 to any Attribute |
| 48 | 39 | 2단계 | Attribute (민첩) | 능력치 | +5 to any Attribute |
| 49 | 40 | 2단계 | Attribute (힘) | 능력치 | +5 to any Attribute |
| 50 | 41 | 2단계 | Elemental Damage | 원소 피해 | 10% increased Elemental Damage |
| 51 | 42 | 2단계 | Elemental Damage | 원소 피해 | 10% increased Elemental Damage |
| 52 | 43 | 2단계 | Elemental Damage | 원소 피해 | 10% increased Elemental Damage |
| 53 | 44 | 2단계 | Attribute (지능) | 능력치 | +5 to any Attribute |
| 54 | 44 | 2단계 | Attribute (힘) | 능력치 | +5 to any Attribute |
| 55 | 44 | 2단계 | Attribute (힘) | 능력치 | +5 to any Attribute |
| 56 | 45 | 2단계 | Evasion and Energy Shield | 회피 및 에너지 보호막 | 12% increased Evasion Rating / 12% increased maximum Energy Shield |
| 57 | 46 | 2단계 | Evasion and Energy Shield | 회피 및 에너지 보호막 | 12% increased Evasion Rating / 12% increased maximum Energy Shield |
| 58 | 47 | 2단계 | Inner Faith | 내면의 믿음 | 20% increased Evasion Rating / 20% increased maximum Energy Shield / 25% reduced effect of Curses on you |
| 59 | 47 | 2단계 | Life Recoup | 생명력 회생 | 4% of Damage taken Recouped as Life |
| 60 | 47 | 2단계 | Life Recoup | 생명력 회생 | 4% of Damage taken Recouped as Life |
| 61 | 48 | 2단계 | Pliable Flesh | 순응적인 육체 | 8% of Damage taken Recouped as Life / 25% increased speed of Recoup Effects |
| 62 | 49 | 2단계 | Attribute (민첩) | 능력치 | +5 to any Attribute |
| 63 | 50 | 2단계 | Attribute (지능) | 능력치 | +5 to any Attribute |
| 64 | 51 | 2단계 | Deflection and Energy Shield Delay | 튕겨내기 및 에너지 보호막 지연시간 | Gain Deflection Rating equal to 5% of Evasion Rating / 4% faster start of Energy Shield Recharge |
| 65 | 51 | 2단계 | Evasion and Energy Shield | 회피 및 에너지 보호막 | 12% increased Evasion Rating / 12% increased maximum Energy Shield |
| 66 | 51 | 2단계 | First Principle of the Hollow | 텅 빈 자의 첫 번째 원칙 | 20% increased Evasion Rating / 20% increased maximum Energy Shield / +5% to Cold Resistance / +5% to Lightning Resistance |
| 67 | 52 | 2단계 | Trap Damage | 덫 피해 | 12% increased Trap Damage |
| 68 | 53 | 2단계 | Trap Damage | 덫 피해 | 12% increased Trap Damage |
| 69 | 54 | 2단계 | Trap Damage | 덫 피해 | 12% increased Trap Damage |
| 70 | 55 | 3단계 | Prospero's Pact | 파괴적인 기구 | Traps Triggered by breaking Stealth grant bonuses to the skills they Trigger based on order Triggered: •First Trap: 11% chance for Damage with Hits to be Lucky •Second Trap: 33% chance for Damage with Hits to be Lucky •Third Trap: 66% chance for Damage with Hits to be Lucky |
| 71 | 55 | 3단계 | Trap Cooldown Recovery Rate | 덫 치명타 확률 | 10% increased Cooldown Recovery Rate for throwing Traps |
| 72 | 55 | 3단계 | Trap Cooldown Recovery Rate | 덫 치명타 확률 | 10% increased Cooldown Recovery Rate for throwing Traps |
| 73 | 55 | 3단계 | Clever Construction | 교묘한 구조물 | +1 to Level of all Trap Skills / +1 to Trap Limit |
| 74 | 55 | 3단계 | Attribute (힘) | 능력치 | +5 to any Attribute |
| 75 | 55 | 3단계 | Attribute (힘) | 능력치 | +5 to any Attribute |
| 76 | 55 | 3단계 | Attribute (민첩) | 능력치 | +5 to any Attribute |
| 77 | 56 | 3단계 | Attribute (지능) | 능력치 | +5 to any Attribute |
| 78 | 56 | 3단계 | Attribute (힘) | 능력치 | +5 to any Attribute |
| 79 | 56 | 3단계 | Freeze Buildup | 동결 축적 | 15% increased Freeze Buildup |
| 80 | 57 | 3단계 | Cold and Fire Damage | 냉기 및 화염 피해 | 10% increased Fire Damage / 10% increased Cold Damage |
| 81 | 58 | 3단계 | Cold and Fire Damage | 냉기 및 화염 피해 | 10% increased Fire Damage / 10% increased Cold Damage |
| 82 | 59 | 3단계 | Climate Change | 기후 변화 | Gain 25% of Cold Damage as Extra Fire Damage against Frozen targets / 20% increased Freeze Buildup |
| 83 | 60 | 3단계 | Attribute (민첩) | 능력치 | +5 to any Attribute |
| 84 | 61 | 3단계 | Attribute (지능) | 능력치 | +5 to any Attribute |
| 85 | 62 | 3단계 | Attribute (힘) |  | +5 to any Attribute |
| 86 | 63 | 3단계 | Attribute (힘) | 능력치 | +5 to any Attribute |
| 87 | 64 | 3단계 | Attribute (민첩) | 능력치 | +5 to any Attribute |
| 88 | 65 | 3단계 | Attribute (지능) | 능력치 | +5 to any Attribute |
| 89 | 66 | 3단계 | Attribute (힘) | 능력치 | +5 to any Attribute |
| 90 | 67 | 3단계 | Hazard Damage | 위해 요소 피해 | 12% increased Hazard Damage |
| 91 | 68 | 3단계 | Hazard Damage | 위해 요소 피해 | 12% increased Hazard Damage |
| 92 | 69 | 3단계 | Hazard Damage | 위해 요소 피해 | 12% increased Hazard Damage |
| 93 | 70 | 3단계 | Escalating Mayhem | 격화되는 아수라장 | 10% increased Damage for each Hazard triggered in the last 8 seconds, up to 50% |
| 94 | 71 | 3단계 | Hazard Rearm Chance | 위해 요소 재무장 확률 | Hazards have 5% Surpassing Chance to Rearm |
| 95 | 72 | 3단계 | Efficient Contraptions | 효율적인 장치 | Hazards have 15% Surpassing Chance to Rearm |
| 96 | 73 | 3단계 | Echoing Frost | 메아리 서리 | 30% increased Elemental Damage if you've Chilled an Enemy Recently |
| 97 | 74 | 4단계 | Ailment Chance and Elemental Damage | 상태 이상 확률 및 원소 피해 | 10% increased Elemental Damage / 6% increased chance to inflict Ailments |
| 98 | 75 | 4단계 | Ailment Chance and Elemental Damage | 상태 이상 확률 및 원소 피해 | 10% increased Elemental Damage / 6% increased chance to inflict Ailments |
| 99 | 76 | 4단계 | Nature's Bite | 자연의 이빨 | 20% increased Elemental Damage / 15% increased chance to inflict Ailments |
| 100 | 77 | 4단계 | Life Recoup | 생명력 회생 | 4% of Damage taken Recouped as Life |
| 101 | 78 | 4단계 | Life Recoup | 생명력 회생 | 4% of Damage taken Recouped as Life |
| 102 | 79 | 4단계 | Chakra of Life | 생명의 차크라 | 3% increased maximum Life / 10% increased Life Recovery rate |
| 103 | 80 | 4단계 | Herald Damage | 전령 피해 | 12% increased Damage while affected by a Herald |
| 104 | 81 | 4단계 | Herald Damage | 전령 피해 | 12% increased Damage while affected by a Herald |
| 105 | 82 | 4단계 | Coming Calamity | 다가오는 대재난 | 40% increased Cold Damage while affected by Herald of Ice / 40% increased Fire Damage while affected by Herald of Ash / 40% increased Lightning Damage while affected by Herald of Thunder |
| 106 | 83 | 4단계 | Hazard Damage | 위해 요소 피해 | 12% increased Hazard Damage |
| 107 | 84 | 4단계 | Hazard Damage | 위해 요소 피해 | 12% increased Hazard Damage |
| 108 | 85 | 5단계 | Attack Cold Damage | 공격 냉기 피해 | 12% increased Attack Cold Damage |
| 109 | 86 | 5단계 | Freeze Buildup and Cold Damage | 동결 축적 및 냉기 피해 | 8% increased Cold Damage / 8% increased Freeze Buildup |
| 110 | 87 | 5단계 | Freeze Buildup and Cold Damage | 동결 축적 및 냉기 피해 | 8% increased Cold Damage / 8% increased Freeze Buildup |
| 111 | 88 | 5단계 | Cold Damage | 냉기 피해 | 12% increased Cold Damage |
| 112 | 89 | 5단계 | Stun Threshold if not Stunned recently | 최근에 기절하지 않았을 경우 기절 한계치 | 25% increased Stun Threshold if you haven't been Stunned Recently |
| 113 | 90 | 5단계 | Life on Kill |  | Gain 3 Life per enemy killed |

## 스킬·보조 젬 순서 (2026-12-12 운용 재설계 반영)
패시브 순서는 위와 같고, 아래는 스킬을 들이는 순서다. 근거: build-references/trap-operation-redesign-2026-12-12.md.

| 캐릭터 레벨 | 추가 | 운용 변화 |
|---|---|---|
| 1 | 동결의 덫(덫 무기), 연막(세트 2 단검) + **Conceal** | 덫이 **터진 뒤에만** 연막. 안 터진 덫이 있으면 연막을 쓰지 않는다 |
| 3~ | 연막에 **Beguiling Shades**(티어 3) | 탐지 직전 망령 희생으로 1초 회피 |
| 7 | 뇌진탕 덫 | 동결 먼저, 뇌진탕 나중에 던진다(놓은 순서대로 터짐) |
| 11 | 정신력: Herald of Ice·Ghost Dance(A안) / 맵핑 비교용 Scrap Collector | — |
| 1차 전직 | Expert Planning | 사용 횟수 +1 |
| 2차 전직 | Izaro's Prototype | 보스: 토템 → 4m 안에 동결 → 뇌진탕. **연막 → 토템 순서는 금지**(토템 설치가 은신을 깸) |
| 32 | **Detonate** | 맵핑: 던지고 바로 기폭. 보스 개시: 연막 → 은신 중 덫 → Detonate(매복) |
| 48 | (선택) 납 덫 베이스 시험 | 맵핑 대안. 보스는 이자로 유지 |
| 52 | **Weaver's Trap**(동결 → 뇌진탕 순 장착) | 맵핑 버튼 3개(Weaver's, Detonate, 연막) |
| CQ34 확인 후 | Devastating Devices·Careful Planning(47994) 각 3점 추가 또는 Prospero's Pact 제거 | 은신 해제 덫 노터블 정리 |
