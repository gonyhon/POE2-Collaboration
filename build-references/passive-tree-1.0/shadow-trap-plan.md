# 쉐도우 인필트레이터 덫 — 패시브 트리 1차안 (2026-12-11)

> **현행은 2차안(Lv90 완성, 113점): shadow-trap-plan-lv90.md.** 이 1차안은 Lv100(123점) 기준 참고용으로 남긴다.

작성: Claude · 기준 데이터: GGG 공식 트리 1.0.0 preview(커밋 73854d1, data-1.0.0-preview.json) · 대상 빌드: #3 쉐도우 현행판 「재무장 덫 공방」(동결의 덫 → 뇌진탕 덫 Icy Blast, Izaro 토템)

## 보는 방법
- **링크(vaal.tools 트리 플래너, 공식 1.0.0 트리 사용):** vaal-link.txt 의 주소. 5개 트리(1~3단계, 4단계 A/B)가 들어 있고 PageUp/PageDown으로 넘긴다.
- **PoB 코드:** shadow_trap_tree.pobcode (vaal.tools Import 칸에 붙여 넣으면 5개 트리가 열림. 생성 XML은 shadow_trap_tree.xml)
- 점수·레벨 대응(약 Lv32/55/79)은 vaal.tools가 계산해 보여 준 값이다(총 125점 기준). 게임 내 실제 포인트 획득 시점과 다를 수 있다 — 추정.

## 설계 근거 (사실 → 선택)
| 사실 | 상태 | 선택 |
|---|---|---|
| 동결의 덫·뇌진탕 덫은 **공격(Attack)** 스킬이고 둘 다 Trap·Hazard 태그. 동결의 덫은 Cold·Projectile·AoE·Fragment, 뇌진탕 덫은 Payoff·Wind 태그이며 Cold 태그가 없다 | 툴팁(vaal.tools 1.0 스킬 페이지, "not yet reviewed") | 공격 피해·원소 피해·위해 요소(Hazard) 피해를 고름. Cold 스킬 레벨(Endless Blizzard)은 동결의 덫에만 적용돼 제외 |
| Heavy Frost: 빙결된 적에 대한 명중은 0 이상인 원소 저항을 무시 | 원문(트리 데이터) | **핵심.** Icy Blast는 빙결된 적을 친다. 대신 빙결된 적에게는 관통·노출 노드 가치가 크게 줄어 관통 노드를 뺌(해석) |
| Thin Ice(빙결 대상 명중 피해 50% 증가), Climate Change(빙결 대상에게 냉기 피해의 25%를 화염으로 추가), Harness the Elements(원소 이상 종류당 20%) | 원문(트리) | 빙결 대상 피해 묶음. Climate Change의 추가 화염 피해도 Heavy Frost로 저항 무시(해석) |
| Engineering Enigma: 덫 던지기 스킬 재사용 횟수 +1 / Expert Planning: 재사용 대기시간이 있는 비즉시 스킬 횟수 +1 | 원문(트리). 두 덫 모두 재사용 대기시간 보유(툴팁: 동결 6초 2회, 뇌진탕 6초 3회) | 동결 2→4회, 뇌진탕 3→5회(단순 합산, 검증 필요) |
| Specialty Sapper: 위해 요소가 건 빙결을 1회 더 소모 가능, 위해 요소 재무장 10% | 원문(트리) | 빙결 1회에 Icy Blast를 더 붙일 수 있음. 유니크 3회 한도와의 관계는 CQ30 |
| Catalytic Trigger · Efficient Contraptions · Escalating Mayhem · 덫 재사용/재무장 작은 노드 | 원문(트리) | 맵핑 지속력과 위해 요소 연쇄 피해 |
| Clever Construction: 덫 스킬 레벨 +1, 덫 한도 +1 | 원문(트리) | 3단계 |
| 쉐도우와 몽크가 같은 시작 지점(트리 동북쪽)을 쓴다 | 원문(트리) | 덫 묶음(약 6.5k 반경)과 빙결 묶음이 가깝다 |

## 단계별 찍는 순서
각 단계 안에서 위에서부터 찍는다. "이 구간 점수"는 그 노터블까지 새로 찍는 노드 수(노터블 포함).

