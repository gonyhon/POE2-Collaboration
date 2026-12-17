# 드루이드 오라클 식물 빌드 · 치명타판 패시브 트리 (Lv90, 115점, 2026-12-17)

근거: ../plant-1.0/oracle-plant-crit-build-2026-12-17.md 4절. 지수 일관 최적화 sweep_crit.py(가중치 시전 속도 4, 추가 피해 4, 치명타 피해 1.0, 치명 확률 1.2, 114점) + 115번째 노드는 지수가 가장 크게 오르는 인접 노드를 더했다. 산출물 gen_plant_crit.py, 표 tables.py.

- 115점 = 레벨 89 + 퀘스트 24 + 오라클 패시브 포인트 2(보이지 않는 길 경로·얽힌 현실 경로).
- 전직: 보이지 않는 길 → The Lesser Harm → 치명타 확률 소형 + Forced Outcome → 얽힌 현실.
- 트리 합계: 피해 증가 599%, 추가 피해 48%, 시전·스킬 속도 +88%(치명타 최근 조건 24% 포함), 치명타 피해 보너스 210% 증가(고유 적 대상 40% 포함), 치명 확률 -10%(일탈). 생존 가치 41(하한 40), 속성 노드 26개(힘 13 / 지능 9 / 민첩 4).
- "최근 치명타" 조건 노드(치명타 과부하·기습적인 격화·일탈)는 Forced Outcome으로 모든 명중이 치명타라 늘 켜진다고 보았다.
- 한글명은 0.5 한국어 트리 데이터를 내부 ID로 대응시킨 것이다(ko-names-0.5-by-stringid.json).

## 링크
- vaal.tools: vaal-link-druid-plant-crit-lv90.txt (5단계: 30·60·85·100·115점)
- PoB: druid_plant_crit_lv90.pobcode

## 요약표
| 단계 | 포인트 | 레벨(추정) | 노터블 | 한글 | 경로 |
|---|---|---|---|---|---|
| 1단계 | 1–5 | 2–6 | **Guardian of the Wilds** | 야생의 수호자 | Spell and Attack Damage → Life Regeneration×3 → Guardian of the Wilds |
| 1단계 | 6–8 | 7–9 | **Harbinger of Disaster** | 재난의 선구자 | Area of Effect → Damage → Harbinger of Disaster |
| 1단계 | 9–14 | 9–12 | **Lasting Incantations** | 지속되는 주문 | Damage×2 → 속성(지) → Spell Damage×2 → Lasting Incantations |
| 1단계 | 15–24 | 12–21 | **Wildsurge Incantation** | 야생쇄도 진언 | 속성(힘) → 속성(지) → 속성(힘) → 속성(지) → 속성(힘) → 속성(지) → 속성(힘) → 속성(지) → 속성(힘) → Wildsurge Incantation |
| 1단계 | 25–28 | 21–23 | **Boundless Growth** | 무한한 성장 | Plant Skill Damage×3 → Boundless Growth |
| 1단계 | 29–31 | 24–26 | **Power of the Storm** (오라클) | 태풍의 위세 | Energy×2 → Power of the Storm |
| 2단계 | 32–35 | 27–28 | **Night's Bite** (오라클) | 밤의 이빨 | Poison and Spell Damage×3 → Night's Bite |
| 2단계 | 36–41 | 29–34 | **Comradery** (오라클) | 전우애 | 속성(지) → 속성(힘) → Damage and Minion Damage×3 → Comradery |
| 2단계 | 42–48 | 34–39 | **Practiced Signs** | 능숙한 신호 | 속성(민) → 속성(힘) → 속성(지) → 속성(힘) → **Raw Power**(미가공된 힘) → Cast Speed → Practiced Signs |
| 2단계 | 49–53 | 40–44 | **Spiral into Mania** | 광증으로의 추락 | Cast Speed×4 → Spiral into Mania |
| 2단계 | 54–56 | 44–45 | **Flow of Life** | 생의 흐름 | Recoup Speed×2 → Flow of Life |
| 2단계 | 57–63 | 46–50 | **Overzealous** | 지나친 열정 | 속성(민) → 속성(힘) → 속성(지) → 속성(힘) → Cast Speed×2 → Overzealous |
| 3단계 | 64–66 | 51–51 | **Critical Overload** | 치명타 과부하 | Spell Damage if Critically Hit recently×2 → Critical Overload |
| 3단계 | 67–73 | 52–55 | **Sudden Escalation** | 기습적인 격화 | Spell Critical Damage → 속성(민) → 속성(힘) → 속성(지) → Spell Damage if Critically Hit recently → Spell Critical Damage → Sudden Escalation |
| 3단계 | 74–77 | 55–56 | **Erraticism** | 일탈 | Cast Speed×3 → Erraticism |
| 3단계 | 78–80 | 56–57 | **Direct Approach** | 직접 접근 | Critical Damage×2 → Direct Approach |
| 3단계 | 81–85 | 58–62 | **Heart Tissue** | 심장 조직 | 속성(힘) → 속성(민) → Life Recoup and Recoup Speed → Life Recoup → Heart Tissue |
| 4단계 | 86–89 | 63–66 | **Relinquish Your Life** (오라클) | 생명을 포기해라 | Life Costs and Chaos Damage×3 → Relinquish Your Life |
| 4단계 | 90–93 | 67–70 | **Dangerous Blossom** | 위험한 만개 | Plant Skill Damage×3 → Dangerous Blossom |
| 4단계 | 94–96 | 71–73 | **Constricting** | 옥죄기 | Physical Damage and Increased Duration×2 → Constricting |
| 4단계 | 97–99 | 74–76 | **Cower Before the First Ones** (오라클) | 최초의 존재들 앞에 고개를 숙여라 | Damage → Physical Damage → Cower Before the First Ones |
| 4단계 | 100–104 | 77–81 | **Ossification** | 골화 | 속성(힘) → Physical Damage → Spell Critical Damage×2 → Ossification |
| 5단계 | 105–105 | 82–82 | Physical Damage | 출혈 확률 | Physical Damage |
| 5단계 | 106–106 | 83–83 | Life Recoup | 생명력 회생 | Life Recoup |
| 5단계 | 107–108 | 84–85 | Life Recoup | 생명력 회생 | Life Recoup → Life Recoup |
| 5단계 | 109–109 | 86–86 | Life Recoup | 생명력 회생 속도 | Life Recoup |
| 5단계 | 110–110 | 87–87 | Life Recoup | 생명력 회생 | Life Recoup |
| 5단계 | 111–111 | 88–88 | Life Recoup and Recoup Speed | 생명력 회생 | Life Recoup and Recoup Speed |
| 5단계 | 112–112 | 89–89 | Spell Critical Damage | 주문 치명타 피해 | Spell Critical Damage |
| 5단계 | 113–113 | 90–90 | Critical Damage | 치명타 확률 | Critical Damage |
| 5단계 | 114–114 | 90–90 | Spell Critical Damage | 주문 치명타 피해 | Spell Critical Damage |
| 5단계 | 115–115 | 90–90 | Spell Critical Damage | 주문 치명타 확률 및 치명타 상태 이상 효과 | Spell Critical Damage |
