# 덫 씨앗 지도 (1단계, 2026-12-29, Claude)
대곤님 지시: 출발점은 "덫" 하나. 직업·스킬 무관. 
자료: PoB-PoE2 dev 1.0 데이터(스킬·보조·고유·옵션·트리·덫 도구 베이스), 기존 trap-mechanics-1.0.md(vaal.tools 메커니즘 기반), 사실 장부.

## A. 덫 규칙 (상태)
- 던지기는 공격 동작, 던지는 동안 이동 70% 감속(데이터). 보조 젬은 던지기가 아니라 덫이 발동시키는 스킬을 지원(패치노트).
- 착지 0.4초 뒤 준비(기폭 시간 수정치 적용), 준비된 덫은 1.6m 안 적에게 발동, 기본 한도 5(위키·데이터마인). 한도 초과 시 가장 먼저 깔린 덫이 터지지 않고 사라짐(F232 관찰).
- 은신 중엔 덫이 발동하지 않고, 던져도 은신이 안 깨짐. 은신 진입 시 덫 사용 1회 회복. 동시 발동은 놓인 순서대로(데이터마인).
- 위해 요소: 준비 상태에서만 발동·지속 감소, 재무장 시 지속 초기화 안 됨(패치노트).
- 덫은 던질 때 능력치 저장 후 폭발 때 명중(춘삼 S72 전언, 미검증) → 무기 세트 스냅샷 가능성.
- 덫 도구: 양손, 민첩·지능, 물리 피해·치명타 10~14%, 모든 베이스가 Shrapnel Trap 부여. 내재: 고정(Pinning), Release Toxins, 점화 확산 1.5m, 꿰뚫기 +1, Conduit, 둔화, **100% 재무장(4초, Lead·Heavy)**, 사용 +1(Clockwork·Mechanised), 한도 +1(데이터).

## B. 덫 스킬 (데이터, 20레벨 기준 쿨다운/저장)
- 화염 덫 6초/2: 화염, 점화 특화, 기폭 장치 유형
- 동결의 덫 6초/2: 빙결 축적 큼, 꿰뚫기 추출 시 Ice Fragments
- 뇌진탕 덫 6초/3: 대형 기절, 언 대상 Icy Blast(빙결 소모), 점화 대상 투사체로 점화 확산(불타는 땅), 가스 확장
- 독 덫 3초/3: 가스 구름, 기폭 장치에 맞으면 화염 폭발
- 번개 덫(Electrocution) 5초/2: 감전(Electrocute), 꿰뚫기를 번개화
- Null Trap 5초/1: 카오스, Grasp of Darkness
- Cluster Trap 8초/1: 폭탄 투사체(기폭 가능), 꿰뚫기
- Shrapnel Trap 3초/4: 무기 부여, 꿰뚫기
- Weaver's Trap(메타): 장착한 덫을 한 번에, 즉시 발동 덫은 장착 순서대로
- (전직) Dart Traps: 위해 요소가 터질 때 발동(인필트레이터)

## C. 덫과 맞물리는 톱니 (분류)
1. 수량·횟수: Multitrap(덫 +2, 사용 −1), 사용 +1(Engineering Enigma, Clockwork 베이스, 심연 Kurgal 접두, Expert Planning), 한도 +1(Clever Construction, 베이스), 재무장(Heavy/Lead 100%·4초, Rearm 보조, Efficient Contraptions 15%, Specialty Sapper 10%, 심연 Ulaman 15~25%), Izaro 토템 파동, Catalytic Trigger, Scrap Collector.
2. 붙잡았다 크게 터뜨리기: Calculated Traps(기폭으로만 발동, 증폭), **Pefected Priming(무장 중 초당 치명타 피해 25%, 최대 100%)**, Delayed Reaction(지속 끝에만 발동, 증폭), 은신 기폭(Detonate 매복·어둠 최대 60%, Chain Reaction, Careful Planning 첫 덫 피해 50%, Prospero's Pact 행운, Devastating Devices 재무장), Leave No Trace 20%, Explosives Expert(덫 치피 40%), The Infinite Pursuit 신발(위해 치확·치피 50%), Long Fuse(기폭 시간 스킬, 덫 적용 미확인).
3. 덫이 자동으로 돌리는 부가 스킬(무기 내재): Release Toxins(덫 발동 시 가스, 4초) → 화염 기폭 장치가 화염 폭발, Conduit(덫 발동 시 번개 빔 연쇄, 1초) → 감전 시도, 점화 확산 베이스, Dart Traps.
4. 원소 교차: 화염 덫(점화·기폭) ↔ 독 덫·Release Toxins(가스) ↔ 뇌진탕(가스 확장·점화 확산·빙결 소모) ↔ 동결의 덫(빙결) ↔ 번개(감전 지대·Conduit).
5. 전직: 덫 전용은 인필트레이터뿐(Leave No Trace, Expert Planning, Dart Traps, Izaro). 범용 증폭은 2차 결과(아마존·타이탄 +25% 조건부, 스톰위버 감전, 젬링 +16%, 마스터 앳 암즈 빙결 소모 +1).

## D. 엔진 가설 (계산 전)
- E1 숙성 일제 기폭: Multitrap로 많이 깔고 Calculated로 붙잡아 Pefected Priming(4초 → 치피 +100%) 숙성 → 은신 기폭(매복·어둠·순서 보너스) → 거대한 치명 한 방 → 가장 강한 점화 장기 유지(화염) / 빙결 소모 한 방(냉기).
- E2 가스 연료 자동화: Release Toxins 덫 도구 + 화염 덫(기폭 장치) → 덫이 터질 때마다 가스, 다음 화염 폭발이 가스를 터뜨림(+Leave No Trace). 뇌진탕이 가스 확장. 대가: Heavy Trap 100% 재무장 포기.
- E3 재무장 반복: Heavy Trap + 재무장 확률 + Izaro 파동 + Multitrap → 덫 하나가 여러 번. Escalating Mayhem(발동 수당 최대 50%)과 맞물림.
- E4 수량 복권: Multitrap + 사용 횟수 + 한도로 동시 치명 판정 수 증가(가장 강한 점화 규칙에서 치명 편차 이득).
- E5 빙결 소모(기존 냉기): 동결의 덫 → 뇌진탕, 소모 +1(Specialty Sapper, One with Winter).
- E6 부가 원소 자동: Conduit 번개 빔·Charged Mark 감전 지대로 감전 축.
