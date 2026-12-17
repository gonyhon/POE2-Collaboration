# 드루이드 오라클 식물 빌드 · 패시브 트리 (Lv90, 115점, 2026-12-17)

근거: ../plant-1.0/oracle-plant-build-2026-12-17.md 5절. 가치표 plant_val.py, 정수계획 plant_pcst.py(생존 하한 40, 최적해), 산출물 gen_plant.py.

- 115점 = 레벨 89 + 퀘스트 24 + 오라클 패시브 포인트 2(보이지 않는 길 경로·얽힌 현실 경로).
- "(오라클)" 노드는 보이지 않는 길(전직)을 찍어야 찍을 수 있다. 첫 트라이얼에서 보이지 않는 길을 먼저 고른다.
- 속성 노드 31개(힘 15 / 지능 11 / 민첩 5). 민첩 5는 맹독성 영역(창) 갈래 준비용이다. 갈래를 쓰지 않으면 힘·지능으로 바꿔도 된다.
- 레벨 추정은 쉐도우 표(vaal.tools 0.x 기준)를 그대로 쓴 대략값이다. 오라클 패시브 포인트 2개만큼 실제로는 조금 빠르다.

## 링크
- vaal.tools: vaal-link-druid-plant-lv90.txt (5단계 저장: 30·60·85·100·115점)
- PoB: druid_plant_lv90.pobcode (같은 5단계)

## 요약표
| 단계 | 포인트 | 레벨(추정) | 노터블 | 한글 | 경로 |
|---|---|---|---|---|---|
| 1단계 | 1–5 | 2–6 | **Guardian of the Wilds** | 야생의 수호자 | Spell and Attack Damage×4 → Guardian of the Wilds |
| 1단계 | 6–9 | 7–9 | **Harbinger of Disaster** | 재난의 선구자 | Life Regeneration and Damage×2 → Damage → Harbinger of Disaster |
| 1단계 | 10–11 | 10–10 | **Resilient Soul** | 탄력적인 영혼 | Life Regeneration → Resilient Soul |
| 1단계 | 12–17 | 11–14 | **Lasting Incantations** | 지속되는 주문 | Damage×2 → 속성(지) → Spell Damage×2 → Lasting Incantations |
| 1단계 | 18–25 | 15–21 | **Wildsurge Incantation** | 야생쇄도 진언 | 속성(힘) → 속성(지) → 속성(힘) → 속성(지) → 속성(힘) → 속성(지) → 속성(힘) → Wildsurge Incantation |
| 1단계 | 26–32 | 21–27 | **Boundless Growth** | 무한한 성장 | 속성(지) → 속성(힘) → 속성(지) → Plant Skill Damage×3 → Boundless Growth |
| 2단계 | 33–36 | 28–29 | **Flow of Life** | 생의 흐름 | 속성(힘) → Recoup Speed×2 → Flow of Life |
| 2단계 | 37–40 | 30–33 | **Power of the Storm** (오라클) | 태풍의 위세 | 속성(민) → Energy×2 → Power of the Storm |
| 2단계 | 41–44 | 34–35 | **Night's Bite** (오라클) | 밤의 이빨 | Poison and Spell Damage×3 → Night's Bite |
| 2단계 | 45–48 | 36–39 | **Comradery** (오라클) | 전우애 | Damage and Minion Damage×3 → Comradery |
| 2단계 | 49–56 | 40–45 | **Potent Incantation** | 위력적인 주문 | 속성(힘) → 속성(지) → 속성(힘) → 속성(민) → Spell Damage×3 → Potent Incantation |
| 2단계 | 57–59 | 46–47 | **Constricting** | 옥죄기 | Physical Damage and Increased Duration×2 → Constricting |
| 2단계 | 60–62 | 47–49 | **Heart Tissue** | 심장 조직 | Life Recoup and Recoup Speed → Life Recoup → Heart Tissue |
| 3단계 | 63–66 | 50–51 | **Return to Nature** | 자연으로 돌아가기 | Plant Skill Damage×3 → Return to Nature |
| 3단계 | 67–68 | 52–53 | **Dangerous Blossom** | 위험한 만개 | Plant Skill Damage → Dangerous Blossom |
| 3단계 | 69–72 | 54–55 | **Repulsion** | 반발 | Spell Area of Effect → Area Damage×2 → Repulsion |
| 3단계 | 73–83 | 55–60 | **Cower Before the First Ones** (오라클) | 최초의 존재들 앞에 고개를 숙여라 | 속성(힘) → 속성(지) → 속성(힘) → 속성(민) → 속성(힘) → 속성(지) → 속성(힘) → 속성(민) → Damage → Physical Damage → Cower Before the First Ones |
| 3단계 | 84–88 | 61–65 | **Ossification** | 골화 | 속성(힘) → Physical Damage×3 → Ossification |
| 4단계 | 89–96 | 66–73 | **Infused Flesh** | 주입된 육체 | 속성(지) → 속성(힘) → 속성(민) → 속성(힘) → 속성(지) → Life Recoup×2 → Infused Flesh |
| 4단계 | 97–101 | 74–78 | **Bringer of Order** | 질서의 인도자 | Sentinels×4 → Bringer of Order |
| 5단계 | 102–107 | 79–84 | **Deadly Thorns** (오라클) | 치명적인 가시 | Physical Damage and Increased Duration×4 → Physical Damage → Deadly Thorns |
| 5단계 | 108–108 | 85–85 | Plant Skill Damage (오라클) |  | Plant Skill Damage |
| 5단계 | 109–109 | 86–86 | Physical Damage |  | Physical Damage |
| 5단계 | 110–110 | 87–87 | Physical Damage |  | Physical Damage |
| 5단계 | 111–111 | 88–88 | Spell Damage |  | Spell Damage |
| 5단계 | 112–112 | 89–89 | Plant Skill Damage |  | Plant Skill Damage |
| 5단계 | 113–113 | 90–90 | Sentinels |  | Sentinels |
| 5단계 | 114–114 | ?–90 | Damage |  | Damage |
| 5단계 | 115–115 | ?–90 | Life Recoup |  | Life Recoup |
