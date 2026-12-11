# 쉐도우 인필트레이터 덫 — 패시브 트리 2차안: Lv90 완성 (2026-12-11)

> **2026-12-11 정정: 이 2차안은 참고용이다.** 쉐도우 전용 노드 치환(시작 지역 35개)을 적용하지 않고 몽크 문구로 평가했다. 현행은 shadow-trap-plan-lv90-c.md(3차안 C).

작성: Claude · 기준 데이터: GGG 공식 트리 1.0.0 preview(커밋 73854d1) · 대상 빌드: #3 쉐도우 현행판 「재무장 덫 공방」
1차안(123점, Lv100 기준)은 shadow-trap-plan.md에 그대로 둔다. 이 문서는 대곤님 지시("90렙에서 빌드가 완성되도록")에 따른 2차안이다.

## 보는 방법
- 링크(vaal.tools, 6개 트리, 열면 "완성 Lv90 A"): vaal-link-lv90.txt
- PoB 코드: shadow_trap_lv90.pobcode (생성 XML: shadow_trap_lv90.xml)
- vaal.tools 표시로 확인함: 30점 약 Lv25 / 69점 약 Lv54 / 96점 Lv73 / 107점 Lv84 / **113점 Lv90**, 전직 8/8. 점수→레벨은 vaal.tools 계산(추정). **주의: vaal.tools의 레벨 계산은 0.x 캠페인(막간 포함, Act 4까지) 기준이라 1.0과 다를 수 있다** — 레벨업 순서표: shadow-trap-levelup-order.md

## 어떻게 만들었나
1. **점수:** vaal.tools 기준 Lv90 = 113점(일반 포인트). 전직 8점은 별도.
2. **목표 고르기:** 꼭 넣을 노터블 10개를 고정했다. Heavy Frost, Thin Ice, Engineering Enigma, Specialty Sapper, Clever Construction, Essence of the Mountain과 방어 4개(Mindful Awareness, Immaterial, Inner Faith, First Principle of the Hollow)다.
   - 나머지는 아래 "가치표"의 점수를 최대화하도록 정수계획으로 골랐다(113점 이하, 시작점에서 연결, 속성 노드 24개 이상).
   - 계산 결과는 이 가치표 아래에서 최적(HiGHS "Optimal")이다. **가치표 자체는 내 판단**이다. PoB 1.0이 없어 피해 계산으로 만든 값이 아니다.
3. **레벨링 순서:** 완성 트리 안에서만 경로를 잇도록 제한했다. 그래서 단계를 거치며 리스펙이 필요 없다.

## 1차안(123점)과 달라진 점
- **뺀 것(10점 절약):** Shattering, Echoing Frost, Vile Wounds, Chakra of Life, Life from Death, Devastating Devices(경로).
- **경로가 바뀐 곳:**
  - Essence of the Mountain을 Attack Damage 4개 + Flow Like Water 쪽으로 간다. 초반 공격 피해가 늘었다.
  - Clever Construction은 Prospero's Pact 쪽 Trap Damage 3개로 간다.
- **합계 비교(1차안 → 2차안):**

  | 항목 | 1차안 | 2차안 |
  |---|---|---|
  | 공격 피해 | 55% | 91% |
  | 위해 요소 피해 | 36% | 60% |
  | 덫 피해 | 12% | 36% |
  | 냉기 피해 | 44% | 60% |
  | 원소 피해 | 84% | 64% |
  | 빙결 축적 | 215% | 171% |
  | 덫 재사용 회복 | 46% | 46% |
  | 재무장 | 45% | 35% |
  | 회피·ES 증가 | 248% | 260% |
  | 생명력 증가 | 3% | 0% |

- **주의:** 빙결 축적이 줄었다. 보스 빙결이 늦으면 Shattering(7점)을 먼저 되살린다. 생명력 노드는 거의 없는 ES·회피 중심 트리다. 생명력 부족은 장비로 메우는 전제다(검증 필요).

## 단계별 찍는 순서

