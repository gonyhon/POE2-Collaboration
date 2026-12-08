# 달의 공격 / Lunar Assault

분류: Active Skill · slug: `lunar_assault`

태그(출처 행 표시): 공격 [Attack], 형태 변환 [Shapeshift], 늑대인간 [Werewolf], 효과 범위 [AoESkill], 근접 [Melee], 타격 [Strike], 냉기 [Cold]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:349` (Active Skill) → `62ddb84fad83a0a705e632853fd7cb14e7a76f51564042bc6a72448d3fb29a0b:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/349` · [페이지](https://poe2db.tw/kr/Lunar_Assault)

## 팝업 62ddb84fad83 · ko

전체 변형 ID: `62ddb84fad83a0a705e632853fd7cb14e7a76f51564042bc6a72448d3fb29a0b:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/e22d8937b465e46199b3928c6945b4b63c610c240e0c4aa44e8158ee54dbfee6) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/e22d8937b465e46199b3928c6945b4b63c610c240e0c4aa44e8158ee54dbfee6.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 속도.

수치 원문 자료 부재: 비용 배율, 점유, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 늑대인간으로 형태 변환하고 발톱을 휘둘러 전방에 달빛과 얼음의 호를 초승달 모양으로 투사합니다.
  근거: `block[10]`, `secDescrText`
- **기본 / Main** — 물리 피해의 80%를 냉기 피해로 전환
  근거: `block[11]`, `explicitMod`
- **기본 / Main** — 유발하는 냉각의 강도 (240—506)% 증폭
  근거: `block[12]`, `explicitMod`
- **기본 / Main** — 동결 축적 (240—506)% 증폭
  근거: `block[13]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 1
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 마나 (6—46)
  근거: `block[5]`, `property`
- **기본 / Main** — 공격 속도: 기본 수치의 110%
  근거: `block[6]`, `property`
- **기본 / Main** — 공격 피해: 기본 수치의 (40—125)%
  근거: `block[7]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—86) 힘, (4—86) 지능
  근거: `block[8]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구
- **기본 / Main** — 요구 사항: 부적
  근거: `block[9]`, `requirements`
  요구사항 종류: 무기 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **기본 / Main** — 물리 피해의 (0—10)%를 냉기 피해로 획득
  근거: `block[14]`, `qualityMod`

### Gemling 추가 Quality

- **기본 / Main** — 냉기 저항 (0—20)% 관통
  근거: `block[15]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 공격
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 형태 변환, 늑대인간, 효과 범위, 근접, 타격, 냉기
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **기본 / Main** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[16]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 달의 공격
  근거: `block[0]`, `itemName`
