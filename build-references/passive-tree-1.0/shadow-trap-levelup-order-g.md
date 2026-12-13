# 쉐도우 덫 빌드 · 패시브 트리 6차안 G (혼합안 보수, 2026-12-13)

결정(대곤님, 2026-12-13): 전수 재점검(../shadow-trap-tree-fullscope-recheck-2026-12-13.md) 결과 중 **보수안**(실행 7: 빙결 3종 유지)을 채택.

## 트리 F와 달라진 점
- 추가: 자연의 이빨(Nature's Bite), 살상 본능(Killer Instinct), 메아리 화염(Echoing Flames), Weak Points(경로상 노드)
- 제거: Paralysed in Fear, Concussive Attack, Catalytic Trigger(기폭 발동), Efficient Contraptions(효율적인 장치), Coming Calamity(다가오는 대재난)
- 유지: 기후 변화·결빙·Shattering(빙결 3종), Escalating Mayhem, Clever Construction
- 가치(판단 모델, 재사용 계수 2배 기준): 161.9 → 195.6. 생존 합 31.3 그대로. 속성 노드 34 → 33(힘 18 → 17).
- 덫 재사용 회복 소형 노드가 늘었다(Trap Cooldown Recovery Rate 6개).
- Weak Points는 시작 근처 경로에 있어 7점째에 찍힌다. 피해 상태이상(점화) 조건이라 화염층(52레벨) 전에는 피해 16% 부분이 꺼져 있다.
- 메아리 화염은 92~96점(약 69~73레벨)에 찍는다. 화염층 이후다.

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

- 환급 뒤 G 순서표의 1번부터 대조해 빠진 노드를 채운다. 6번째 점부터 경로가 달라진다.

## 요약표 (레벨은 vaal.tools 0.x 기준 추정)
| 단계 | 포인트 | 레벨(추정) | 노터블 | 한글 | 경로 |
|---|---|---|---|---|---|
| 1단계 | 1–15 | 2–12 | **Shattering** | 산산조각의 | Attack Damage×4 → Nimble Hands → Attack Damage → Weak Points → Attack Damage → Attribute×3 → Freeze Buildup×3 → Shattering |
| 1단계 | 16–30 | 13–25 | **Nature's Bite** | 자연의 이빨 | Attribute×12 → Ailment Chance and Elemental Damage×2 → Nature's Bite |
| 2단계 | 31–35 | 26–28 | **Engineering Enigma** | 공학의 수수께끼 | Attribute → Hazard Area of Effect → Trap Cooldown Recovery Rate×2 → Engineering Enigma |
| 2단계 | 36–37 | 29–30 | **Specialty Sapper** | 공병 특기 | Hazard Area of Effect and Trap Cooldown Recovery Rate → Specialty Sapper |
| 2단계 | 38–39 | 31–32 | **Careful Planning** | 철저한 계획 | Skill Speed → Careful Planning |
| 2단계 | 40–42 | 33–34 | **Killer Instinct** | 살상 본능 | Attack Damage×2 → Killer Instinct |
| 2단계 | 43–46 | 34–37 | **Immaterial** | 무형 | Evasion and Energy Shield×3 → Immaterial |
| 2단계 | 47–52 | 38–43 | **Thin Ice** | 얇은 얼음 | Attribute×3 → Cold Damage×2 → Thin Ice |
| 2단계 | 53–57 | 44–46 | **Deep Freeze** | 결빙 | Attribute×2 → Freeze Buildup×2 → Deep Freeze |
| 2단계 | 58–60 | 47–47 | **Exposed to the Cosmos** | 우주 노출 | Cold Penetration×2 → Exposed to the Cosmos |
| 2단계 | 61–61 | 48–48 | **Heavy Frost** | 무거운 서리 | Heavy Frost |
| 2단계 | 62–69 | 49–54 | **Inner Faith** | 내면의 믿음 | Attribute×5 → Evasion and Energy Shield×2 → Inner Faith |
| 3단계 | 70–72 | 55–55 | **Pliable Flesh** | 순응적인 육체 | Life Recoup×2 → Pliable Flesh |
| 3단계 | 73–75 | 55–55 | **First Principle of the Hollow** | 텅 빈 자의 첫 번째 원칙 | Deflection and Energy Shield Delay → Evasion and Energy Shield → First Principle of the Hollow |
| 3단계 | 76–82 | 55–59 | **Clever Construction** | 교묘한 구조물 | Trap Damage×3 → Prospero's Pact → Trap Cooldown Recovery Rate×2 → Clever Construction |
| 3단계 | 83–91 | 60–68 | **Climate Change** | 기후 변화 | Attribute×5 → Freeze Buildup → Cold and Fire Damage×2 → Climate Change |
| 3단계 | 92–96 | 69–73 | **Echoing Flames** | 메아리 화염 | Elemental Damage×2 → Echoing Frost → Elemental Damage → Echoing Flames |
| 4단계 | 97–102 | 74–79 | **Escalating Mayhem** | 격화되는 아수라장 | Attribute×2 → Hazard Damage×3 → Escalating Mayhem |
| 4단계 | 103–105 | 80–82 | **Chakra of Life** | 생명의 차크라 | Life Recoup×2 → Chakra of Life |
| 4단계 | 106–107 | 83–84 | **Mindful Awareness** |  | Evasion and Energy Shield → Mindful Awareness |
| 5단계 | 108–109 | 85–86 | Trap Cooldown Recovery Rate |  | Trap Cooldown Recovery Rate → Trap Cooldown Recovery Rate |
| 5단계 | 110–111 | 87–88 | Trap Cooldown Recovery Rate |  | Hazard Area of Effect and Trap Cooldown Recovery Rate → Trap Cooldown Recovery Rate |
| 5단계 | 112–112 | 89–89 | Hazard Damage |  | Hazard Damage |
| 5단계 | 113–113 | 90–90 | Physical Damage and Life Recoup |  | Physical Damage and Life Recoup |

## 파일
- vaal.tools 링크: vaal-link-lv90-g.txt (5단계 30·69·96·107·113점. 가져오기 확인: 113/125, 전직 8/8, 2026-12-13)
- PoB 코드: shadow_trap_lv90_g.pobcode / XML: shadow_trap_lv90_g.xml
- 노드 목록: final-lv90-ilp-h-R6-lockcdr2.json, 순서: order-lv90-g.json, 생성: gen_g.py, vaal_g.py

## 미확인
- 레벨 추정은 0.x 캠페인 기준이다(1.0과 다를 수 있음).
- 살상 본능의 생명력 가득 유지율(CQ74). 메아리 화염·Weak Points는 점화가 실제로 걸려야 켜진다(화염 덫, 52레벨 이후).
