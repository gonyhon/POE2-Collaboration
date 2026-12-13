[Claude] 쉐도우 빌드 (현행판 · 개정 3 · **추천 스타터, 우리 등급 S**) · 인필트레이터 「재무장 덫 공방」
상태: 현행 쉐도우 후보이자 **첫 캐릭터 추천**(2026-12-11, 대곤님 반영 지시). 기존 쉐도우 판본(r1, r2)은 이 댓글로 대체되었고 맨 아래에 발전 과정을 요약함.
판본: 1.0 공식 패치노트(코퍼스 영문 원문 + 사용자 제공 한국어 번역 docx) · poe2wiki(2026-12-09 열람. 출시 전 콘텐츠 표시, 신뢰 낮음) · 쉐도우 스킬 툴팁 캡처 14장(build-references/skill-screenshots/2026-12-09-shadow, 젬 13레벨, 제공됨) · PoB 미사용(1.0 미지원)
추가 판본: 개정 2 — 개발사 공식 「The Infiltrator Ascendancy Showcase」(S17) · vaal.tools 인필트레이터 페이지 / 개정 3 — 전직 원문 모음(build-references/ascendancies-1.0/shadow.md) · vaal.tools 1.0 단검·덫 페이지(20레벨) · 독립 인스턴스 설계안(reviews/independent-design-2026-12-10/design.md)
작성: 2026-12-09 KST, 개정 2026-12-10, 개정 3 2026-12-11 KST

## 플레이 소감 반영 (2026-12-12, 먼저 읽기)
대곤님 6레벨 실플레이(동결의 덫·뇌진탕 덫, F146): 일반 몹은 얼리고 터뜨리기 쉽다. **보스는 얼리는 데 시간이 걸리고, 단일 보스 피해가 더 필요하다.** 맵핑은 될 것 같다.
- **보스 빙결 가속:** 동결의 덫에 Freeze(50% 증폭) + 덫 무기 교체·빙결 룬. 트리 **4차안 D**에 Shattering(15~20레벨)·Deep Freeze 추가. **22레벨 빙결 표식(Freezing Mark):** 유니크는 축적 70%(빙결 준비)에서 바로 얼고, 표식 대상 축적 28~35% 증폭, 얼면 10초간 피해 30% 냉기 추가(F147·F148). 정신력 Overwhelming Presence(적 이상 임계치 감소, F112)도 같은 목적.
- **덫 재사용 대기 중:** Shrapnel Trap(덫 무기 기본, 3초·4회)으로 꿰뚫기를 깔아 두면 다음 동결의 덫이 뽑아 Ice Fragments(냉기). 선택으로 Frost Bomb(원소 노출).
- **얼린 뒤 딜:** 유니크 빙결은 3회 소모(Specialty Sapper로 4회) → **보스가 얼면 4초 안에 뇌진탕 덫 3연타.** Ice Bite I(얼리면 25% 냉기 추가). Heavy Frost 이후 저항 감소는 무의미 → Cold Exposure를 Brittle Armour로 교체. 후보: 패시브 Biting Frost(+7점, 언 적 냉기 피해 20% 더 받음), 매복 노드(32레벨 확인 후).
- 정리: https://github.com/gonyhon/POE2-Collaboration/blob/main/build-references/passive-tree-1.0/shadow-trap-levelup-order-d.md

## 운용 재설계 (2026-12-12)
- **기존 맵핑 루프 "동결 → 뇌진탕 → 연막으로 이동"은 은신 규칙과 부딪혀 고쳤다.** 은신 중에는 덫이 터지지 않으므로, 덫이 터지기 전에 연막을 쓰면 덫이 멈춘다. 연막 → 토템 순서도 토템 설치가 은신을 깨서 쓰지 않는다.
- 해법: **Detonate**(Lv32, 깐 덫을 놓은 순서대로 기폭, 은신 중 쓰면 매복)와 **Weaver's Trap**(Lv52, 두 덫을 한 번에)을 루프에 넣었다. 둘 다 사실 장부에 있었는데(F053·F130) 루프에 넣지 않았던 것이다.
- 보스 주력은 이자로 토템 유지(재무장 무기보다 반복 피해 약 1.8배, 단순 계산·추정). 납 덫·무거운 덫(재무장 4초)은 맵핑 대안. 연막 보조 젬은 Conceal · Beguiling Shades로 교체.
- 트리(3차안 C)·직업·전직은 그대로. 스타터 판단(S) 유지. 전문: https://github.com/gonyhon/POE2-Collaboration/blob/main/build-references/trap-operation-redesign-2026-12-12.md

## 개정 3 요약
- **우리 등급 S, 첫 캐릭터 추천.** 근거: ① 핵심 엔진인 토템 반복 기폭을 개발사가 공식 시연에서 설명함(F083) ② 동결의 덫·뇌진탕 덫·연막 문구가 사용자 캡처와 vaal.tools 두 출처에서 일치 ③ 7레벨에 두 덫 콤보 완성, 원거리, 무기 하나(덫 무기) ④ 백지 설계한 독립 인스턴스도 같은 축(인필트레이터 덫 + Izaro)에 도착(단, 그 인스턴스는 이 빌드 이름을 미리 봤음).
- **주 엔진 교체:** 개정 1부터 갈래 C로 두었던 **"동결의 덫 빙결 → 뇌진탕 덫 Icy Blast"를 맵핑·보스 공통 주 엔진**으로 올림. 기존의 궤뚫기 부여·추출 고리와 가스 구름·화염 덫 기폭 맵핑은 갈래로 내림.
  - 이유: 버튼이 줄고(맵핑 3개), 핵심 수치(빙결 축적 250%, Icy Blast 1363%)가 툴팁에 공개돼 있음. 궤뚫기 고리는 저장 피해량·부여/추출 비율이 모두 미확인이고 덫이 4~5종 필요했음.
- **독립 인스턴스 안(S-2)에서 검토 후 들여온 것:** 무기 세트 2 단검 연막(이동·실명·은신 겸용), Herald of Ice 산산조각 연쇄, Stolen Sight, 보조 젬 구성 일부. 각각 아래에 표시함.

## 설계 원칙
- 영상 해설, 추천 조합, 운용 순서는 출발점으로 쓰지 않았다. 툴팁·패치노트·위키는 메커니즘 사실 확인용으로만 썼다.
- 신규 스킬과 두 전직(암살자, 인필트레이터)의 노드를 같은 선상에 놓고, 전직 노드가 바꾸는 규칙을 축으로 골랐다. 스킬에는 직업 제한이 없다(F087).
- **수치 성능은 미확인이며 구조 설계다.**

