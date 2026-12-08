# 뜀틀 충격 / Vaulting Impact

분류: Active Skill · slug: `vaulting_impact`

태그(출처 행 표시): 공격 [Attack], 효과 범위 [AoESkill], 근접 [Melee], 강타 [Slam], 물리 [Physical], 지속시간 [DurationSkill], 이동 전용 [Travel], 청산 [Payoff]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:376` (Active Skill) → `32ac140a7f29db5923147d592833c367122da7f1d5b173b43f26b30bcd85b7f6:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/376` · [페이지](https://poe2db.tw/kr/Vaulting_Impact)

## 팝업 32ac140a7f29 · ko

전체 변형 ID: `32ac140a7f29db5923147d592833c367122da7f1d5b173b43f26b30bcd85b7f6:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/237cd5dedad149a4cff700fe37507367de768714cbdf3b34698c5420819c765c) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/237cd5dedad149a4cff700fe37507367de768714cbdf3b34698c5420819c765c.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구.

수치 원문 자료 부재: 비용 배율, 점유, 속도, 쿨다운. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 지속시간.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 전방으로 도약하고 지면을 강타하여 충격파를 내보냅니다. 충격파는 혼미한 적에게 무너진 태세를 적용하여, 해당 적에 대한 명중이 추가 피해를 주게 합니다.
  근거: `block[9]`, `secDescrText`
- **뜀틀 충격** — 총 공격 시간 +1초
  근거: `block[11]`, `explicitMod`
- **뜀틀 충격** — 혼미 축적 유발 불가 혼미 유발 불가
  근거: `block[12]`, `explicitMod`
- **뜀틀 충격** — 충격 반경 2.4미터
  근거: `block[13]`, `explicitMod`
- **혼미 상대** — 혼미한 적에게 명중 시 무너진 태세 적용
  근거: `block[16]`, `explicitMod`
- **혼미 상대** — 무너진 태세가 60초 동안, 또는 혼미가 제거될 때까지 지속
  근거: `block[17]`, `explicitMod`
- **혼미 상대** — 영향을 받은 적이 10회 명중된 후 무너진 태세가 제거됨
  근거: `block[18]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 5
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 마나 (12—83)
  근거: `block[5]`, `property`
- **기본 / Main** — 공격 피해: 기본 수치의 (160—422)%
  근거: `block[6]`, `property`
- **혼미 상대** — 공격 피해: (160—100)%
  근거: `block[15]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—86) 민첩, (4—86) 지능
  근거: `block[7]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구
- **기본 / Main** — 요구 사항: 육척봉
  근거: `block[8]`, `requirements`
  요구사항 종류: 무기 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **혼미 상대** — 영향을 받은 적이 +(0—2)회 명중된 후 무너진 태세가 제거됨
  근거: `block[19]`, `qualityMod`

### Gemling 추가 Quality

- **혼미 상대** — 강력 기절 상태의 적에게 주는 피해 (0—50)% 증폭
  근거: `block[20]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 공격
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 근접, 강타, 물리, 지속시간, 이동 전용, 청산
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **혼미 상대** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[21]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 뜀틀 충격
  근거: `block[0]`, `itemName`
- **뜀틀 충격** — 뜀틀 충격
  근거: `block[10]`, `TextGem TitleBar`
- **혼미 상대** — 혼미 상대
  근거: `block[14]`, `TextGem TitleBar`