### 1단계 (Act 1~2, 약 Lv25, 누계 30점)
| 순서 | 목표 노터블 | +점 | 누계 | 효과 | 지나가는 노드 |
|---|---|---|---|---|---|
| 1 | **Essence of the Mountain** | +11 | 11 | Gain 5% of Damage as Extra Cold Damage / 20% increased Freeze Buildup | Attack Damage, Evasion and Energy Shield, Flow Like Water, Freeze Buildup, Mindful Awareness, Step Like Mist |
| 2 | **Concussive Attack** | +7 | 18 | 15% increased Stun Buildup / 25% increased Attack Damage | Attack Damage, Attribute, Freeze Buildup |
| 3 | **Engineering Enigma** | +8 | 26 | Skills which Throw Traps have +1 Cooldown Use | Attribute, Hazard Area of Effect, Trap Cooldown Recovery Rate |
| 4 | **Specialty Sapper** | +2 | 28 | Electrocute you inflict with Hazards can be Consumed an additional time / Freeze you inflict with Hazards can be Consumed an additional time / Hazards have 10% Surpassing Chance to Rearm | Hazard Area of Effect and Trap Cooldown Recovery Rate |
| 5 | **Catalytic Trigger** | +2 | 30 | 10% chance per Ailment on Enemies you kill to gain a Cooldown use of your Traps | Surpassing Trap Rearm Chance |

### 2단계 (Act 3~4, 약 Lv54, 누계 69점)
| 순서 | 목표 노터블 | +점 | 누계 | 효과 | 지나가는 노드 |
|---|---|---|---|---|---|
| 1 | **Immaterial** | +4 | 34 | 50% increased Evasion Rating if Energy Shield Recharge has started in the past 2 seconds / 30% increased Evasion Rating while you have Energy Shield | Evasion and Energy Shield |
| 2 | **Thin Ice** | +9 | 43 | 20% increased Freeze Buildup / 50% increased Damage with Hits against Frozen Enemies | Attribute, Cold Damage |
| 3 | **Heavy Frost** | +1 | 44 | 20% increased Freeze Buildup / Hits ignore non-negative Elemental Resistances of Frozen Enemies |  |
| 4 | **Inner Faith** | +8 | 52 | 20% increased Evasion Rating / 20% increased maximum Energy Shield / 25% reduced effect of Curses on you | Attribute, Evasion and Energy Shield |
| 5 | **Harness the Elements** | +14 | 66 | 20% increased Damage for each type of Elemental Ailment on Enemy | Attribute, Elemental Damage and Freeze Buildup |
| 6 | **First Principle of the Hollow** | +3 | 69 | 20% increased Evasion Rating / 20% increased maximum Energy Shield / +5% to Cold Resistance / +5% to Lightning Resistance | Deflection and Energy Shield Delay, Evasion and Energy Shield |

### 3단계 (Act 5~6 → 맵, 약 Lv73, 누계 96점)
| 순서 | 목표 노터블 | +점 | 누계 | 효과 | 지나가는 노드 |
|---|---|---|---|---|---|
| 1 | **Clever Construction** | +7 | 76 | +1 to Level of all Trap Skills / +1 to Trap Limit | Prospero's Pact, Trap Cooldown Recovery Rate, Trap Damage |
| 2 | **Climate Change** | +10 | 86 | Gain 25% of Cold Damage as Extra Fire Damage against Frozen targets / 20% increased Freeze Buildup | Attribute, Cold and Fire Damage, Freeze Buildup |
| 3 | **Escalating Mayhem** | +8 | 94 | 10% increased Damage for each Hazard triggered in the last 8 seconds, up to 50% | Attribute, Hazard Damage |
| 4 | **Efficient Contraptions** | +2 | 96 | Hazards have 15% Surpassing Chance to Rearm | Hazard Rearm Chance |

### 4단계 (맵, 약 Lv84, 누계 107점)
| 순서 | 목표 노터블 | +점 | 누계 | 효과 | 지나가는 노드 |
|---|---|---|---|---|---|
| 1 | **Nature's Bite** | +3 | 99 | 20% increased Elemental Damage / 15% increased chance to inflict Ailments | Ailment Chance and Elemental Damage |
| 2 | **Shimmering** | +1 | 100 | 10% faster start of Energy Shield Recharge / 20% increased Evasion Rating if you haven't been Hit Recently / 3% increased Movement Speed while you have Energy Shield |  |
| 3 | **Coming Calamity** | +3 | 103 | 40% increased Cold Damage while affected by Herald of Ice / 40% increased Fire Damage while affected by Herald of Ash / 40% increased Lightning Damage while affected by Herald of Thunder | Herald Damage |
| 4 | **First Teachings of the Keeper** | +3 | 106 | +5% to Fire Resistance / +5% to Chaos Resistance / Gain Deflection Rating equal to 8% of Evasion Rating / 10% faster start of Energy Shield Recharge | Deflection and Energy Shield Delay |
| 5 | **The Hollowkeeper** | +1 | 107 | 50% reduced effect of Curses on you / 35% reduced Effect of Non-Damaging Ailments on you |  |