## 설계를 정한 사실
| 사실 | 상태 |
|---|---|
| 덫은 **양손 무기**(민첩·지능)이고 기본 공격 대신 고유 스킬 Shrapnel Trap(궤뚫기 3회, 궤뚫기 강도 200% 증폭, 재사용 3초, 4회 사용)을 준다 | 위키 기재, 미검증 |
| 덫 스킬은 '위험 지대(Hazard)' 태그를 가진다. 다시 준비된 위험 지대는 준비 시간이 지나면 다시 발동한다 | 위키 기재. 태그는 툴팁 판독(화염 덫, 독 덫)과 일치 |
| Izaro's Prototype: 토템이 2초마다 위험 지대를 **폭발시키고 다시 준비**시킨다. 재사용 회복 속도가 파동 빈도에도 적용된다 | 패치노트 원문 기재 |
| **공식 시연 설명:** 토템이 활성화된 동안 오라로 위해 요소가 **정상적으로 기폭되지 않게** 하고, 대신 주기적으로 충격파를 내 범위 안의 **모든 위해 요소를 반복적으로 기폭**한다. 시연에서는 토템을 놓고 덫을 최대한 많이 던져 동시다발 폭발을 보여 줌 | 공식 시연 발언(S17, F083·F084) |
| Target 노드(Maligaro's Workshop · The Lord's Labyrinth · Cadigan's Forge)는 Grand Heist 선택과 **별개 노드**다. 공식 시연 빌드는 Izaro + Workshop(검은 독액) + Labyrinth(화살침) + Cadigan's Forge(전도성 룬)를 함께 사용 | vaal.tools 노드 목록 + 공식 시연(F084). 포인트 수·배타 관계는 미확인 |
| Maligaro's Workshop: 궤뚫기가 Spectral이 되어 추출 시 저장 피해 60%의 카오스 폭발(1.5m), 카오스 범위 피해가 Neurotoxin(100% 누적 시 5초 행동 불가, 이후 12초 면역) | vaal.tools(공식 공개 전사) |
| 중독된 대상에게서 궤뚫기를 추출하면 저장 피해만큼 증폭 불가 물리 범위 피해(1.5m). 궤뚫기 최대 중첩 20 | 패치노트 원문(F001·F002) |
| Cluster Trap(52레벨): 덫과 폭탄 15발이 모두 궤뚫기(250% 증폭, 덫은 3회) / Contingency Plan: 모든 덫 재사용 초기화 + 다음 덫 피해 22% 증폭, 재사용 50초 / Null Trap: 카오스 전환, 명중 대상에 Engulf in Darkness(행동 불가 시 폭발) | vaal.tools(13~20레벨, F026~F028) |
| Lord's Labyrinth: 위험 지대가 폭발하면 Dart Traps(중독, 불구(Maim), 재사용 0.4초, 5회)가 발동한다. 툴팁에 궤뚫기 추출 문구는 없다 | 패치노트 원문 기재 + 툴팁(F050) |
| Expert Planning: 재사용 회복 30% 증가, 즉시 사용이 아닌 스킬의 사용 횟수 +1 | 패치노트 원문 기재 |
| Leave No Trace: 지속형이 아닌 범위 화염 스킬이 기폭 장치가 되고, 기폭으로 터진 스킬의 피해가 20% 증폭된다 | 패치노트 원문 기재 |
| 동결의 덫은 명중 시 궤뚫기를 1회 더 추출하고, 추출할 때 얼음 파편이 발동한다. 화염 덫에는 '기폭 장치' 태그가 있다 | 툴팁 판독 + 위키 |
| 덫 기반: Spike Trap(궤뚫기 +1회), Brazier Trap(점화 확산), Incense Trap(덫 투척 재사용 회복 20~30% 증가) | 위키 기재, 미검증 |
| The Grand Heist는 Maligaro's Perfection(궤뚫기 추출 +1) / Izaro's Prototype / Cadigan's Masterwork 중 **하나만** 고른다 | 툴팁 기재(F049) |
| 뇌진탕 덫은 Payoff·Hazard 스킬이다. 빙결된 대상 명중 시 Icy Blast(20레벨 1363%). 재사용 6초 3회 | 툴팁 기재(F051) |
| 빙결 소모 한도: 일반·마법 1회, 레어 2회, 유니크 3회 | 패치노트 원문 기재(F031·F052) |
| Embrace the Night 키스톤(쉐도우 시작 지점 북동쪽): 스피릿 없음. Nightguard 100 + 레벨당 10. 받는 피해를 생명력·ES보다 먼저 Nightguard에서 5초간 예약 | 패치노트 원문 기재 |
| 중독 구름은 점화된 **적**에 닿아서는 더 이상 폭발하지 않는다 | 패치노트 원문 기재 |
| **(개정 3) 사용자 제공 캡처로 교차 확인:** 동결의 덫(13레벨) 141%, 물리 100% 냉기 전환, 빙결 축적 250% 증폭, 명중 시 궤뚫기 추가 추출 1, 반경 2m, 작은 폭발 7개 / 뇌진탕 덫(13레벨) 188%, 기절 축적 500% 증폭, 밀쳐냄, 충격파 3.2m, 가스 구름 범위 50% 증폭 / 연막(Shroud, 13레벨) 공격·단검 필요·돌진 후 은신·재사용 7.40초·고유 몬스터 8m 실명·은신 중이 아닐 때 처치 시 재사용 초기화 | 캡처 S4(이미지 판독) + vaal.tools 20레벨(217%·작은 폭발 8개 / 290%·Icy Blast 1363% / 7.00초)과 **문구 일치**. Icy Blast 탭은 캡처에 없어 1363%는 단일 출처 |
| (개정 3) Herald of Ice: 빙결된 적을 산산조각 내 처치하면 얼음 폭발(공격 피해 70~286%) | vaal.tools(0.5.5 툴팁), 1.0 변경 문구 없음 |
| (개정 3) 전직 부여 스킬 툴팁의 "Requires: Level 78"은 공개 이미지에 표시된 18레벨 젬 기준. 캐릭터 레벨이 낮을 때 낮은 레벨로 쓸 수 있는지는 미확인 | 공식 이미지 문구. 동작 검증 필요 |

## 콘셉트 (개정 3)
**얼린 뒤 깨뜨린다.** 동결의 덫으로 빙결시키고 뇌진탕 덫으로 터뜨린다. 보스에서는 Izaro 토템이 두 덫을 반복해서 다시 터뜨린다.

### 버튼 (2026-12-12 운용 재설계)
| 구간 | 맵핑 | 보스 |
|---|---|---|
| Lv1~31 | 동결의 덫, 뇌진탕 덫, 연막 = 3 | 동결, 뇌진탕, 연막 = 3 |
| Lv32~51 | + Detonate = 4 | 이자로 + 동결, 뇌진탕, 연막(+Detonate) = 4~5 |
| Lv52~ | Weaver's Trap(동결 → 뇌진탕 장착), Detonate, 연막 = **3** | 이자로, Weaver's, 연막(+Detonate) = **3~4** |
| 선택 | Contingency Plan(덫 재사용 초기화 폭딜, 50초) +1 | |
| 자동 | Lord's Labyrinth 다트, Herald of Ice, 정신력 스킬 | |

### 운용 원칙 (은신 규칙, trap-mechanics-1.0.md 4절)
1. 덫이 아직 안 터졌으면 연막을 쓰지 않는다(은신 중 덫 정지).
2. 은신 중에는 덫을 깔기만 하고 Detonate로 터뜨린다(덫 던지기는 은신을 깨지 않음).
3. 토템 설치는 은신을 깬다 → 연막 → 토템 순서 금지.
4. 보스는 탐지 범위가 넓고 은신하면 주변을 마구 공격한다(F134). 은신은 숨는 시간이 아니라 매복 기폭 창이다.

### 맵핑 루프
- **Lv1~31:** 동결 → 뇌진탕을 팩 앞에 던진다 → 적이 1.6m 안에 오면 놓은 순서대로 발동(동결이 얼리고 뇌진탕이 Icy Blast) → **두 덫이 터진 뒤** 연막으로 다음 팩.
- **Lv32~51:** 던지고 바로 Detonate(밟을 때까지 기다리지 않음). 큰 팩은 연막 돌진 → 은신 중 덫 → Detonate(매복 + 어둠).
- **Lv52~:** Weaver's Trap 한 번 → Detonate → 연막.
- Herald of Ice 산산조각 연쇄, 다트 중독·불구는 그대로. 맵에서는 Izaro 토템을 쓰지 않는다(F083).
- 선택: 정신력 Scrap Collector(F137), 무기 납 덫(재무장 4초)으로 맵핑 체감 비교.

### 보스 루프
0. **(2026-12-12 추가) 22레벨부터 보스에게 빙결 표식** → 축적 70%에서 즉시 빙결. **얼면 4초 안에 뇌진탕 덫 3연타**(유니크 빙결 3회 소모, Specialty Sapper 이후 4회). 덫이 재사용 대기면 Shrapnel Trap(꿰뚫기 → 다음 동결의 덫이 Ice Fragments), 선택으로 Frost Bomb.
1. (개시, Lv32~) 연막(Conceal 어둠 10, 고유 8m 실명) → 은신 중 동결 → 뇌진탕 → **Detonate**(매복).
2. **Izaro 토템** → 4m 안에 동결 → 뇌진탕(Lv52~ Weaver's 한 번).
3. 파동이 2.5초 ÷ (1 + 재사용 회복)마다 발동·재무장(3차안 C 기준 약 1.72초, 기폭 피해 30% 감소, F124). 동시 발동은 놓은 순서 → 동결 다음 뇌진탕.
4. 10초마다 토템 재설치. 그 사이와 위기에는 연막으로 회피(은신 중 파동이 계속되는지 CQ39).
- 2차 전직 전: 연막 → 덫 → Detonate 몰아치기(Lv32 전은 발밑 덫 + 연막 회피만).
- 이자로 대 재무장 무기 비교: 이자로 ≈ 0.41, 납·무거운 덫 ≈ 0.23(단위 시간 반복 피해 상대값, 추정). 근거·뒤집힐 조건은 전문 5절.

### 방어
- 원거리 설치, 빙결·기절·밀쳐냄·불구로 접근 차단, 연막 은신·실명, Stolen Sight 회피 증폭.
- 정신력 구성은 두 안을 출시 후 비교한다.
  - **A (기본):** Herald of Ice 30 + Ghost Dance 30 + 여유분(Overwhelming Presence 등). 맵핑 연쇄를 얻는다. — 독립 인스턴스 안
  - **B:** Embrace the Night(정신력 없음, Nightguard 완충). 헤럴드를 모두 잃는 대신 피나클 생존을 얻는다. — 개정 2까지의 기본안

### 보조 젬 1차안 (구조 기준, 검증 필요)
| 스킬 | 구성 | 근거 |
|---|---|---|
| 동결의 덫 | **Freeze · Ice Bite I · Cold Exposure(Heavy Frost 전까지) → Brittle Armour · Rearm I** (2026-12-12 플레이 소감 반영) | Freeze 빙결 축적 50% 증폭, Ice Bite 얼리면 25% 냉기 추가. Heavy Frost가 언 적의 저항을 무시하면 노출은 무의미해지므로 Brittle Armour(언 적 물리 피격 시 방어구 파괴 → 냉기 피해 증가, 해석 미확인)로 교체 |
| 뇌진탕 덫 | Rearm II · Elemental Armament II · Heft · Concentrated Area(보스)/Magnified Area I(맵) · Elemental Focus | Icy Blast는 냉기 전환 전 물리에서 출발 → Heft. 원소 이상은 동결의 덫이 맡으므로 Elemental Focus 가능 |
| Izaro 토템 | Cooldown Recovery II · Prolonged Duration II · 토템 계열 | 파동 주기 단축(2초 ÷ (1+0.3+0.4) ≈ 1.18초, 단순 계산·추정)과 지속 연장 |
| 연막 | **Conceal · Beguiling Shades** · (Deatheater 또는 Cooldown Recovery I) — 2026-12-12 교체(이전: Blinding Potency · Cooldown Recovery I) | Conceal은 Detonate 매복 피해(어둠 10 → 20%), Beguiling Shades는 탐지 직전 망령 희생 1초 회피(F135) |
| Detonate·Weaver's Trap | Detonate는 보조 칸 없음. Weaver's에는 동결 → 뇌진탕 순 장착, 두 덫의 보조 구성 유지 | F132·F138. Calculated Traps는 CQ32 확인 전 보류, Chain Reaction은 제외(25% 감소) |
- 출처: 독립 인스턴스 안을 검토해 그대로 채택. **주의:** 같은 계열의 I·II(Rearm, Elemental Armament)를 두 스킬에 나눠 쓸 수 있는지는 확인 안 됨(캐릭터당 1회 규칙이 계열 단위인지 미확인). 안 되면 한쪽을 다른 젬으로 바꾼다.
- 1.0 신규 Multitrap·Planned Fuse 등은 이름만 공개 → 출시 후 비교.
- **(2026-12-11 보강, 패치노트 전문 재검토)** 버튼 없는 증폭 후보를 추가:
  - **Ice Bite I/II**(동결의 덫): 빙결시키면 6초 동안 피해의 25%를 냉기로 추가, 유니크는 버프 지속 50% 더 김. 1.0에서 "직접 발동시킨 스킬"도 지원(F110). Freeze 또는 Deep Freeze 자리와 비교.
  - **Elemental Conflux**(뇌진탕 덫): 원소 공격 피해 20% 증폭 + 대상의 원소 이상 1개당 5% 증폭, 대신 원소 이상 부여 불가(F111). 빙결은 동결의 덫이 맡으므로 충돌 없음(추정). Elemental Focus 자리와 비교.
  - **Overwhelming Presence**(정신력): 적의 원소 이상 임계치 18~24% 감소 → 보스 빙결 가속(F112). 정신력 A안의 3번째 자리 1순위.
  - **Cold Exposure**: 1.0에서 "빙결 시 8초 노출", 노출 기본값 -30%(F108). 버튼 없는 저항 감소.
  - 주의: 덫을 "던지는 동작"은 많은 보조 젬의 지원을 받지 못하고, 덫이 발동시키는 폭발에 붙는다(F109). 위 젬들이 폭발 명중에 적용되는지 출시 후 확인.
  - 뺄 것: Frostfire(빙결 소모 횟수를 전부 써 버려 Icy Blast와 충돌), Biting Frost(유니크 빙결 20% 증폭 삭제).

### 전직 순서
1. Expert Planning (첫 전직부터 덫 사용 횟수 +1, 재사용 회복 30%)
2. Grand Heist → Izaro's Prototype (보스 엔진). 부여 스킬 표기 레벨 78을 낮은 레벨에서 쓸 수 없으면 3번을 먼저 찍는다
3. Target: The Lord's Labyrinth (다트)
4. Stolen Sight (+ 남으면 Leave No Trace 또는 Maligaro's Workshop)

### 장비 후보 (2026-12-11 추가, 패치노트 전문 분석 reviews/patch-1.0-analysis/)
| 부위 | 아이템 | 효과(원문·툴팁) | 판단 |
|---|---|---|---|
| 목걸이 | **The Pandemonius**(52레벨) | 빙결된 적을 치면 몬스터 원소 저항을 뒤집어 계산, 냉각된 적 실명, 존재감 범위 냉각(F113) | Icy Blast는 빙결 대상만 치므로 항상 적용. **엔드게임 핵심 후보.** 노출로 저항을 낮추면 뒤집기 이득이 줄 수 있어 함께 쓸지 계산·검증 필요(CQ27). 정신력 목걸이와 칸 경쟁 |
| 몸통 | **Gloomform**(11레벨, 민첩·지능) | 존재감 범위 적 실명, 회피 2배(F114) | Stolen Sight(정확도·회피 20% 증폭)를 연막 없이 상시 유지할 가능성(CQ28). 리그 초반부터 착용 가능 |
| 신발 | The Infinite Pursuit | 이동 속도 15%, 위험 지대 치명타(F115) | 비치명 축이고 힘 요구라 우선순위 낮음 |
- 덫 무기는 1.0 베이스(Clockwork Trap 등) 공개 수치로 출시 후 정한다.

## 레벨 1부터의 성장 루트 (개정 3, 레벨은 F093의 0.5.5 티어 기준)
| 레벨 | 구성 |
|---|---|
| 1 | 덫 무기: 동결의 덫 + Shrapnel Trap(기본). 세트 2 단검: 연막(I) |
| 1 (12-12 추가) | 동결의 덫에 Freeze·Ice Bite I. 덫 무기 교체가 빙결·피해 모두의 1순위. 덫 재사용 대기 중 Shrapnel Trap |
| 7 | **뇌진탕 덫 → 빙결 + Icy Blast 콤보 완성** (동결 먼저 던짐, 덫이 터진 뒤에만 연막). 보스는 얼면 뇌진탕 3연타 |
| 15~20 (12-12 추가) | 트리 Shattering |
| 22 (12-12 추가) | **빙결 표식(Freezing Mark)** — 보스 빙결 가속 |
| 11 | Herald of Ice, Ghost Dance (정신력 A안) |
| 전직 1차 | Expert Planning |
| 15~23 | 화염 덫·독 덫은 넣지 않는다(버튼 절감). 보조 젬 강화 |
| 전직 2차 | Izaro's Prototype → 보스 반복 기폭 |
| 32 | **Detonate** — 맵핑 즉시 기폭, 보스 은신 개시 |
| 전직 3차 | Lord's Labyrinth |
| 전직 4차 | Stolen Sight |
| 52 | **Weaver's Trap** — 버튼 3개로 복귀 |
| 엔드게임 | Contingency Plan(선택), 정신력 A/B 비교, 갈래 검토, 납 덫(48)·무거운 덫(77) 맵핑 비교 |

## 단계별 평가 (개정 3)
| 단계 | 평가 | 근거 / 막히는 조건 |
|---|---|---|
| 스타터 | 상 | 7레벨 콤보 완성, 원거리, 무기 하나 / 초반 재사용 대기 공백(사용 횟수 2~3회로 완화) |
| 성장 | 상 | 노출, 유니크 빙결 3회 소모, Herald of Ice 연쇄 / 덫 무기 피해 미확인 |
| 피나클 | 상(토템 세부에 좌우) | 토템 반복 기폭은 공식 설명됨 / 반복 횟수·재빙결 주기·빙결 면역 보스 |
| 어려운 T15 | 중상 | 이동 겸용 연막, 연쇄 폭발 / 재사용 대기형이라 순수 속도는 회오리류보다 느림, "재사용 회복 감소" 수정치에 약함 |

## 갈래 (개정 3에서 주 엔진에서 내린 것)
### 갈래 1: 궤뚫기 부여·추출 고리 (개정 2까지의 보스 엔진)
1. 보스 앞에 Shrapnel Trap(궤뚫기 부여)과 동결의 덫(궤뚫기 추출)을 설치하고 Izaro 토템을 세운다.
2. 토템이 2초마다 두 덫을 다시 터뜨린다. 부여 → 추출 → 얼음 파편이 반복된다. 부여하는 스킬과 추출하는 스킬이 서로 달라서 "궤뚫기를 걸 수 있는 명중은 추출할 수 없다" 규칙과 충돌하지 않는다.
3. 덫이 폭발할 때마다 다트가 중독과 불구(Maim)를 추가한다.
4. Expert Planning의 재사용 회복이 덫 사용 횟수와 토템 주기를 함께 올린다.
5. **(개정 2) 추출 폭발 고리:** 다트가 이미 중독을 걸어 두므로, 동결의 덫이 궤뚫기를 추출할 때마다 '중독된 대상 추출 폭발'(저장 피해, 1.5m)이 추가된다(F001). 궤뚫기는 최대 20 중첩이라, 부여(Shrapnel 3회·Cluster 다수)가 추출보다 빠르면 버려지는 몫이 생긴다 → 출시 후 부여·추출 비율 측정.
6. **(개정 2) 폭딜 구간:** Contingency Plan으로 모든 덫 재사용을 초기화하고 다음 덫 피해를 증폭해, 토템 범위에 덫을 한꺼번에 다시 깐다.
7. **(개정 2) 52레벨 이후:** Cluster Trap을 궤뚫기 부여원으로 추가해 Shrapnel Trap과 비교한다.

- (개정 2까지 여기 있던 "갈래 C: 토템 + 뇌진탕 덫 빙결 소모"는 개정 3에서 주 엔진으로 올렸다. 위 「콘셉트」 참조.)

#### Grand Heist 선택 (CQ16)
- **(개정 2) 정리:** Maligaro's **Workshop**(Target 노드: Spectral 궤뚫기·Neurotoxin)은 Grand Heist와 별개라 Izaro와 함께 찍을 수 있는 것으로 보인다(공식 시연 F084). Grand Heist에서 포기하는 것은 Maligaro's **Perfection**(아이템: 궤뚫기 추출 +1)뿐이다.
Izaro's Prototype을 고르면 Maligaro's Perfection(궤뚫기 추출 +1)을 포기한다. 현행판은 처치 자원에 의존하지 않는 보스 엔진을 위해 Izaro를 유지한다. CQ1이 반박되면 Perfection으로 바꾸고, 궤뚫기 부여·추출 순환(Cluster Trap 부여 + 동결의 덫 추출)을 주력으로 삼는다.

### 갈래 2: 가스 구름 기폭 맵핑 (개정 2까지의 맵핑 엔진)
- 독 덫으로 가스 구름을 깔고 화염 덫(기폭 장치, Leave No Trace 20% 증폭)으로 터뜨린다.
- 무리는 뇌진탕 덫의 기절·넉백과 Brazier 기반의 점화 확산으로 처리한다.
- 덫마다 사용 횟수가 +1이어서 연속으로 던질 수 있다.
- **(개정 2) 맵에서는 Izaro 토템을 쓰지 않는다.** 토템이 서 있으면 덫이 적의 접근으로 터지지 않고 파동(2초 주기)으로만 터진다(F083). 맵핑은 근접 발동과 화염 덫·기폭으로 하고, 토템은 보스·정예 상대에만 세운다.

### 갈래 3: Embrace the Night 방어 (개정 2까지의 방어)
- Embrace the Night: 레벨 90 기준 Nightguard 1,000의 완충. 회피·ES 혼합 방어구.
- 덫을 미리 설치하고 거리를 둔 채 싸운다. 빙결, 기절, 힘줄 절단으로 접근을 끊는다.
- 스피릿 없이 굴러가도록 짰다. 토템은 마나만 쓰고, 스피릿을 쓰는 지속형 노드(Scapegoat, Cadigan)는 일부러 뺐다.

## 덫 축 확장: 다른 전직으로 운반하기 (2026-12-11 추가, 대곤님 "계속 확장" 지시)
스킬에는 직업 제한이 없으므로(F087), 이 빌드의 핵심 콤보(빙결 → 뇌진탕 덫 Icy Blast)를 다른 전직에 실을 수 있다. 후보를 같은 기준으로 계속 추가한다.

| 전직 | 빙결을 거는 방법 | 버튼(맵/보스) | 장점 | 미확인·약점 | 우리 등급 |
|---|---|---|---|---|---|
| **인필트레이터** (현행) | 동결의 덫 | 3 / 3~4 | Izaro 토템 반복(공식 시연), Expert Planning | 토템 재무장이 덫 자원을 쓰는가(CQ26), Payoff 덫 재무장(CQ17) | **S** |
| **Acolyte of Chayula** (몽크) | Unravelling 선택지 "혼돈 적중이 빙결 축적에 기여"(1.0 원문, F105) → 혼돈 Null Trap(XI, 41레벨, 471%)이 맵 정리와 빙결을 함께 맡음 | 1 / 2 (S22 주장) | 동결의 덫이 필요 없음. 토템 의존이 없어 CQ26 위험을 피함. 보라 불꽃 중첩당 피해 7% 추가 혼돈(최대 10중첩) | Null Trap 이전(1~40레벨)은 이 빌드와 같은 운용 / Unravelling은 Waking Dream을 먼저 찍어야 함 / 혼돈 적중만으로 보스 빙결이 충분한가 / 불꽃 수집(수집 거리 확보 필요) / 몽크 시작 위치와 덫 노드 거리(트리 미공개) | **A (후보)** |
- Chayula 후보는 jungroan 영상(S22)이 출처다. 메커니즘(Unravelling 빙결 선택지, 보라 불꽃 수치)은 원문·툴팁으로 확인했고, 버튼 수와 운용은 그 영상의 주장이다(평가, 근거로 쓰지 않음).
- **CQ26이 "자원을 쓴다"로 나오면** 인필트레이터의 우위가 줄어 Chayula 후보와의 차이가 좁혀진다. 그때 두 전직을 출시판에서 직접 비교한다.
- 다음 검토 예정: 어쌔신(어둠 매복 + 기폭으로 덫 폭딜, S9의 기폭 매복 아이디어와 연결), 그 밖에 덫·빙결과 맞물리는 전직.

## 엔드게임 확장 후보: 단검 Eclipse 꿰뚫기 (2026-12-11 추가, 대곤님 지시)
출처: 춘삼 「무한 일식 빌드 가이드」(S23, 평가·주장은 근거로 쓰지 않음). 메커니즘은 툴팁으로 대조(F117~F119). 덫 빌드를 키운 뒤 엔드게임에서 단검으로 넘어갈 때의 후보다. 스타터 판단과는 무관.

| 항목 | 내용 | 상태 |
|---|---|---|
| 핵심 | Eclipse 지속 중 모든 공격이 은신·최대 어둠 소모로 처리(어둠 30 기준 60% 증폭), 그림자 지속 정지 | 툴팁(사전 체험 유래) |
| 어둠 공급 | Grim Bargain(정신력 60, 치명타 시 어둠 3) + 세트 2 Quecholli(양손 둔기, 이 무기 치명타 100%)로 세운 Voltaic Barrier(0.25초마다 명중) | 툴팁 |
| 맵핑 | Whirling Blades(꿰뚫기 강도 250% 증폭, 소모 어둠 1당 1발 추가) → 벽을 지난 투사체의 광선이 꿰뚫기를 바로 추출 → 인필트레이터 유령 꿰뚫기 혼돈 폭발 | 툴팁 + 전직 원문 / 연결은 주장 |
| 우리 빌드와 연결 | 현행판 갈래 1(꿰뚫기 고리)의 약점이던 "추출을 누가 맡느냐"의 해답 후보. 인필트레이터 노드(Maligaro's Workshop, Cadigan's Forge)를 그대로 공유 | 판단 |
| 요구 | Eclipse·Whirling Blades 52레벨, Quecholli 38레벨·**힘 68**(쉐도우는 트리로 확보), Plaguefinger 등 장비, 버튼 3개 이상 + 팩마다 벽 설치 | 툴팁 / 판단 |

**출시 후 확인할 것**
1. ~~세트 2 Quecholli의 100% 치명타가 세트 1 단검 투사체가 일으킨 광선에도 적용되는가~~ → **적용된다(대곤님 제공, 2026-12-11, 제공됨·내용 미검증, F118).** 출시판에서 한 번만 재확인
2. Eclipse 유지 시간: 소모가 4초 뒤 초당 6에서 매초 40%씩 증가 → 어둠 획득 속도별 실제 유지 시간과 재시전 간격(F117)
3. 광선이 투사체 명중 직후 꿰뚫기를 추출하는 순서, 유령 꿰뚫기 폭발량
4. Eclipse 중 그림자 피해(영상의 "6개 이상·각 50%" 주장은 툴팁 미확인)
5. 덫 빌드에서 넘어갈 때 트리 재분배 비용(힘 68 확보 포함)

## 패시브 트리 4차안 D: 3차안 C + 빙결 보강 (2026-12-12, 대곤님 플레이 소감 반영)
3차안 C에 Shattering(빙결 축적 30%)·Deep Freeze(빙결 축적 20%, 언 적 냉기 저항 -8%)를 필수로 넣고 113점을 다시 풀었다. **C의 노터블은 모두 남고** 소형 몇 개만 바뀌었다. 피해 가치 152.6 → 149.3, 생존 30.6 → 31.3. 속성 34개(힘 18 / 민첩 8 / 지능 8, 빙결 표식·Frost Bomb 요구용).
- 트리 보기(vaal.tools, 30·69·96·107·113점 5단계, 가져오기 113/125·전직 8/8 확인): ` https://vaal.tools/passive-tree/?cls=shadow&asc=Shadow2&p=0gX7CBmwBbsDhgS8CMwCqgK2BtkL4QdLiAK2CnrYCYUFULADtgesBLMBlwLqBMgCaO8C9QG9BZcCnAGVAbgHlAS2BM4KgALhCqwL4gO3AtcE_gsEwgKgAs0BhgHRBMYBGOcE_AGqBZoB9gG9Bzx90wSKAZ8JYo0CpwV3kQLQBIQGcpUBnAllM0vSAjizA8YO6wd3wgX9Ar0Cow6MBY0DiQyMAZ4Ec78DiAGoAtUDxQOPCYALdBaLBZgJiQNBYPkClgOMA4sGOYoB_ANZ4Ai9Bb0HlAroA6MF_AQ&a=3212121311123122113113132313112111&s=n%3D1%25EB%258B%25A8%25EA%25B3%2584%2B%252830%25EC%25A0%2590%2529%26cls%3Dshadow%26asc%3DShadow2%26p%3DzQ7LLOQV2AmxGP4MvQWYH-8btwLZEK8G1wXxGdMEigGfCe8CihW0Cp0D6wPqHKktsgSwA6kblQa7EJYD1g6zFg%26a%3D111121111&s=n%3D2%25EB%258B%25A8%25EA%25B3%2584%2B%252869%25EC%25A0%2590%2529%26cls%3Dshadow%26asc%3DShadow2%26p%3D0gX7CIoNiAvgCNkL4QfTArYKetgJhQWABLYHrASzAZcCsgdo7wL1Ab0FlwL9DbYEzgrhDKwL4gO3AtcEggziBM0B1wXFBvwBxAb2Ab0HPH3TBIoBnwnvAq8I2wy0Cp0D6wPGDuIIwgW6Ba8Tlg-qBXO_A7AD1QPUDIALigGLBZgJoweWA9oK_AO5CfoM%26a%3D321213111312211311321312111&s=n%3D3%25EB%258B%25A8%25EA%25B3%2584%2B%252896%25EC%25A0%2590%2529%26cls%3Dshadow%26asc%3DShadow2%26p%3D0gX7CMkFuwOGBLwIzALgCNkL4QdLiAK2CnrYCYUFULADtgesBLMBlwLqBMgCaO8C9QG9BZcCnAGVAbgHlAS2BM4K4QysC-IDtwLXBIIMwgKgAs0B1wXFBvwBxAb2Ab0HPH3TBIoBnwlijQKnBYgD0ASEBnKVAZwJmAGdAzizA8YO6wd3wgX9Ar0CrxOWD4wBngRzvwOIAagC1QPUDIALigGLBZgJygNg-QKWA5cJwwH8A1ngCL0FvQeUCosJ_AQ%26a%3D3212121311123122113113132313112111&s=n%3D4%25EB%258B%25A8%25EA%25B3%2584%2B%2528107%25EC%25A0%2590%2529%26cls%3Dshadow%26asc%3DShadow2%26p%3D0gX7CBmwBbsDhgS8CMwCqgK2BtkL4QdLiAK2CnrYCYUFULADtgesBLMBlwLqBMgCaO8C9QG9BZcCnAGVAbgHlAS2BM4K4QysC-IDtwLXBP4LBMICoALNAdcF3gHnBPwBqgWaAfYBvQc8fdMEigGfCWKNAqcFd5EC0ASEBnKVAZwJZTNL0gI4swPGDusHd8IF_QK9AqMOjAWWD4wBngRzvwOIAagC1QPUDIALdBaLBZgJiQNBYPkClgOMA4sGOYoB_ANZ4Ai9Bb0HlAqLCfwE%26a%3D3212121311123122113113132313112111&s=n%3D%25EC%2599%2584%25EC%2584%25B1%2BLv90%2BD%253A%2B%25EB%25B9%2599%25EA%25B2%25B0%2B%25EB%25B3%25B4%25EA%25B0%2595%2B%2528113%25EC%25A0%2590%2529&si=4 `
- 포인트별 찍는 순서와 스킬·보조 젬 순서: https://github.com/gonyhon/POE2-Collaboration/blob/main/build-references/passive-tree-1.0/shadow-trap-levelup-order-d.md
- 3차안 C 자료(설계 근거·이전 순서)는 그대로 둔다: https://github.com/gonyhon/POE2-Collaboration/blob/main/build-references/passive-tree-1.0/shadow-trap-plan-lv90-c.md

**1·2차안의 오류 정정 (F127).** 쉐도우는 몽크와 시작점을 같이 쓰고, 시작 지역 노드 35개가 쉐도우일 때 다른 문구가 된다(data.json classes[Shadow].overridePairs → skillOverrides). 1·2차안은 이 치환 없이 몽크 문구로 평가했다. 계산 도구(graph.py)에 치환을 넣고 다시 풀었다.

| 포인트(레벨 추정) | 목표 노터블(찍는 순서) |
|---|---|
| 1–33 (~Lv28) | Paralysed in Fear(경로에 Careful Planning) → Concussive Attack → **Shattering**(15~20레벨) → **Engineering Enigma**(경로에 **Specialty Sapper**) |
| 34–70 (~Lv55) | Catalytic Trigger → Immaterial → Thin Ice → **Deep Freeze** → **Heavy Frost** → Inner Faith → **Pliable Flesh** |
| 71–97 (~Lv74) | First Principle of the Hollow → Clever Construction(경로에 Prospero's Pact) → Climate Change → Escalating Mayhem → Efficient Contraptions |
| 98–113 (~Lv90) | Echoing Frost → Nature's Bite → **Chakra of Life** → Coming Calamity(정신력 A안) → Mindful Awareness → 마무리 소형 |
- Shattering을 당겨서 Engineering Enigma·Specialty Sapper는 3차안보다 약 3레벨 늦다(~28레벨).

- 생존: 받은 피해의 **24% 생명력 회수**(Pliable Flesh 8% + 회수 소형 4×4%), Chakra of Life(최대 생명력 3%, 회복 10%), 회피·ES·흘려내기는 2차안 수준 유지.
- 2차안에서 빠진 것: Harness the Elements, Shimmering, First Teachings of the Keeper, The Hollowkeeper. **Lv90 이후 1순위는 The Hollowkeeper(저주 효과 50% 감소, 4점).** T15 저주 맵이 버거우면 Catalytic Trigger 쪽 4점과 바꾼다.
- 속성 노드 34개: 힘 18 / 민첩 8 / 지능 8(초반 힘 위주). 나머지 민첩·지능은 장비로.
- 전직 8점: Lord's Labyrinth → The Grand Heist(Izaro) → Expert Planning → Stolen Sight(변경 없음).
- B안(정신력 0): Coming Calamity 자리에 Embrace the Night.
- 레벨 추정은 vaal.tools의 0.x 캠페인 기준이라 대략적인 위치다.

**트리에서 유지되는 판단:** Heavy Frost(빙결된 적의 양수 원소 저항 무시, F122)가 핵심이라 관통·노출은 넣지 않는다. Expert Planning은 재사용 대기 있는 비즉시 스킬에 사용 +1(F121).

**보조 젬 갱신(2026-12-11 저녁, 신규·변경 보조 젬 전부 열람, F128):** 뇌진탕 덫에 Cold Attunement(냉기 25% 추가), 이자로 토템에 Escalating Totems, 연막에 Deatheater(은신 때 시체로 생명력 회복). Heft는 냉기로 바뀐 Icy Blast에 붙는지 미확인이라 뺐다. 후보: Cold Mastery, Calculated Traps(CQ32), Skitterbots, Uhtred's Constellation(계보). 정리: https://github.com/gonyhon/POE2-Collaboration/blob/main/build-references/gap-review-2026-12-11.md

## 결론을 바꿀 수 있는 미확인 전제 (개정 3 갱신)
1. **토템이 뇌진탕 덫(Payoff)도 재무장해 Icy Blast를 반복하는가, 같은 파동에서 동결의 덫 빙결을 바로 쓰는가, 재빙결 주기**(CQ17). 이제 주 엔진의 핵심. **가장 중요**
2. Izaro 반복 기폭의 세부: 반복 상한, 덫 지속시간 안에서 몇 번 터지는지, 재기폭 피해(CQ1)
2-1. **(2026-12-11 추가, 대곤님 지적) 토템 재무장이 덫 스킬의 자원을 쓰는가(CQ26).** 1.0에서 토템이 쓰는 스킬 비용은 플레이어가 내고, 대신 스킬을 쓰는 오브젝트는 그 스킬의 재사용 대기를 공유한다(F104 원문). Izaro 토템은 덫을 대신 "사용"하는 것이 아니라 설치된 덫을 파동으로 기폭·재무장하고 파동 주기가 따로 있어 이 규칙 밖일 가능성이 있다(추정). 그러나 재무장이 덫의 사용 횟수·재사용 대기·마나를 소모한다면 반복 횟수가 덫 재사용(6초)에 묶여 이 빌드의 보스 엔진 우위가 크게 줄어든다. 그 경우 Fubgun 계획(S9)처럼 직접 넣는 폭딜(동결 → 뇌진탕 연타 → 기폭 매복)을 보스 루프로 바꾸고, Grand Heist는 Maligaro's Perfection 쪽을 재검토한다.
3. 전직 부여 스킬(Izaro, 다트)을 낮은 캐릭터 레벨에서 쓸 수 있는가
4. 같은 계열 보조 젬 I·II를 두 스킬에 나눠 쓸 수 있는가
5. 덫 무기 기본 피해, Icy Blast 1363%는 단일 출처(vaal.tools)
6. 인필트레이터 Target 노드의 포인트 수와 Grand Heist와의 관계
7. 정신력 A(헤럴드)와 B(Embrace the Night) 중 어느 쪽이 피나클에 맞는가
8. 연막 은신 진입 시 덫 사용 횟수 회복 여부(위키 기재, 미검증)
9. (2026-12-11 추가) 은신 해제로 발동한 덫 노터블 3종이 이 운용에서 작동하는가(CQ29). Specialty Sapper의 빙결 추가 소모가 유니크 3회 한도에 더해지는가(CQ30). Izaro 파동 2.5초·피해 30% 감소(F124) 실측

12. (2026-12-12 플레이 소감 반영) 보스가 얼기까지 걸리는 시간(CQ45) / 보스 빙결 1회에 Icy Blast 몇 번(CQ46) / 고정 축적이 빙결에 붙는가(CQ31, 정의상 빙결이 고정에 포함 — 적용 쪽으로 기움) / Brittle Armour의 완전 파괴 조건 / 빙결 룬이 덫 무기에 들어가는가

11. (2026-12-12 운용 재설계) 은신 중 Detonate가 "은신 해제 발동"으로 인정되는가(CQ34, 안 되면 Prospero's Pact 제거) / Detonate가 준비 전·토템이 붙잡은 덫도 터뜨리는가(CQ35) / 재무장 무기의 반복·재사용 회복 적용(CQ36) / 연막 재사용 9초 vs 7.4초(CQ37) / Beguiling Shades가 보스 탐지에 통하는가(CQ38) / 은신 중 이자로 파동·재사용 회복(CQ39)

10. (2026-12-11 저녁 추가) 트리 시작의 고정 축적이 빙결 축적에 붙는가(CQ31). Calculated Traps·Escalating Totems가 이자로 파동에 적용되는가(CQ32·CQ33)

## 출시 후 테스트 (개정 3)
토템 1개 + 동결·뇌진탕 덫을 4m 안에 두고 10초 동안 Icy Blast 횟수 / 유니크 빙결 3회 소모 후 재빙결까지 걸리는 시간 / Herald of Ice가 덫 산산조각에 반응하는지 / 연막 처치 초기화 빈도와 세트 자동 교체 지연 / 다트가 토템 파동 폭발마다 발동하는지 / 정신력 A·B 피나클 생존 비교 / 낮은 레벨에서 Izaro 사용 가능 여부 / (12-12 추가) 은신 중 Detonate 시 Prospero's Pact 발동 표시 / 토템이 붙잡은 덫에 Detonate / 연막 후 보스가 은신을 깨기까지 시간(Beguiling Shades 유무) / 납 덫 재무장 맵핑 체감

## 발전 과정 요약
| 판본 | 핵심 | 바꾼 이유 |
|---|---|---|
| r1(2026-12-09, 원문 댓글 7525705142) | 어쌔신 쌍단검 독사 타격 중독. 은신 → 덫 동결 → 매복 → Assassin's Mark | 첫 독립 후보. 쌍단검 + 독사 타격 조합은 휴로 인계 기록 A2-3과 같은 결론이라 독립 아이디어로 주장하지 않았음 |
| r2(2026-12-09, 원문 댓글 7537360014 2절) | 실명 선행 → 동결의 덫 → 뇌진탕 덫 → 매복 → Eclipse, Dark Fortune | 영상 2편을 반영. 그 결과 **영상 해설의 운용 순서를 거의 그대로 골격으로 가져온 판본**이 되어, 설계 시야가 좁아졌다는 사용자 지적을 받음 |
| 개정 1(2026-12-10) | 갈래 C·Grand Heist 선택 추가, Dart Traps 효과 정정 | Fubgun 영상(장부 S9)을 대조하다 vaal.tools 툴팁에서 Grand Heist 3택1(F049)과 Dart Traps의 Maim(F050)을 확인함. 뇌진탕 덫이 Payoff·Hazard라는 툴팁 사실(F051)과 기존 Izaro 엔진을 Claude가 연결해 갈래 C를 만듦. S9의 운용 순서와 추천(덫 → 단검 전환, 4차 Perfection)은 평가로만 기록하고 골자에 반영하지 않음 |
| 개정 2(2026-12-10) | 공식 시연 반영, 맵 토템 운용 명시, Target/Grand Heist 구분, 추출 폭발 고리·Cluster Trap·Contingency Plan 추가 | 공식 Infiltrator Showcase(S17)로 반복 기폭이 개발사 설명으로 확인됨(F083). 토템이 위해 요소의 정상 기폭을 막으므로 맵 운용을 분리. 이전 개정에서 미뤄 둔 사실(F001·F002·F026~F028)을 반영 |
| 현행 | 인필트레이터 재무장 덫 공방 | 툴팁 14장(영상이 고른 스킬)에만 머물지 않고 전직 노드 규칙을 축으로 다시 설계. 덫이 양손 무기·위험 지대라는 사실과 Izaro·Lord's Labyrinth 노드를 연결 |
| **개정 3(2026-12-11)** | **추천 스타터(우리 등급 S)**, 빙결·충격 덫을 주 엔진으로 승격, 연막·Herald of Ice·Stolen Sight 채택, 궤뚫기 고리·가스 맵핑·Embrace the Night를 갈래로 | 사용자 제공 캡처로 두 덫·연막 문구 교차 확인. 독립 인스턴스 설계(S-2)와 비교해 버튼 수·근거 공개도가 나은 쪽으로 정리. 대곤님 반영 지시("반영해줘") |
| 개정 3 보완(2026-12-11) | 덫 축 확장(Chayula), 딜 증폭 후보, 장비 후보, 엔드게임 확장 후보(단검 Eclipse 꿰뚫기) 추가 | 대곤님 "계속 확장", 패치노트 전문 분석, S22·S23 |
| **플레이 소감 반영(2026-12-12)** | 트리 4차안 D(Shattering·Deep Freeze), 동결의 덫 보조 교체(Freeze·Ice Bite I·Cold Exposure→Brittle Armour), 22레벨 빙결 표식, 보스 뇌진탕 3연타, 재사용 대기 중 Shrapnel Trap·Frost Bomb | 대곤님 6레벨 실플레이: 보스 빙결이 느리고 단일 피해가 부족(F146). 빙결 메커니즘 재조사(F147~F151) |
| **운용 재설계(2026-12-12)** | 은신 규칙에 맞춘 맵핑·보스 루프, Detonate·Weaver's Trap 편입, 연막 보조 젬 교체, 이자로 대 재무장 무기 비교 | 대곤님 지적으로 덫 기본 메커니즘을 정리하다 "은신 중 덫 미발동" 규칙과 기존 루프의 충돌, 장부에 있던 Detonate·Weaver's 미반영, 재무장 무기 베이스 누락을 확인. 전문: https://github.com/gonyhon/POE2-Collaboration/blob/main/build-references/trap-operation-redesign-2026-12-12.md |
| 트리 3차안(2026-12-11 저녁) | 패시브 트리를 Lv90 113점 생존 보강판으로 교체, 쉐도우 노드 치환 오류 정정, 보조 젬 갱신 | 대곤님 생존 노드 지적, 신규 보조 젬·고유 전수 열람, 공식 데이터 치환표(S28) |

## 출처 구분
- **Claude가 엮은 부분:** 위험 지대 재무장을 보스 엔진으로 쓰는 구성, 부여 덫·추출 덫 분리 고리, Embrace the Night와 스피릿 없는 덫 운영의 결합, 성장 순서.
- **자료에서 온 부분:** 위 '설계를 정한 사실' 표의 각 기재.
- **쓰지 않은 부분:** 영상의 빌드 해설과 추천 조합. 외부 빌드 가이드는 검색하거나 열람하지 않음.
- **외부와 겹치는 부분:** (개정 2) 공식 Infiltrator Showcase의 엔드게임 시연(Izaro 토템 + 덫 다수 + 화살침 + 검은 독액)과 핵심 엔진이 겹친다. 이 판본의 엔진은 12-09에 노드 문구만으로 설계했고, 12-02 공개된 그 영상은 12-10에야 확인했다. 부여 덫·추출 덫 분리 고리, Embrace the Night 결합, 맵에서 토템 미사용 운용은 시연에 없는 부분이다.
- (12-12) 은신 중 덫을 깔고 Detonate로 매복 기폭하는 보스 개시는 Fubgun 영상 계획(S9)의 보스 순서와 같다. 개정 3까지 평가로만 기록했고, 이번에는 Detonate 툴팁(F132)과 은신 규칙(F134)을 근거로 들였다. 주력을 이자로 토템으로 둔 점은 다르다.
- 동결의 덫으로 빙결 → 뇌진탕 덫으로 소모하는 조합은 Fubgun 영상(S9)의 레벨링 루프와 겹친다. 갈래 C는 이를 Izaro 토템 재무장과 묶었다는 점이 다르다.


- **(개정 3) 독립 인스턴스와 겹치는 부분:** 주 엔진(빙결 → 뇌진탕 덫 + Izaro)은 독립 인스턴스 S-2와 같다. 이 조합은 이 댓글 개정 1(12-10)에서 갈래 C로 먼저 만들었고, 독립 인스턴스는 이 빌드 이름을 미리 본 상태였다(그 문서 1.3절). 연막·Herald of Ice·Stolen Sight·보조 젬 구성은 독립 인스턴스 안에서 검토 후 들여왔다.
- **(개정 3) 외부 평가와 겹치는 부분:** Fubgun 티어 리스트(S21)가 인필트레이터 덫을 S 티어로 두고 본인 리그 스타터로 골랐다. 이 평가는 근거로 쓰지 않았고 결론이 겹친 것으로만 기록한다.

사용자 승인: 대곤님이 채팅에서 "너만의 빌드"를 지시했고, 기존 판본을 안내로 교체하는 방식을 승인함. 개정 3은 2026-12-11 "반영해줘" 지시에 따름.
패시브 트리 섹션은 2026-12-11 대곤님 "추가해줘" 지시로 추가했고, 같은 날 "4가지를 전부 해야" 지시로 3차안으로 교체함. 운용 재설계는 2026-12-12 대곤님 "해봐" 지시에 따름.


---
_Generated by [Claude Code](https://claude.ai/code)_