### 1단계 Act 1~2 (누계 39점, 약 Lv32)
| 순서 | 목표 노터블 | 이 구간 점수 | 누계 | 효과 | 지나가는 작은 노드 |
|---|---|---|---|---|---|
| 1 | **Essence of the Mountain** | +7 | 7 | Gain 5% of Damage as Extra Cold Damage / 20% increased Freeze Buildup | Attribute, Evasion and Energy Shield, Freeze Buildup, Step Like Mist |
| 2 | **Concussive Attack** | +7 | 14 | 15% increased Stun Buildup / 25% increased Attack Damage | Attack Damage, Attribute |
| 3 | **Mindful Awareness** | +2 | 16 | 24% increased Evasion Rating / 24% increased maximum Energy Shield | Evasion and Energy Shield |
| 4 | **Engineering Enigma** | +8 | 24 | Skills which Throw Traps have +1 Cooldown Use | Attribute, Hazard Area of Effect, Trap Cooldown Recovery Rate |
| 5 | **Specialty Sapper** | +2 | 26 | Electrocute you inflict with Hazards can be Consumed an additional time / Freeze you inflict with Hazards can be Consumed an additional time / Hazards have 10% Surpassing Chance to Rearm | Hazard Area of Effect and Trap Cooldown Recovery Rate |
| 6 | **Shattering** | +7 | 33 | 30% increased Freeze Buildup / 20% increased Chill Duration on Enemies / 20% increased Magnitude of Chill you inflict | Attribute, Freeze Buildup |
| 7 | **Echoing Frost** | +4 | 37 | 30% increased Elemental Damage if you've Chilled an Enemy Recently | Attribute, Elemental Damage |
| 8 | **Catalytic Trigger** | +2 | 39 | 10% chance per Ailment on Enemies you kill to gain a Cooldown use of your Traps | Surpassing Trap Rearm Chance |

### 2단계 Act 3~4 (누계 73점, 약 Lv55)
| 순서 | 목표 노터블 | 이 구간 점수 | 누계 | 효과 | 지나가는 작은 노드 |
|---|---|---|---|---|---|
| 1 | **Immaterial** | +4 | 43 | 50% increased Evasion Rating if Energy Shield Recharge has started in the past 2 seconds / 30% increased Evasion Rating while you have Energy Shield | Evasion and Energy Shield |
| 2 | **Thin Ice** | +9 | 52 | 20% increased Freeze Buildup / 50% increased Damage with Hits against Frozen Enemies | Attribute, Cold Damage |
| 3 | **Heavy Frost** | +1 | 53 | 20% increased Freeze Buildup / Hits ignore non-negative Elemental Resistances of Frozen Enemies |  |
| 4 | **Inner Faith** | +7 | 60 | 20% increased Evasion Rating / 20% increased maximum Energy Shield / 25% reduced effect of Curses on you | Attribute, Evasion and Energy Shield |
| 5 | **Harness the Elements** | +8 | 68 | 20% increased Damage for each type of Elemental Ailment on Enemy | Attribute, Elemental Damage and Freeze Buildup |
| 6 | **First Principle of the Hollow** | +5 | 73 | 20% increased Evasion Rating / 20% increased maximum Energy Shield / +5% to Cold Resistance / +5% to Lightning Resistance | Attribute, Deflection and Energy Shield Delay, Evasion and Energy Shield |

### 3단계 Act 5~6 → 맵 초반 (누계 102점, 약 Lv79)
| 순서 | 목표 노터블 | 이 구간 점수 | 누계 | 효과 | 지나가는 작은 노드 |
|---|---|---|---|---|---|
| 1 | **Clever Construction** | +7 | 80 | +1 to Level of all Trap Skills / +1 to Trap Limit | Devastating Devices, Surpassing Trap Rearm Chance, Trap Cooldown Recovery Rate, Trap Damage |
| 2 | **Climate Change** | +9 | 89 | Gain 25% of Cold Damage as Extra Fire Damage against Frozen targets / 20% increased Freeze Buildup | Attribute, Freeze Buildup |
| 3 | **Escalating Mayhem** | +11 | 100 | 10% increased Damage for each Hazard triggered in the last 8 seconds, up to 50% | Attribute, Hazard Damage |
| 4 | **Efficient Contraptions** | +2 | 102 | Hazards have 15% Surpassing Chance to Rearm | Hazard Rearm Chance |