### 5단계 (약 Lv85~90, 누계 113점)
작은 노드 6개: Lightning Damage(12% increased Lightning Damage), Hazard Damage(12% increased Hazard Damage), Hazard Damage(12% increased Hazard Damage), Freeze Buildup and Cold Damage(8% increased Cold Damage / 8% increased Freeze Buildup), Freeze Buildup and Cold Damage(8% increased Cold Damage / 8% increased Freeze Buildup), Attack Speed(3% increased Attack Speed). Lightning Damage는 Hazard Damage 2개로 가는 연결 노드다.

### 완성 B: Embrace the Night (113점)
A에서 Coming Calamity와 Herald Damage 2개(3점)를 빼고, **Embrace the Night(1점) + Life from Death(2점)**를 넣는다.

### 전직(8점)
Lord's Labyrinth → The Grand Heist(Izaro) → Expert Planning → Stolen Sight. 1차안과 같다.

## Lv90 이후(91~100, 약 10점) 되살릴 순서
Shattering(7) → Life from Death(2, A안) → Chakra of Life(3)·Vile Wounds(6)·Echoing Frost(4). 점수는 완성 트리에서 새로 찍는 노드 수다.

## 경로 점수 검증
- 1차안 목표 그대로 최소 점수를 계산하면 122점이다. 1차안은 123점이었다.
- 2차안은 가치 최대화로 다시 골랐으므로 같은 비교는 해당하지 않는다.

## 가치표 (판단, 검증 필요)
| 노터블 | 가치(판단) |
|---|---|
| Concussive Attack | 5 |
| Shattering | 4 |
| Echoing Frost | 6 |
| Catalytic Trigger | 5 |
| Harness the Elements | 8 |
| Climate Change | 22 |
| Escalating Mayhem | 10 |
| Efficient Contraptions | 8 |
| Nature's Bite | 5 |
| Vile Wounds | 7 |
| Coming Calamity | 8 |
| Wild Storm | 5 |
| Endless Blizzard | 4 |
| Exploit the Elements | 5 |
| Wasting | 6 |
| Glaciation | 3 |
| Fate Finding | 3 |
| Exposed to the Cosmos | 2 |
| Shimmering | 3 |
| Chakra of Life | 4 |
| Life from Death | 3 |
| First Teachings of the Keeper | 5 |
| The Hollowkeeper | 4 |
| Embracing Frost | 3 |
| Chakra of Breathing | 4 |
| Enhanced Reflexes | 5 |
| Spectral Ward | 4 |
| Pure Energy | 5 |
| Escape Velocity | 4 |
| Shadow Dancing | 3 |
| The Soul Meridian | 4 |
| Dampening Shield | 4 |
| Melding | 4 |
| Kite Runner | 3 |
| Mystic Stance | 2 |
| Pefected Priming | 1 |
| Delayed Danger | 1 |
| Mechanical Genius | 2 |
| Distracted Target | 2 |
| Biting Frost | 3 |
| Unbound Forces | 2 |
| Lucidity | 2 |
| Icebreaker | 2 |
| Slippery Ice | 1 |
| Shimmering Mirage | 2 |
| Step Like Mist | 2 |
| Flow Like Water | 2 |

| 작은 노드 문구(정규식) | 가치 |
|---|---|
| Trap Cooldown Recovery | 1.5 |
| Hazard Damage | 2.4 |
| Trap Damage | 2.4 |
| increased Cold Damage | 2.0 |
| increased Elemental Damage | 1.8 |
| increased Attack Damage | 1.8 |
| Freeze Buildup | 0.8 |
| Rearm | 1.5 |
| Evasion Rating / .*Energy Shield | 1.0 |
| maximum Life | 1.2 |
| to any Attribute | 0.25 |
| Attack Cold Damage | 2.0 |
| Elemental Damage with Attacks | 2.0 |
| Herald | 0.5 |

## 미확인
- 가치표(위). PoB 1.0으로 노터블별 기여를 계산해 다시 돌린다(pcst.py).
- 총 포인트(Lv90=113점)는 vaal.tools 계산 기준이다.
- CQ26·CQ29·CQ30, Izaro 파동 2.5초·기폭 피해 30% 감소(F124).
- 데이터가 "preview"다.

