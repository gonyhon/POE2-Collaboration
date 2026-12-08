# 화염 숨결 / Flame Breath

분류: Active Skill · slug: `flame_breath`

태그(출처 행 표시): 공격 [Attack], 형태 변환 [Shapeshift], 와이번 [Wyvern], 효과 범위 [AoESkill], 지속형 [Sustained], 화염 [Fire], 지속시간 [DurationSkill], 집중 유지 [Channelling], 기폭 장치 [Detonator]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:420` (Active Skill) → `9263cddfe20979168afceac4007497568369f64d7f29f0d4abb221932bf2bc64:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/420` · [페이지](https://poe2db.tw/kr/Flame_Breath)

## 팝업 9263cddfe209 · ko

전체 변형 ID: `9263cddfe20979168afceac4007497568369f64d7f29f0d4abb221932bf2bc64:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/0ba16c98e7cf26aaf147dacea7de679898698a4c9940e3de6f8dd2c9ebe21586) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/0ba16c98e7cf26aaf147dacea7de679898698a4c9940e3de6f8dd2c9ebe21586.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 속도, 쿨다운.

수치 원문 자료 부재: 비용 배율, 점유. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 지속시간.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 와이번으로 형태 변환하고 하늘로 날아오르면서 불길을 분출하여 적들을 불태웁니다. 집중 유지는 잠시 후에 끝나지만 격노를 소모하여 연장할 수 있습니다. 가능하면 권능 충전을 소모하고 스킬을 강화하여, 추가 번개 피해를 획득하고 격노를 더 천천히 소진합니다.
  근거: `block[11]`, `secDescrText`
- **기본 / Main** — 물리 피해의 100%를 화염 피해로 전환
  근거: `block[12]`, `explicitMod`
- **기본 / Main** — 이 스킬을 한 번 사용해서 발동하는 점화가 복합됨
  근거: `block[13]`, `explicitMod`
- **기본 / Main** — 유발하는 인화성 강도 200% 증폭
  근거: `block[14]`, `explicitMod`
- **기본 / Main** — 점화 강도 60% 감폭
  근거: `block[15]`, `explicitMod`
- **기본 / Main** — 집중 유지하는 처음 4초 동안 격노 소모 무시
  근거: `block[16]`, `explicitMod`
- **기본 / Main** — 이 스킬을 사용하는 동안 격노 획득 불가
  근거: `block[17]`, `explicitMod`
- **기본 / Main** — 제물 반경 2미터
  근거: `block[18]`, `explicitMod`
- **기본 / Main** — 강화된 화염 숨결이 피해의 50%를 번개 피해로 획득
  근거: `block[19]`, `explicitMod`
- **기본 / Main** — 강화된 화염 숨결의 초당 격노 소모 50% 감폭
  근거: `block[20]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 13
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 마나 (23—157) 1초당 격노 6
  근거: `block[5]`, `property`
- **기본 / Main** — 재사용 대기시간: 10.00 초
  근거: `block[6]`, `property`
- **기본 / Main** — 공격 속도: 기본 수치의 800%
  근거: `block[7]`, `property`
- **기본 / Main** — 공격 피해: 기본 수치의 (30—109)%
  근거: `block[8]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—86) 힘, (4—86) 지능
  근거: `block[9]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구
- **기본 / Main** — 요구 사항: 부적
  근거: `block[10]`, `requirements`
  요구사항 종류: 무기 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **기본 / Main** — 격노 소모를 추가로 (0—1)초 동안 무시
  근거: `block[21]`, `qualityMod`

### Gemling 추가 Quality

- **기본 / Main** — 효과 범위 (0—20)% 증폭
  근거: `block[22]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 공격
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 형태 변환, 와이번, 효과 범위, 지속형, 화염, 지속시간, 집중 유지, 기폭 장치
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **기본 / Main** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[23]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 화염 숨결
  근거: `block[0]`, `itemName`
