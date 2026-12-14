# 쉐도우 덫 빌드 · 패시브 트리 G2 (냉기 엔진, 2026-12-15)

근거: 엮는 자의 덫 제외(F238) 후 재점검(../shadow-trap-tree-fullscope-recheck-2026-12-13.md 10절). 대곤님 요청으로 G2 파일 생성(2026-12-15).

## 트리 G와 달라진 점
- 1~94점은 G와 같다(기후 변화까지).
- 95점부터: 메아리 화염(Echoing Flames)·원소 피해 소형·위해 요소 피해 소형 1개 → 다가오는 대재난(Coming Calamity, 얼음의 전령 영향 중 냉기 피해 40% 증가)·전령 피해 소형 2개. 속성 노드 위치 1개 조정.
- 이유: 화염층이 없어 점화 조건 노드(메아리 화염)가 거의 꺼진다. 가치표(NOFIRE) 200.6 → 203.4.
- 전제: 얼음의 전령 상시 유지.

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
| 3단계 | 95–98 | 72–75 | **Coming Calamity** | 다가오는 대재난 | 속성(민) → Herald Damage×2 → Coming Calamity |
| 4단계 | 99–103 | 76–80 | **Escalating Mayhem** | 격화되는 아수라장 | 속성(지) → Hazard Damage×3 → Escalating Mayhem |
| 4단계 | 104–106 | 81–83 | **Chakra of Life** | 생명의 차크라 | Life Recoup×2 → Chakra of Life |
| 4단계 | 107–108 | 84–85 | **Mindful Awareness** |  | Evasion and Energy Shield → Mindful Awareness |
| 5단계 | 109–110 | 86–87 | Trap Cooldown Recovery Rate |  | Trap Cooldown Recovery Rate×2 |
| 5단계 | 111–112 | 88–89 | Trap Cooldown Recovery Rate |  | Hazard Area of Effect and Trap Cooldown Recovery Rate → Trap Cooldown Recovery Rate |
| 5단계 | 113–113 | 90–90 | Physical Damage and Life Recoup |  | Physical Damage and Life Recoup |

## 파일
- vaal.tools 링크: vaal-link-lv90-g2.txt (5단계 30·69·96·107·113점, G와 같은 인코더. vaal.tools 가져오기 확인 전)
- PoB 코드: shadow_trap_lv90_g2.pobcode / XML: shadow_trap_lv90_g2.xml
- 노드 목록: final-lv90-ilp-h-R6-nofire-keepg66.json, 순서: order-lv90-g2.json, 생성: gen_g2.py, vaal_g2.py, gen_g2_doc.py

## 미확인
- 레벨 추정은 0.x 캠페인 기준이다(1.0과 다를 수 있음).
- 살상 본능의 생명력 가득 유지율(CQ74). Weak Points의 '피해 상태 이상'은 화살침 덫 중독으로 켜지는 것으로 본다(추정). 기후 변화 유지는 판단(10절 민감도: 사실상 동률).