## 출처 구분
- 내가 엮은 것: 필수 목록, 가치표, 계산 방식(pcst.py / steiner.py / plan.py)
- 자료에서 온 것: 노드 문구·연결(공식 트리), 점수→레벨(vaal.tools)
- 외부와 겹치는 것: 외부 트리 가이드는 보지 않았다

## 링크
https://vaal.tools/passive-tree/?cls=shadow&asc=Shadow2&p=kAHCBJQJsAW7A7YD4QarAswCxgaLDOgBrAiIAo4BogqLBc0EhQUETJoClgG2B6cEBbMB1AGHAaYEyAJoyAGcA74C_wKXApwBlQG4B5QEtgSSBbwH1wWKBawL4gO3AtcE5wcq7QPGAqACzQG1B-cE_AGqBZoBUaUBvQeWB58JYrQHiAPQBIQGcpUBtAqdAzi4CrUH9wcuSeQB3gP9Ar0Cow6ZCIkMjAFSvwS_A4gBqALVA9QMgAt0FosFA-sBqgfKA2D5ApYDlwnDAekC7AGSAs4Gd8YE7wfiCegDowWqBFI&a=3322322223332223222332232333322322333&s=n%3D1%25EB%258B%25A8%25EA%25B3%2584%2BAct%2B1%257E2%2B%252830%25EC%25A0%2590%2529%26cls%3Dshadow%26asc%3DShadow2%26p%3DmDvkFdgJkyKcA70F3Bm8B-8ZtwKIF5wM_AGVB_gPnwmeC9sMtAqdA_AK5RXdKf4HsAOpG4oBiwWYCaMHlgOFMw%26a%3D223233&s=n%3D2%25EB%258B%25A8%25EA%25B3%2584%2BAct%2B3%257E4%2B%252869%25EC%25A0%2590%2529%26cls%3Dshadow%26asc%3DShadow2%26p%3DkAHCBLUV4Qb3BLkUtAqwC9gJhQUE5gKWAbYHpwQFswHUAa0FyAJoyAGcA74C_wKXAv0NtgSSBbwH4QqsC-IDtwLoDKAKnAz8AcQGUaUBvQeWB58JngvbDLQKnQPwCrUH7gjkAd4DugXFIt4B_geIAagC1QPUDIALigGLBZgJoweWA9oKtQ29Be8Hyg3NCQ%26a%3D323222233322232232323322333&s=n%3D3%25EB%258B%25A8%25EA%25B3%2584%2BAct%2B5%257E6%2B%25E2%2586%2592%2B%25EB%25A7%25B5%2B%252896%25EC%25A0%2590%2529%26cls%3Dshadow%26asc%3DShadow2%26p%3DkAHCBMQOuwO2A-EGqwLMArkUrAiIArAL2AmFBQRMmgKWAbYHpwQFswHUAa0FyAJoyAGcA74C_wKXApwBlQG4B5QEtgSSBbwH4QqsC-IDtwLXBJEIswagAs0BnAz8AaoFmgFRpQG9B5YHnwlitAeIA9AEhAZylQG0Cp0DOLgKtQf3B3fkAd4D_QK9AsUijAFSvwS_A4gBqALVA9QMgAuKAYsFmAnKA2D5ApYDlwnDAdUE4Ai9Be8H4gnoA6MFqgRS%26a%3D3322322223332223222332232333322322333&s=n%3D4%25EB%258B%25A8%25EA%25B3%2584%2B%25EB%25A7%25B5%2B%2528107%25EC%25A0%2590%2529%26cls%3Dshadow%26asc%3DShadow2%26p%3DkAHCBJQJsAW7A7YD4QarAswCuRSsCIgCsAvYCYUFBEyaApYBtgenBAWzAdQBrQXIAmjIAZwDvgL_ApcCnAGVAbgHlAS2BJIFvAfhCqwL4gO3AtcE5wcq7QPGAqACzQGGAZcGGOcE_AGqBZoBUaUBvQeWB58JYrQHiAPQBIQGcpUBtAqdAzi4CrUH9wcuSeQB3gP9Ar0Cow6iFIwBUr8EvwOIAagC1QPUDIALdBaLBQOVCcoDYPkClgOMA4sGwwHVBJICzgZ3xgTvB-IJ6AOjBaoEUg%26a%3D3322322223332223222332232333322322333&s=n%3D%25EC%2599%2584%25EC%2584%25B1%2BLv90%2BA%253A%2BHerald%2Bof%2BIce%2B%2528113%25EC%25A0%2590%2529%26cls%3Dshadow%26asc%3DShadow2%26p%3DkAHCBJQJsAW7A7YD4QarAswCxgbzDawIiAKOAaIKiwXNBIUFBEyaApYBtgenBAWzAdQBrQXIAmjIAZwDvgL_ApcCnAGVAbgHlAS2BJIFvAfXBYoFrAviA7cC1wTnByrtA8YCoALNAYYBlwYY5wT8AaoFmgFRpQG9B5YHnwlitAeIA9AEhAZylQG0Cp0DOLgKtQf3By5J5AHeA_0CvQKjDpkIiQyMAVK_BL8DiAGoAtUD1AyAC3QWiwUD6wGqB8oDYPkClgOMA4sGwwHVBJICzgZ3xgTvB-IJ6AOjBaoEUg%26a%3D3322322223332223222332232333322322333&s=n%3D%25EC%2599%2584%25EC%2584%25B1%2BLv90%2BB%253A%2BEmbrace%2Bthe%2BNight%2B%2528113%25EC%25A0%2590%2529&si=4