### 4단계 엔드게임 A: Herald of Ice (누계 123점)
| 순서 | 목표 노터블 | 이 구간 점수 | 누계 | 효과 | 지나가는 작은 노드 |
|---|---|---|---|---|---|
| 1 | **Nature's Bite** | +3 | 105 | 20% increased Elemental Damage / 15% increased chance to inflict Ailments | Ailment Chance and Elemental Damage |
| 2 | **Vile Wounds** | +5 | 110 | 33% increased Damage with Hits against Enemies affected by Ailments | Ailment Chance, Attribute |
| 3 | **Shimmering** | +1 | 111 | 10% faster start of Energy Shield Recharge / 20% increased Evasion Rating if you haven't been Hit Recently / 3% increased Movement Speed while you have Energy Shield |  |
| 4 | **Chakra of Life** | +3 | 114 | 3% increased maximum Life / 10% increased Life Recovery rate | Life Regeneration |
| 5 | **Life from Death** | +2 | 116 | Recover 3% of maximum Life on Kill | Life on Kill |
| 6 | **Coming Calamity** | +3 | 119 | 40% increased Cold Damage while affected by Herald of Ice / 40% increased Fire Damage while affected by Herald of Ash / 40% increased Lightning Damage while affected by Herald of Thunder | Herald Damage |
| 7 | **First Teachings of the Keeper** | +3 | 122 | +5% to Fire Resistance / +5% to Chaos Resistance / Gain Deflection Rating equal to 8% of Evasion Rating / 10% faster start of Energy Shield Recharge | Deflection and Energy Shield Delay |
| 8 | **The Hollowkeeper** | +1 | 123 | 50% reduced effect of Curses on you / 35% reduced Effect of Non-Damaging Ailments on you |  |

### 4단계 B: Embrace the Night (121점)
4단계 A에서 Coming Calamity(Herald of Ice 전용, 3점) 대신 **Embrace the Night(1점)**. 정신력이 없어지므로 Herald of Ice·Ghost Dance를 쓰지 않는 안(현행판의 정신력 B안).

