# 1.0 자료 누락 범주 점검 (2026-12-11, Claude)

목적: 쉐도우 덫 빌드 설계 때 읽지 않았던 1.0 자료 범주를 찾아 전부 읽고, 빌드에 걸리는 것만 정리한다.

## 점검 범위와 방법
- 기준 목록: vaal.tools/release-1-0/ (Early 1.0 Datamine, "오류 가능, 당일 수정 중" 표기). 열람 시각 2026-12-11 약 20시(KST).
- 12-10 독립 설계(reviews/independent-design-2026-12-10/design.md) 당시에는 1.0 신규 보조 젬 전부, Weaver's Trap 등 9개 스킬이 404(이름만 공개)였다(F48). 그래서 이번에 아래 범주를 새로 읽었다.

| 범주 | 개수 | 읽은 방식 | 상태 |
|---|---|---|---|
| 신규 보조 젬 | 91 | /skills/?tab=support&release=new 목록 효과 전문 | 전부 읽음 |
| 변경 보조 젬 | 421(목록상 242) | /skills/?tab=support&release=changed 목록 효과 전문 | 전부 읽음(현행 효과만, 변경 전후 비교는 없음) |
| 신규·변경 고유 아이템 | 143쪽 | 각 /uniques/<이름>/ 쪽 본문 | 전부 읽음. 패치노트로만 연결된 신규 고유(Shiversting, Sorrowshroud, Winter's Bite, Zalatl's Ire 등)는 효과 미공개 |
| 덫 관련 스킬 | Freezing·Concussive·Shroud·Izaro's Prototype·Null·Weaver's·Cluster·Detonate·Shrapnel·Contingency Plan·Cobra Lash·Viper's Bite·Jagged Edge·Cloak of Darkness·Grim Bargain | 각 /skills/ 쪽 | 읽음. 모두 "미검수(not yet reviewed)" 표기 |
| 변경 메커니즘 | Hazards·Cooldowns·Freeze·Exposure·Limit·Totems | /mechanicss/1-0-preview/ | 읽음(내용은 패치노트와 같음) |
| 룬 | Body·Desert·Glacial·Iron·Mind·Stone·Storm 등 | /currency/1-0-preview/ | 읽음 |
| 사전 공개 영상 링크(Prospero's Coin, 덫 베이스 일부 등) | - | 영상 | 열지 않음(영상 규칙상 별도 처리 필요) |

## 빌드에 걸리는 것

### 보조 젬 (등급: 위키·데이터마인, 미검수)
| 젬 | 효과(요지) | 판단 |
|---|---|---|
| Cold Attunement | 피해의 25%를 냉기로 추가, 화염·번개 피해 50% 감소 | 동결의 덫(전부 냉기)에 손실 없는 25%. 1순위 피해 후보 |
| Cold Mastery | 냉기 스킬 +1레벨 | 동결의 덫 후보 |
| Uhtred's Constellation(계보) | 쿨다운 스킬 종류당 8% 증폭, 비즉시 스킬 쿨다운 사용 +2, 회복 속도 50% 감소 | 덫·연막 등 쿨다운 스킬 3~4종 사용 → 24~32%. 계보 젬이라 1개 |
| Second Wind I~III | 쿨다운 사용 2배, 회복 속도 40~50% 감소 | 보스 앞에 덫을 몰아 까는 용도 |
| Escalating Totems | 토템 지속 30% 증가, 초당 스킬 속도 5%(최대 20%) | 이자로 토템 4번째 칸. 스킬 속도가 파동 주기에 붙는지는 미확인(파동 주기는 "재사용 대기시간 회복" 수정치를 받는다고 기재) |
| Deatheater | 은신 진입 시 시체 최대 15구 소모, 시체당 생명력·마나 1% 회복 | 연막 3번째 칸. 생존 |
| Calculated Traps | 덫 피해 15% 증폭, 적이 밟아서는 발동 안 함, 기폭 스킬로만 | 이자로 파동이 "기폭"으로 인정되는지 미확인 |
| Skitterbots | 덫이 앞에 떨어져 적에게 달려가 발동, 발동 범위 60% 감소 | 맵핑 편의 후보 |
| Rearm I / II | 재무장 Surpassing 확률 25% / 35% | 기존 채택 유지 |
| Elemental Confluence(구 원소 병기 III) | 원소 공격 피해 20% 증폭, 적의 원소 상태이상 1종당 5%, 원소 상태이상 부여 불가 | 뇌진탕 덫은 빙결을 "소모"하는 쪽이라 부여 불가 단점이 작음. 이름: 출시 목록은 Elemental Conflux, 젬 데이터는 Elemental Confluence로 표기가 다름 |
| Breachlord's Rift / Brittle Armour | 빙결 대상 방어구 파괴, 완전 파괴 시 냉기 받는 피해 증가 | 수치 미공개. 보스 배율 후보로만 기록 |
| Tul's Stillness | 냉기의 40%를 카오스로 추가 | 후보 |
| Overpowering Fury | 강한 기절 시 5초간 피해 25% 물리 추가 | 뇌진탕 덫 후보 |

### 고유 아이템 (등급: 데이터마인)
| 아이템 | 요구 | 걸리는 점 |
|---|---|---|
| The Pandemonius(목걸이) | 52 | 빙결된 적에게 적중 시 몬스터 원소 저항을 반전. 무거운 서리(양수 저항 무시)보다 강하다(40% → -40%). 엔드게임 목표 |
| Sine Aequo(장갑) | 65, 힘·민첩·지능 32 | 50% 축적에 고정(빙결 포함) → 빙결이 두 배 빨리 걸림 |
| The Infinite Pursuit(신발) | 16, 힘 23 | 생명력 +80~100, 이동 15%, 위험물(Hazard) 치명타. 힘 위주 노드와 맞는 레벨링 신발 |
| Nightwalker(신발) | 5 | 이동 10%, 은신 중 이동 10%. 초반 신발 |
| Icetomb(갑옷) | 16, 힘·지능 17 | 힘·지능 각 +20~30, 냉기 저항 +75%. 초반 속성 부족 해결 |
| Enfolding Dawn(갑옷) | 1 | 정신력 +100(지능 기본 보너스 없음). 정신력 문제 해결 수단 |
| Alpha's Howl(투구) / Ligurium Talisman(목걸이) | - | 정신력 +60 / +25~35 |
| The Taming(반지) | 42 | 원소 상태이상 종류당 피해 10~20% |
| Revered Resin(목걸이) | 8 | 힘·생명력, 초반 |

### 룬 (패치노트와 같음)
- Body Rune: 방어구에 넣으면 최대 생명력 +30/60/75/90.
- Stone Rune: 방어구에 넣으면 기절·상태이상 한계치 +50/80/110/140.
- 속성(힘·민첩·지능)을 주는 룬은 이번 목록에서 찾지 못했다. 속성은 노드와 장비로 채운다는 기존 판단을 유지한다.

### 스킬 데이터에서 다시 확인된 것
- Izaro's Prototype: "덫을 정지 상태로 붙잡아 적이 밟지 못하게 하고, 주기적 파동으로 발동시키고 재무장한다", 2.5초마다 파동, 기폭된 위험물 피해 30% 감소. "재사용 대기시간 회복" 수정치가 파동 빈도에도 적용. → CQ26(토템이 덫을 반복 발동하는가)은 데이터 문구상 "예"로 기재됨. 실측 전까지 검증 필요.
- Concussive Trap: 적중 시 빙결을 소모해 Icy Blast(250~1217%). 1.0에서 빙결은 고유 몬스터 3회, 레어 2회까지 소모 가능(패치노트).
- Freezing Trap: 꿰뚫기 1회 추가 추출, 꿰뚫기 추출 시 Ice Fragments 발동. Cluster Trap(꿰뚫기 3회)과 짝이 된다(12-10 설계에 "선택"으로 기재된 조합과 같음).
- Weaver's Trap(티어 13, 요구 52): 장착한 덫을 한 번에 모두 던지고 쿨다운을 소모하는 메타 젬. 12-10 설계 때는 효과 미공개였다. 보스 시작 시 덫 깔기를 한 번에 하는 후보.

## 결론에 대한 영향
- 덫 2종 + 이자로 토템 + 연막 골격은 바뀌지 않는다.
- 보조 젬 칸 선택은 바뀐다(요약표 4절 반영): 동결의 덫에 Cold Attunement, 이자로 토템에 Escalating Totems, 연막에 Deatheater.
- 엔드게임 장비 목표에 The Pandemonius, Sine Aequo 추가. 레벨링 장비에 Infinite Pursuit, Icetomb 추가.
- 정신력 부족(계획 A 90~100 필요)은 Enfolding Dawn·Alpha's Howl로 메울 수 있다.
