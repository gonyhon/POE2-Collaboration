# 쉐도우 덫 빌드 · 패시브 트리 6차안 G (혼합안 보수, 2026-12-13)

결정(대곤님, 2026-12-13): 전수 재점검(../shadow-trap-tree-fullscope-recheck-2026-12-13.md) 결과 중 **보수안**(실행 7: 빙결 3종 유지)을 채택.

## 트리 F와 달라진 점
- 추가: 자연의 이빨(Nature's Bite), 살상 본능(Killer Instinct), 메아리 화염(Echoing Flames), Weak Points(경로상 노드)
- 제거: Paralysed in Fear, Concussive Attack, Catalytic Trigger(기폭 발동), Efficient Contraptions(효율적인 장치), Coming Calamity(다가오는 대재난)
- 유지: 기후 변화·결빙·Shattering(빙결 3종), Escalating Mayhem, Clever Construction
- 가치(판단 모델, 재사용 계수 2배 기준): 161.9 → 195.6. 생존 합 31.3 그대로. 속성 노드 34 → 33(힘 17 / 민첩 8 / 지능 8).
- Weak Points는 시작 근처 경로에 있어 7점째에 찍힌다. 피해 상태이상(점화) 조건이라 화염층(52레벨) 전에는 피해 16% 부분이 꺼져 있다.

## 순서 변경 (2026-12-13, 대곤님 지적)
- 처음 순서는 Shattering 다음에 자연의 이빨(속성 12개를 지나 15점)을 찍었다. 저레벨에 너무 멀다는 지적으로 바꿨다.
- 지금 순서: Shattering → 철저한 계획(2점) → 살상 본능(6점) → 메아리 서리(6점) → 공학의 수수께끼 → 공병 특기 → 무형 → 얇은 얼음 → 우주 노출 → 결빙 → 자연의 이빨.
- 2차 변경(같은 날, 보스 딜 부족): 무형 다음 속성 노드 길이 냉기 노드와 겹쳐서, 얇은 얼음(언 적에게 명중 피해 50%, 50점)·우주 노출(냉기 관통 18%, 55점)·결빙(63점)을 자연의 이빨(66점)보다 먼저 찍는다. 67점 이후는 같다.
- 메아리 서리(최근 냉각 시 원소 피해 30% 증가)는 원래 G에 있던 노드다. 동결의 덫이 냉각을 걸어서 초반부터 켜진다. 94점에서 29점으로 앞당겼다.
- 완성 트리(113점)는 같다. 순서만 바뀌었다. 속성 노드의 힘·민·지 배분은 같은 누적 패턴(힘 우선)으로 다시 붙였다.

## 지금 캐릭터에서 할 일 (리스펙)
트리 F 순서대로 찍어 왔다면, 지금까지 찍은 번호 안에 있는 아래 노드를 환급하고 G 순서로 다시 찍는다. 저레벨이라 금화 비용이 작다.

| F 순서 번호 | 환급할 노드 |
|---|---|
| 8 | Skill Speed |
| 11 | Attribute |
| 12 | Immobilisation Buildup |
| 13 | Paralysed in Fear |
| 14 | Attack Damage |
| 15 | Attack Damage |
| 16 | Attack Damage |
| 17 | Concussive Attack |
| 29 | Hazard Area of Effect |
| 30 | Hazard Area of Effect |
| 34 | Surpassing Trap Rearm Chance |
| 35 | Catalytic Trigger |

- 환급 뒤 아래 순서표의 1번부터 대조해 빠진 노드를 채운다.

## 요약표 (레벨은 vaal.tools 0.x 기준 추정)
| 단계 | 포인트 | 레벨(추정) | 노터블 | 한글 | 경로 |
|---|---|---|---|---|---|
| 1단계 | 1–15 | 2–12 | **Shattering** | 산산조각의 | Attack Damage×4 → Nimble Hands → Attack Damage → Weak Points → Attack Damage → 속성(힘)×3 → Freeze Buildup×3 → Shattering |
| 1단계 | 16–17 | 13–14 | **Careful Planning** | 철저한 계획 | Skill Speed → Careful Planning |
| 1단계 | 18–23 | 15–20 | **Killer Instinct** | 살상 본능 | 속성(힘)×3 → Attack Damage×2 → Killer Instinct |
| 1단계 | 24–29 | 21–24 | **Echoing Frost** | 메아리 서리 | 속성(힘) → 속성(민) → 속성(지) → Elemental Damage×2 → Echoing Frost |
| 1단계 | 30–35 | 25–28 | **Engineering Enigma** | 공학의 수수께끼 | 속성(민) → 속성(지) → Hazard Area of Effect → Trap Cooldown Recovery Rate×2 → Engineering Enigma |
| 2단계 | 36–37 | 29–30 | **Specialty Sapper** | 공병 특기 | Hazard Area of Effect and Trap Cooldown Recovery Rate → Specialty Sapper |
| 2단계 | 38–41 | 31–34 | **Immaterial** | 무형 | Evasion and Energy Shield×3 → Immaterial |
| 2단계 | 42–50 | 34–41 | **Thin Ice** | 얇은 얼음 | 속성(힘) → 속성(민) → 속성(힘) → 속성(지) → 속성(힘)×2 → Cold Damage×2 → Thin Ice |
| 2단계 | 51–55 | 42–44 | **Exposed to the Cosmos** | 우주 노출 | 속성(민) → 속성(지) → Cold Penetration×2 → Exposed to the Cosmos |
| 2단계 | 56–63 | 45–50 | **Deep Freeze** | 결빙 | 속성(힘)×2 → 속성(민) → 속성(지) → 속성(힘) → Freeze Buildup×2 → Deep Freeze |
| 2단계 | 64–66 | 51–51 | **Nature's Bite** | 자연의 이빨 | Ailment Chance and Elemental Damage×2 → Nature's Bite |
| 2단계 | 67–67 | 52–52 | **Heavy Frost** | 무거운 서리 | Heavy Frost |
| 2단계 | 68–72 | 53–55 | **Inner Faith** | 내면의 믿음 | 속성(민) → 속성(지) → Evasion and Energy Shield×2 → Inner Faith |
| 3단계 | 73–75 | 55–55 | **Pliable Flesh** | 순응적인 육체 | Life Recoup×2 → Pliable Flesh |
| 3단계 | 76–78 | 55–56 | **First Principle of the Hollow** | 텅 빈 자의 첫 번째 원칙 | Deflection and Energy Shield Delay → Evasion and Energy Shield → First Principle of the Hollow |
| 3단계 | 79–85 | 56–62 | **Clever Construction** | 교묘한 구조물 | Trap Damage×3 → Prospero's Pact → Trap Cooldown Recovery Rate×2 → Clever Construction |
| 3단계 | 86–94 | 63–71 | **Climate Change** | 기후 변화 | 속성(힘)×2 → 속성(민) → 속성(지) → 속성(힘) → Freeze Buildup → Cold and Fire Damage×2 → Climate Change |
| 3단계 | 95–96 | 72–73 | **Echoing Flames** | 메아리 화염 | Elemental Damage → Echoing Flames |
| 4단계 | 97–102 | 74–79 | **Escalating Mayhem** | 격화되는 아수라장 | 속성(민) → 속성(지) → Hazard Damage×3 → Escalating Mayhem |
| 4단계 | 103–105 | 80–82 | **Chakra of Life** | 생명의 차크라 | Life Recoup×2 → Chakra of Life |
| 4단계 | 106–107 | 83–84 | **Mindful Awareness** |  | Evasion and Energy Shield → Mindful Awareness |
| 5단계 | 108–108 | 85–85 | Trap Cooldown Recovery Rate |  | Trap Cooldown Recovery Rate |
| 5단계 | 109–109 | 86–86 | Trap Cooldown Recovery Rate |  | Trap Cooldown Recovery Rate |
| 5단계 | 110–111 | 87–88 | Trap Cooldown Recovery Rate |  | Hazard Area of Effect and Trap Cooldown Recovery Rate → Trap Cooldown Recovery Rate |
| 5단계 | 112–112 | 89–89 | Hazard Damage |  | Hazard Damage |
| 5단계 | 113–113 | 90–90 | Physical Damage and Life Recoup |  | Physical Damage and Life Recoup |

## 파일
- vaal.tools 링크: vaal-link-lv90-g.txt (5단계 30·69·96·107·113점, 2026-12-13 가져오기 확인: 113/125, 전직 8/8)
- PoB 코드: shadow_trap_lv90_g.pobcode / XML: shadow_trap_lv90_g.xml
- 노드 목록: final-lv90-ilp-h-R6-lockcdr2.json, 순서: order-lv90-g.json, 생성: gen_g.py, vaal_g.py, gen_g_doc.py

## 미확인
- 레벨 추정은 0.x 캠페인 기준이다(1.0과 다를 수 있음).
- 살상 본능의 생명력 가득 유지율(CQ74). 메아리 화염·Weak Points는 점화가 실제로 걸려야 켜진다(화염 덫, 52레벨 이후).