### 전직(8점)
1. Hazard Damage → **Target: The Lord's Labyrinth** (다트 자동 발동)
2. Hazard Damage → **The Grand Heist** (Izaro's Prototype 선택)
3. Cooldown Recovery Rate → **Expert Planning**
4. Blind Effect → **Stolen Sight**
- 대안: 덫 사용 횟수가 모자라면 Expert Planning을 1번으로 당긴다. The Grand Heist는 Labyrinth 쪽 또는 Maligaro 쪽 경로로만 닿아서(각 4점) 2번째가 가장 빠르다.

### 속성 노드
경로의 상당수(1~4단계 약 40여 개)가 +5 속성 노드다. 링크에는 민첩·지능을 번갈아 지정했다. 뇌진탕 덫 20레벨 요구치(민첩·지능 각 86, 툴팁)와 장비 요구치를 보고 게임에서 조정한다.

## 검토했지만 넣지 않은 것 (점검 질문)
- **관통·노출 노드(Exposed to the Cosmos, Storm Swell, Stripped Defences 등):** Heavy Frost 때문에 빙결 대상에게는 효과가 줄어듦. 빙결 전 첫 타격(동결의 덫)용으로만 의미가 있어 후순위. 같은 이유로 **동결의 덫의 Cold Exposure 보조 젬도 재검토 대상**(현행판 보조 젬 1차안 수정 후보).
- **은신 해제로 발동하는 덫 노터블(Devastating Devices, Prospero's Pact, Careful Planning):** 덫을 은신 해제로 발동시키는 방식이 우리 운용(연막 → 덫)과 맞는지 미확인(CQ29). Devastating Devices는 Clever Construction 경로에 있어 자연히 찍힌다.
- **Fragment 묶음(Congelation, Hoarfrost 등):** 동결의 덫에 Fragment 태그가 있지만 드루이드 쪽(25~30점 이상)이라 멂.
- **치명타 노드(Pefected Priming 등):** 1.0에서 치명 확률 원천이 트리에서 거의 빠졌고, 덫 무기 기본 치명 확률이 미확인(CQ3).
- **양손 무기 노드:** 덫이 양손 무기지만 해당 노드가 듀얼리스트·마라우더 쪽이라 멂.
- **지금 축을 버린다면:** 같은 트리 위치에서 Assassin 전직 + 중독/꿰뚫기 덫으로 바꾸면 Hazard·Trap 묶음은 그대로 쓰고 빙결 묶음 대신 중독 묶음(Leeching Toxins, Building Toxins 등, 시작점 동쪽)을 쓴다. 대안 후보로만 남긴다.

## 미확인 (결론을 바꿀 수 있는 것)
- CQ26: Izaro 토템 재무장이 덫 사용 횟수를 쓰는가. 쓰면 Engineering Enigma·Expert Planning의 가치가 보스에서도 더 커진다.
- Izaro's Prototype 파동 주기: vaal.tools 1.0 툴팁은 **2.5초, 기폭된 위해 요소 피해 30% 감소**. 현행판 문서는 "2초"로 적었다 — 출시 후 확인.
- CQ29·CQ30(아래 장부), 총 포인트 125와 무기 세트 전용 포인트 유무(vaal.tools 계산 기준이며 미확인).
- 데이터가 "1.0.0 preview"다. 출시판 트리가 바뀌면 다시 받아 대조한다.

## 출처 구분
- 내가 엮은 것: 목표 노터블 선택과 순서, 단계 구분, 경로(최단 경로 탐욕 계산, graph.py/plan.py).
- 자료에서 온 것: 노드 문구·연결(공식 트리 데이터), 스킬 태그·수치(vaal.tools), 점수→레벨 대응(vaal.tools).
- 외부와 겹치는 것: 확인 안 함(외부 트리 가이드는 보지 않았다).

## 링크
https://vaal.tools/passive-tree/?cls=shadow&asc=Shadow2&p=kAHCBPsIGbAFuwPCDCWnAqoCvQPqDMkJ0wKIFYUFUJoClgGKBawCrASzAdsCpgTIAmjIAZwDvQWXApwBlQG4B5QEtgRWvAS8BZoFxwesC-IDtwLXBOcHKs0CoAEE4gSBAUy1B-cEK9EBqgWaAVE0cb0HuQHdBRLUDc8Dd5EC0ASEBnKVAfUFjAQzS9ICOLgKwQfrBy5Jvwi9AogB9wGVA48IjAWWD4wBUswDc8cEqALVA9QM1wmdAhaLBQOVCaIB5wFBYPkClgOXCTmKAfwDWZICzgZ3xgSKArMFMsoNowWqBJwG&a=222332223332323323233232223332222322323333223&s=n%3D1%25EB%258B%25A8%25EA%25B3%2584%2BAct%2B1%257E2%2B%252839%25EC%25A0%2590%252C%2B%25EC%2595%25BD%2BLv32%2529%26cls%3Dshadow%26asc%3DShadow2%26p%3DzQ68Gr0DsxbbF48OhBScA70F3Bm8Be8btwLZEK8GnAz8AZUHmwrdBb0U2wy0CkvSAvAKsyGPHswD4geAGrMCiwWYCaIB5wGaBJYD1g6zFvwN%26a%3D33222323223332&s=n%3D2%25EB%258B%25A8%25EA%25B3%2584%2BAct%2B3%257E4%2B%252873%25EC%25A0%2590%252C%2B%25EC%2595%25BD%2BLv55%2529%26cls%3Dshadow%26asc%3DShadow2%26p%3DkAHCBPsIkhiqAr0DsxbTAogVhQXqApYBigWsAt8FgQewA8gBnAO9BZcC_Q22BJIFvAWaBccHrAviA7cC1wSRCPEDrwacDPwBxAZR4gi5Ad0FEqsU2wy0CkvSAvAKwQfiCPwKiAGMBZsNlg_eAcwDugWoAtUD1AzXCbMCiwWYCaIB5wGaBJYD2gr8A7kJvQW9BzLKDc0J%26a%3D233223323332323222322222333332&s=n%3D3%25EB%258B%25A8%25EA%25B3%2584%2BAct%2B5%257E6%2B%25E2%2586%2592%2B%25EB%25A7%25B5%2B%25EC%25B4%2588%25EB%25B0%2598%2B%2528102%25EC%25A0%2590%252C%2B%25EC%2595%25BD%2BLv79%2529%26cls%3Dshadow%26asc%3DShadow2%26p%3DkAHCBPsIyQW7A8IMJacCqgK9A7MW0wKIFYUFUJoClgGKBawCrASzAYEHyAJoyAGcA70FlwKcAZUBuAeUBLYEkgW8BZoFxwesC-IDtwLXBJEI8QPiBIEBTJwM_AGqBZoBUaUBvQe5Ad0FEtQNzwOIA9AEhAZylQH1Bb8ES9ICOLgKwQfrB3e_CL0CiAH3AZUDmw2WD4wBUswDc8cEqALVA9QM1wmzAosFmAmiAecBQWD5ApYDlwnDAfwDWeAIvQW9BzLKDaMFqgQ%26a%3D222332223332323323233322233322223223233332&s=n%3D4%25EB%258B%25A8%25EA%25B3%2584%2B%25EC%2597%2594%25EB%2593%259C%25EA%25B2%258C%25EC%259E%2584%2BA%253A%2BHerald%2Bof%2BIce%2B%2528123%25EC%25A0%2590%2529%26cls%3Dshadow%26asc%3DShadow2%26p%3DkAHCBPsIGbAFuwPCDCWnAqoCvQPqDMkJ0wKIFYUFUJoClgGKBawCrASzAYEHyAJoyAGcA70FlwKcAZUBuAeUBLYEVrwEvAWaBccHrAviA7cC1wTnByrNAqABBOIEgQFMhgGXBhjnBCvRAaoFmgFRNHG9B7kB3QUS1A3PA3eRAtAEhAZylQH1BYwEM0vSAji4CsEH6wcuSb8IvQKIAfcBlQOPCIwFlg-MAVLMA3PHBKgC1QPUDNcJnQIWiwUDlQmiAecBQWD5ApYDjAOLBjmKAfwDWZICzgZ3xgSKArMFMsoNowWqBJwG%26a%3D222332223332323323233232223332222322323333223&s=n%3D4%25EB%258B%25A8%25EA%25B3%2584%2B%25EC%2597%2594%25EB%2593%259C%25EA%25B2%258C%25EC%259E%2584%2BB%253A%2BEmbrace%2Bthe%2BNight%2B%2528121%25EC%25A0%2590%2529&si=0

## PoB 코드
```
eJztmE1vG0UYx-98itGegvRA5nmdmcp2laIClVCLlMK1cu1NY-HY1Xob2ktPFUKCA-JFcECIGxwRL0e-DMcmHwLN7jrEaZu6panaqpfVatf2PvOf3_9naXvnb-9N3X5ZLSbzWb_At33hytloPp7MbvSLj66--1Yszg_e6H04rHev7Fy4NZnmOzToNaduWu6X036RfOHqYXWjrD9e_pK_hoUbTYeLxeXhXtkvtneH4_mnhRsuRuVs_M5_Ny7NdibTuhrW86pwe8PJbHs--qSs36vmt272Cyw2B72rVVm64aie7JfbN8tRv5Bi0Mtnrp7U07Jf4MEXv97_457bGtUO75Lb4HT481fgDr_7232wz_Rm4eqqLI-Gw2u-G-7SOP_a8anyFSrcohzNZ-NhdWdr9ZYv3Gw-Lhf9AqMlUNIAGjxBVEuAaF4AWRABNQUFNI4BMPgYgTxHD4Q-H8UkAEnSCBR8UqCQ0AMlCQKUAhmwN2FgTOqBySIDK3sBtsQIHMkYODJH4GjBQLy3CCIsDKLiDSRiiiDRNIIkUwKlFD0oUwygnDiCKqKAKgUDVfUB1LwoqIkiaGRKYIjJwChFyZu0qMvqzsWdnXJUL_pFMehd2S-rajIuF4PeVl1Xk-u36nJ5zS3q6nIbWeHG5e3uvB2zjaoNowuvCax9YLP0wk1mdfelbsqcdztkF2wTYztq3ocMzeaxmTYzLKvI0DFk-K64jcDHkFE9G2REIBBBg44kfYCfmHxc5kAkCZAso0TBcIkVh3wUEQPUJkMNGbQHcMPAFgATqgGm_NwVADGIAVFABhI0XUVSVQOQaToNTzU6gjSYrqJKweN6wKKnBEKoCMKqCsKWcBVk8ywgIYWTULPaEm2PhKAYBJ8c8xBpCbsm5QjmiY_AR5IOfzAh5Odegm5ZbcxdDE0k7Ua1gbWRB6KnqMwygWbtLV3tvnRstLQ0PDS8rVExPlYxvWvun8--dge__OUO__z84Lcf3AZ6Ola5kM6-cqQxA0sKYhRAzGTdGuacHl1GykVbqaQFfFwxgxIDBgvNdCTPsKrB52PMfDyktuLjanl9zFceVWERScCSkJZ11pi5NLMIbCFn2hY8WIwPqTnHwHSi7D5f6SpPHFeL3xT2lPrjCQnEEPj_qUA1EKjmFa1qwchW5RAF4-MUwabppRBFt-QWwqYYLcttorkuz0ElS54aSloW2_60HDf7vYZupNPN4fffHnzz4_3fvzz86Z7bOufeL6vhdOzmO-7SqHQbSPmP_uxdgzHJOsIJLPLCWAdTTv8p3KPLHaXGBNlD-GgbRS8CFCNrPmo68pNiOMVSlvSJXOUZ1zVW_vwTeMuHuKa9ONKzdJjpqsk45bvr-8yihCOr5dwe4rZoibr2ajINS8959Xq67cDU-_TSO68DsVnwC-K_LtmntOCFc-7i3vVqOCpdvVu6y5Mbu3U2Ib6CJpSQ-KXz4WsHPkcHvrbfK2W_zfx6cNDbPPmK8l-Yrwap
```
