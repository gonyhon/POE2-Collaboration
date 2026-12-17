# 드루이드 오라클 식물 빌드 · 패시브 트리 개정 1 (Lv90, 115점, 2026-12-17)

근거: ../plant-1.0/oracle-plant-build-2026-12-17.md 5절. 지수 일관 최적화 fair_pcst.py·sweep_nc.py(가중치 시전 속도 6, 추가 피해 5에서 최적), 산출물 gen_plant.py.

- **개정 1(같은 날):** 1차안 트리는 시전 속도를 피해 증가 1% 정도로만 쳐서 과소평가했다. 몸부림치는 덩굴은 시전 속도만큼 덩굴이 자주 자라므로 시전 속도가 피해에 그대로 곱해진다(F339). 같은 피해 지수로 다시 최적화하니 17.2 → 30.6(약 +78%, 판단 모델). 1차안 노드는 sel-druid-plant-r1.json에 남겼다.
- 115점 = 레벨 89 + 퀘스트 24 + 오라클 패시브 포인트 2.
- "(오라클)" 노드는 보이지 않는 길(전직)을 찍어야 찍을 수 있다. 첫 트라이얼에서 보이지 않는 길을 고른다.
- 트리 합계: 피해 증가 569%, 추가 피해 53%, 시전·스킬 속도 +100%, 생존 가치 42(하한 40). 속성 노드 29개(힘 14 / 지능 10 / 민첩 5).
- 생명을 포기해라: 스킬 생명력 비용 53% 증가. 경로의 오라클 소형 3개가 마나 비용 9%를 생명력 비용으로 바꾼다. 야생쇄도로 비용이 반감돼 시전당 생명력 약 8(추정)이다.
- 레벨 추정은 쉐도우 표(vaal.tools 0.x 기준) 대략값이다.

## 링크
- vaal.tools: vaal-link-druid-plant-lv90.txt (5단계 저장: 30·60·85·100·115점)
- PoB: druid_plant_lv90.pobcode

## 요약표
| 단계 | 포인트 | 레벨(추정) | 노터블 | 한글 | 경로 |
|---|---|---|---|---|---|
| 1단계 | 1–5 | 2–6 | **Guardian of the Wilds** | 야생의 수호자 | Spell and Attack Damage×4 → Guardian of the Wilds |
| 1단계 | 6–9 | 7–9 | **Harbinger of Disaster** | 재난의 선구자 | Life Regeneration and Damage×2 → Damage → Harbinger of Disaster |
| 1단계 | 10–11 | 10–10 | **Resilient Soul** | 탄력적인 영혼 | Life Regeneration → Resilient Soul |
| 1단계 | 12–17 | 11–14 | **Lasting Incantations** | 지속되는 주문 | Damage×2 → 속성(지) → Spell Damage×2 → Lasting Incantations |
| 1단계 | 18–27 | 15–22 | **Wildsurge Incantation** | 야생쇄도 진언 | 속성(힘) → 속성(지) → 속성(힘) → 속성(지) → 속성(힘) → 속성(지) → 속성(힘) → 속성(지) → 속성(힘) → Wildsurge Incantation |
| 1단계 | 28–31 | 23–26 | **Boundless Growth** | 무한한 성장 | Plant Skill Damage×3 → Boundless Growth |
| 2단계 | 32–34 | 27–28 | **Power of the Storm** (오라클) | 태풍의 위세 | Energy×2 → Power of the Storm |
| 2단계 | 35–38 | 28–31 | **Night's Bite** (오라클) | 밤의 이빨 | Poison and Spell Damage×3 → Night's Bite |
| 2단계 | 39–44 | 32–35 | **Comradery** (오라클) | 전우애 | 속성(지) → 속성(힘) → Damage and Minion Damage×3 → Comradery |
| 2단계 | 45–51 | 36–42 | **Practiced Signs** | 능숙한 신호 | 속성(민) → 속성(힘) → 속성(지) → 속성(힘) → **Raw Power**(미가공된 힘) → Cast Speed → Practiced Signs |
| 2단계 | 52–56 | 43–45 | **Spiral into Mania** | 광증으로의 추락 | Cast Speed×4 → Spiral into Mania |
| 2단계 | 57–59 | 46–47 | **Flow of Life** | 생의 흐름 | Recoup Speed×2 → Flow of Life |
| 2단계 | 60–63 | 47–50 | **Hastening Barrier** | 가속의 방어막 | 속성(민) → Cast Speed×2 → Hastening Barrier |
| 3단계 | 64–70 | 51–55 | **Overzealous** | 지나친 열정 | 속성(힘) → 속성(지) → 속성(힘) → 속성(민) → Cast Speed×2 → Overzealous |
| 3단계 | 71–78 | 55–56 | **Flow Like Water** | 물 같은 흐름 | Cast Speed → **Pure Energy**(순수한 에너지) → 속성(힘) → 속성(지) → 속성(힘) → 속성(민) → 속성(힘) → Flow Like Water |
| 3단계 | 79–80 | 56–57 | **Flow State** | 몰입 상태 | Skill Speed → Flow State |
| 3단계 | 81–82 | 58–59 | **Essence of the Storm** | 태풍의 정수 | Shock Chance → Essence of the Storm |
| 3단계 | 83–86 | 60–63 | **Relinquish Your Life** (오라클) | 생명을 포기해라 | Life Costs and Chaos Damage×3 → Relinquish Your Life |
| 4단계 | 87–89 | 64–66 | **Constricting** | 옥죄기 | Physical Damage and Increased Duration×2 → Constricting |
| 4단계 | 90–94 | 67–71 | **Heart Tissue** | 심장 조직 | 속성(지) → 속성(힘) → Life Recoup and Recoup Speed → Life Recoup → Heart Tissue |
| 4단계 | 95–98 | 72–75 | **Dangerous Blossom** | 위험한 만개 | Plant Skill Damage×3 → Dangerous Blossom |
| 4단계 | 99–101 | 76–78 | **Cower Before the First Ones** (오라클) | 최초의 존재들 앞에 고개를 숙여라 | Damage → Physical Damage → Cower Before the First Ones |
| 5단계 | 102–106 | 79–83 | **Ossification** | 골화 | 속성(민) → Physical Damage×3 → Ossification |
| 5단계 | 107–109 | 84–86 | **Infused Flesh** | 주입된 육체 | Life Recoup×2 → Infused Flesh |
| 5단계 | 110–110 | 87–87 | Physical Damage | 물리 피해 | Physical Damage |
| 5단계 | 111–113 | 88–90 | Cast Speed | 시전 속도 | Cast Speed×2 → Cast Speed |
| 5단계 | 114–114 | 90–90 | Cast Speed | 시전 속도 | Cast Speed |
| 5단계 | 115–115 | 90–90 | Skill Speed | 스킬 속도 | Skill Speed |
