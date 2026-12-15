# 쉐도우 덫 · 스킬 태그 활용 조사 1차 (2026-12-15)

요청(대곤님): 뇌진탕 덫·동결의 덫 태그(위해 요소, 파편, 바람, 청산 등)를 올려 주는 수단을 쓰고 있는지 확인하고, 활용 방법을 찾는다.

## 1. 태그가 실제로 어디 붙어 있나 (PoB dev 1.0 데이터, 확인됨)
| 게임 태그(대곤님 판독) | 실제 담당 부분 | PoB skillTypes |
|---|---|---|
| 뇌진탕: 덫·위해 요소 | 던지는 부분(ConcussiveTrapThrowPlayer) | ThrowsTrap, Hazard, Cooldown |
| 뇌진탕: 바람·청산·효과 범위·지속시간 | 터지는 부분(ConcussiveTrapPlayer) | Wind, SkillConsumesFreeze(청산 = 빙결 소모로 추정), Area, Duration |
| 동결의 덫: 덫·위해 요소·냉기 | 던지는 부분 | ThrowsTrap, Hazard, Cold |
| 동결의 덫: 투사체·파편 | Ice Fragments(꿰뚫기 추출 시 발동, IceFragmentsFreezingTrapPlayer) | Projectile, Fragment, IceFragment, DetonatesAfterTime |
- 얼음의 전령 보조 '얼어붙은 악의'가 내는 Ice Fragments도 Fragment 태그다(sup_dex: 언 대상 처치 시 Ice Fragments 발동). 즉 파편 강화는 동결의 덫 꿰뚫기 파편과 전령 연쇄 파편 둘 다에 들어간다(추정: 노드 문구 "Fragment Skills"가 두 스킬에 적용).

## 2. 지금 쓰고 있는 것
- 위해 요소·덫: 트리 G2에 있음 — Trap Damage 12%×3(79~85점), Hazard Damage 12%×3 + Escalating Mayhem(위해 요소 발동마다 피해 10%, 최대 50%)(99~103점), Hazard Area 소형 3, Specialty Sapper(위해 요소 빙결 소모 +1회, 재무장), Clever Construction, 덫 재사용 소형 다수.
- 파편: 없음. 바람: 없음. 청산(빙결 소모): Specialty Sapper가 해당(빙결 소모 횟수 +1).

## 3. 후보
**파편(트리, G2에서 거리)**
| 노드 | 거리 | 문구 |
|---|---|---|
| Hoarfrost | 8 | 최근 파편이 발동되지 않았으면 파편 스킬 투사체 +3 / 파편 빙결 축적 25% |
| Avalanche | 8 | 파편 기폭 시간 30% 감소 / 투사체 +1 |
| Gelid Fangs | 20 | 파편 빙결 축적 35% |
| Congelation | 20 | 파편 피해 50% 증가 / 기폭 시간 30% 증가 |
| Shattering Claws | 20 | 파편 20% 확률로 두 번 기폭 |
- 가치표(피해 기준, 맵핑 미반영) 비용: Hoarfrost 고정 시 203.4 → 179.6(−12%), Hoarfrost+Avalanche 고정 시 → 167.9(−17%). R9 영역 ILP, G 앞 66점 고정.
- 가치표의 한계: Congelation은 규칙에 안 걸려 0으로 계산됨(파편 피해 규칙 없음). 파편 투사체 증가의 맵핑 가치(연쇄 범위)는 반영되지 않음.

**바람(보조 젬, 뇌진탕에 달 수 있음)**
- Impact Shockwave: 바람 공격이 대형 기절을 일으키면 피해를 주는 여진(반경 1.5m 수치 표기). 뇌진탕은 대형 기절 축적이 큰 스킬 → 맵핑 범위 보조 후보.
- Fan the Flames I/II: 점화 대상 필요 → 해당 없음(F238).
- 트리에 바람 전용 노드 없음(Mutewind Agility는 무관).

**위해 요소(보조 젬)**
- Rearm I/II(사용 중이던 계열), Controlled Hazard(생성 3초간 발동 불가), Delayed Reaction(생성 직후·지속 끝에만 발동, 지속 감소, 피해 증폭) → 덫 즉발 운용과 충돌, 보류.

## 4. 남은 조사
- 고유 아이템·주얼 옵션에서 위해 요소·파편·바람·빙결 소모 문구(poe2db 전체).
- 파편 투사체 +N이 동결의 덫 파편·얼어붙은 악의 파편에 실제로 적용되는지(검증 필요).
- 뇌진탕의 대형 기절 발생률(맵 일반 몹) — Impact Shockwave 가치 판단용.
- 맵핑 가치를 넣은 가치표로 파편 경로 재계산.

## 5. 대곤님 판단(2026-12-15)
- 조건: 보스 피해가 낮아지면 안 된다. 맵핑은 지금도 나쁘지 않다(일반 몹은 기절할 틈 없이 얼어버림 — 관찰).
- 결과: 파편 트리 경로(Hoarfrost·Avalanche, 가치표 −12~−17%)와 Impact Shockwave(대형 기절 전제)는 제외.
- 남은 방향: 보스 피해를 깎지 않는 수단만 — 장비·주얼·고유 아이템의 위해 요소/덫/빙결 소모 옵션.