## PoB 코드
```
eJztmD-PG0UYh3s-xWirQ3rh5v07M5Ht6IICREIJUgJt5NhzOQufHa03R9KkimhoEB0dHbQI8YUoST4Emt31cT6s5BJh5YBrRqMdr2fmfZ_fU-zg-pPjuTvJ9Wq2XAwr_NBXLi8my-ls8XBYfXHv4w9idX303uDzcXN05_DG49m8rNBo0E7dPJ_k-bBKvnLNuH6Ymy_X_-TvY-Um8_FqdXt8nIfV3aPxdPl15carSV5MP_pr4dbicDZv6nGzrCt3PJ4t7i4nX-Xmk3r5-NGwwmp_NLhX5-zGk2Z2ku8-ypNhpdVoUGaumTXzPKzwxbc___Hrc3cwaRw-I7fH_uWP371fuabO-fRIeN_3R7o1HVaycZbyhCq3ypPlYjqunx5sLvnKLZbTvBpWQYMBejYBRPMCqCkooHEMgMHHCOQ5eiBkNiAxCUCSNAKFhB4oSRCgFMiAvQkDk0UG5mgGrOwF2BIjcCRj4GjBQLy3CEJRA4iKN5CIKYIkIg-STAmUURIoUwygnDiCKqKAmhcFNVEEoxSl1HnV5PrpzcPDPGlWw6oaDe6c5LqeTfNqNDhomnr24HGT18_cqqlvd_ev3DQ_6efd5foylAJUbrZo-sVu174i5f6lk_tndtkvHdzsI53pIz8Tt2dpV31EEQhEwGIMwlRKqQna9sbk42aPiSSVURmQDBGQgiEghzIXMmrHACgiBiimEVBZGFAtIKCGQslZViz4dX0wcHk3oRpgKsfaYIgCMpCg6SZPpmk7VWq0ZstHH4ExmL4JZ-gxgBAqghCHtCaPVXXNX0jhPIWstmbRIyEoBsELcakhlt8n5QjmiRMYkljHK5gQ8s6o7Y_ZFam7Vteclo2u7n3_-h63_W5paHvwSuw3rtbh0Ze0QNci2Pao46SrfMvPBfLCZ_Kiz8z9_s337sVPv7m9ZLvODWksJyc9myCjcDZGJvK6LDGlXSYqKDFgsECA0UjePGOqGk6TJhiAQtllW-qkJO0i2eNkAiwJaZ1DjcmAzSwCWyiV_VsyOQamc_n05cmWlBLH7VnF08TGEPhtc6saCFTLaTczbGRr3KNg3JpnSaepZtPUZbuMSS9vwvvbdiS11HcYtCXdTfx79Ho0uua3TSvJu4AbpHdD6wP0YddCwJjkf2cFtVM3-ITbDBG9CFCMrGXUdEmc4UN8rTk40j_jD9NNi3Aqq692iUUJ24wSLVGfJk2m4cou78QuL394_vL5L-6zk-TdwTX3aa7H86lbHrpbk-z2EPkS6EZDCuedk7z6U_F41EuuH18AupJQJyETxt2oSDDYlZD-M0K6cc3dPH5QjyfZNUfZ3Z49PGoul5S4vLB7M0lI_K_w05WT3spJGzbCSFdOeudO2i8fq0eD_fMfzP8EHr6W_g==
```
