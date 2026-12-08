# 뼈 공물 / Bone Offering

분류: Active Skill · slug: `bone_offering`

태그(출처 행 표시): 소환수 [Minion], 버프 [Buff], 효과 범위 [AoESkill], 물리 [Physical], 지속시간 [DurationSkill]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:180` (Active Skill) → `3be8095aa43c86acd3674ead9c96fbfdb4cfbe1db18a94ed20bfa7df72e22586:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/180` · [페이지](https://poe2db.tw/kr/Bone_Offering)

## 팝업 3be8095aa43c · ko

전체 변형 ID: `3be8095aa43c86acd3674ead9c96fbfdb4cfbe1db18a94ed20bfa7df72e22586:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/b26f404ba41bf66af12d51d3791d2a58f40b484d74bf9c6a28e608954fcc66f0) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/b26f404ba41bf66af12d51d3791d2a58f40b484d74bf9c6a28e608954fcc66f0.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 지속시간.

수치 원문 자료 부재: 비용 배율, 점유, 속도, 쿨다운. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 뼈 가시로 해골을 꿰뚫어 가시가 남아 있는 동안 소환수를 보호하여, 명중으로 받는 피해의 양을 감소시킵니다. 일정 기준을 초과하는 피해를 주는 명중을 받으면 해당 소환수의 방패가 그 명중의 모든 피해를 흡수한 후 폭발합니다. 뼈 가시 자체도 소환수로 간주되어 방패의 보호를 받습니다. 가시가 죽으면 다른 소환수의 방패도 사라집니다.
  근거: `block[7]`, `secDescrText`
- **기본 / Main** — 뼈 공물 가시 1개로 제한
  근거: `block[8]`, `explicitMod`
- **기본 / Main** — 가시 지속시간 8초
  근거: `block[9]`, `explicitMod`
- **기본 / Main** — 방패로 보호받는 상태에서 소환수가 명중으로 받는 피해 (15—25)% 감소
  근거: `block[10]`, `explicitMod`
- **기본 / Main** — 소환수의 최대 생명력의 25%를 초과하는 피해를 주는 첫 번째 명중 흡수
  근거: `block[11]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 11
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 마나 (25—110)
  근거: `block[5]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—157) 지능
  근거: `block[6]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **기본 / Main** — 보호된 소환수가 보호막을 상실한 후 1초 동안 받는 피해 (0—30)% 감폭
  근거: `block[12]`, `qualityMod`

### Gemling 추가 Quality

- **기본 / Main** — 스킬 효과 지속시간 (0—30)% 증폭
  근거: `block[13]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 소환수
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 버프, 효과 범위, 물리, 지속시간
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **기본 / Main** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[14]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 뼈 공물
  근거: `block[0]`, `itemName`
