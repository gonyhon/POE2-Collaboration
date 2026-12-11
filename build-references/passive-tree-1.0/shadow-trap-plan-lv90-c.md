# 쉐도우 인필트레이터 덫 — Lv90 완성 트리 3차안 C "생존 보강" (2026-12-11, 현행)

- 링크: vaal-link-lv90-c.txt (5단계: 30·69·96·107·113점, PageUp/PageDown)
- PoB 코드: shadow_trap_lv90_c.pobcode (XML: shadow_trap_lv90_c.xml). vaal.tools 가져오기 결과 113/125점, 전직 8/8, 속성 18/7/7로 표시됨(확인함).
- 찍는 순서: shadow-trap-levelup-order-c.md
- 계산: pcst_def.py(생존 하한 정수계획), order_c.py, gen_c.py. 결과 JSON: final-lv90-c.json, order-lv90-c.json
- 2차안(shadow-trap-plan-lv90.md)은 참고용으로 남긴다.

## 왜 바꿨나
1. **쉐도우 전용 노드 치환 누락(오류 정정).** 쉐도우와 몽크는 시작점(노드 44683)을 같이 쓰고, 시작 지역 노드 35개가 직업별로 다른 문구로 바뀐다. 공식 데이터 data.json의 classes[Shadow].overridePairs → skillOverrides에 있다. 1·2차안은 이 치환을 적용하지 않아 몽크 문구로 평가했다. graph.py 끝에 치환을 넣었다(이제 모든 계산이 쉐도우 문구를 쓴다).
   - 바뀐 노터블: Essence of the Mountain → Paralysed in Fear / Flow Like Water → Nimble Hands / Step Like Mist → Shadewalk / Flow State → Careful Planning / Life from Death → Reaping / Mystic Stance → From the Shadows / Essence of the Storm → Weak Points / Crashing Wave → Assassinate
   - 바뀐 소형: Freeze Buildup → Immobilisation Buildup, Energy Shield Delay → Evasion 15%, Shock Chance → Attack Damage 등
   - 등급: 원문(공식 트리 데이터, 1.0.0 preview).
2. **생존 하한.** 사용자 지적(생존 노드 부족)에 따라 생존 가치 합 ≥ 30을 조건으로 다시 풀었다.

## 계산 결과 (가치표는 판단값)
| 안 | 피해 가치 | 생존 가치 | 비고 |
|---|---|---|---|
| 생존 조건 없음 | 166.8 | 6.3 | 참고 |
| **3차안 C (생존 ≥ 30)** | **152.6** | **30.6** | 현행 |
| 2차안 A (치환 적용해 재평가) | 147.7 | 13.4 | 이전 |

- 2차안보다 피해·생존 둘 다 높다. 생존 조건 때문에 잃는 피해는 조건 없음 대비 약 8.5%(가치 단위).
- HiGHS 시간 제한(540초) 안의 해다. 생존 ≥ 30 + 동혈수호자 강제 조건은 시간 안에 좋은 해가 나오지 않아 채택하지 않았다.

## 노터블 (찍는 순서)
공포로 마비됨(Paralysed in Fear) → 철저한 계획(Careful Planning) → 충격적인 공격 → 공학의 수수께끼 → 공병 특기 → 기폭 발동 → 무형 → 얇은 얼음 → 무거운 서리 → 내면의 믿음 → **순응적인 육체(Pliable Flesh)** → 텅 빈 자의 첫 번째 원칙 → 프로스페로의 계약 → 교묘한 구조물 → 기후 변화 → 격화되는 아수라장 → 효율적인 장치 → 메아리 서리 → 자연의 이빨 → **생명의 차크라** → 다가오는 대재난. 열린 사고의 마음가짐·재빠른 손·그늘걸음은 시작 경로에 있다.

## 생존 구성
- 받은 피해 회수: 순응적인 육체 8% + 생명력 회수 소형 4개×4% = **24%** (회수 속도 25% 증가)
- 생명의 차크라: 최대 생명력 3%, 생명력 회복 10%. 처치 시 생명력 소형, 최근 기절하지 않으면 기절 한계치 25%
- 회피·ES: 소형 8개 + 열린 사고의 마음가짐·무형·내면의 믿음·텅 빈 자의 첫 번째 원칙, 흘려내기
- 빠진 것: 동혈수호자(저주 효과 50%·비피해 상태이상 35% 감소). Lv90 이후 1순위(4점). T15 저주 맵이 버거우면 기폭 발동 쪽 4점과 바꾸는 리스펙을 고려한다.

## 속성
- 속성 노드 32개: 힘 18 / 민첩 7 / 지능 7 (2차안 21/8/8). 기본 11/11 + 재빠른 손·그늘걸음 +5씩.
- 장비로 채울 민첩·지능(젬 요구치 기준): Lv36 +6, Lv47~54 +10, Lv59 +11, Lv73 +14, Lv90 +30. Mechanised Trap(93) 사용 시 +37.

## 미확인 전제
- 고정(Immobilisation) 축적이 빙결 축적에도 적용되는가(1.0 용어상 빙결·속박이 고정에 포함된다고 판단, 검증 필요).
- "위협(Intimidate)"의 1.0 수치(받는 피해 증가 폭) 미확인.
- 레벨 추정은 0.x 캠페인 기준.
