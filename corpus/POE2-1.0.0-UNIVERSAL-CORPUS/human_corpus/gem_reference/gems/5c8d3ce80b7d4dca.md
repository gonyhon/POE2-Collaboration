# 으스스한 기둥 / Grim Pillars

분류: Active Skill · slug: `grim_pillars`

태그(출처 행 표시): 주문 [Spell], 효과 범위 [AoESkill], 냉기 [Cold], 지속시간 [DurationSkill], 폭발 [Nova]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:257` (Active Skill) → `09008b5d199ce288e204db69d2c33d9b5045ad02ab4a2d84d5a60cce0baa9bbe:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/257` · [페이지](https://poe2db.tw/kr/Grim_Pillars)

## 팝업 09008b5d199c · ko

전체 변형 ID: `09008b5d199ce288e204db69d2c33d9b5045ad02ab4a2d84d5a60cce0baa9bbe:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/e54597ca1ce39490cd62c631eafc453cb2969f5876fd9203ad63a4e66884c7be) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/e54597ca1ce39490cd62c631eafc453cb2969f5876fd9203ad63a4e66884c7be.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속도, 지속시간.

수치 원문 자료 부재: 비용 배율, 점유, 속성 요구, 쿨다운. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

원문에 속성 요구 표기 없음. 게임상 힘·민첩·지능 요구치가 0이라는 뜻은 아닙니다.

### 효과·적용 조건

- **기본 / Main** — 룬 수호를 소모하여, 주변의 바닥에서 피해를 주는 얼음 결정 창이 분출되게 합니다. 이 창을 파괴하면 냉기 피해의 폭발이 일어납니다.
  근거: `block[8]`, `secDescrText`
- **기둥** — (3—99)~(5—149) 냉기 피해
  근거: `block[10]`, `explicitMod`
- **기둥** — 플레이어가 아닌 다른 개체에 의해 0.5초 내에 파괴되면 피해 80% 감폭
  근거: `block[11]`, `explicitMod`
- **기둥** — 생성 반경 4미터
  근거: `block[12]`, `explicitMod`
- **기둥** — 으스스한 기둥 8개 생성
  근거: `block[13]`, `explicitMod`
- **기둥** — 분출 반경 1.2미터
  근거: `block[14]`, `explicitMod`
- **기둥** — 으스스한 기둥 지속시간 10초
  근거: `block[15]`, `explicitMod`
- **기둥** — 으스스한 기둥의 생명력 최대치 (27—9536)
  근거: `block[16]`, `explicitMod`
- **기둥** — 으스스한 기둥 20개로 제한
  근거: `block[17]`, `explicitMod`
- **폭파** — (5—159)~(7—239) 냉기 피해
  근거: `block[21]`, `explicitMod`
- **폭파** — 동결 축적 50% 증폭
  근거: `block[22]`, `explicitMod`
- **폭파** — 플레이어가 아닌 다른 개체에 의해 0.5초 내에 파괴되면 피해 80% 감폭
  근거: `block[23]`, `explicitMod`
- **폭파** — 폭발 반경 2미터
  근거: `block[24]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 레벨: (1—20)
  근거: `block[3]`, `property`
- **기본 / Main** — 소모: 수호 (15—81)
  근거: `block[4]`, `property`
- **기본 / Main** — 시전 속도: 0.70 초
  근거: `block[5]`, `property`
- **기본 / Main** — 치명타 명중 확률: 12.00%
  근거: `block[6]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90)
  근거: `block[7]`, `requirements`
  요구사항 종류: 레벨 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **기둥** — 생성되는 으스스한 기둥 +(0—2)개
  근거: `block[18]`, `qualityMod`

### Gemling 추가 Quality

- **기둥** — 분출 반경 +(0—0.4)미터
  근거: `block[19]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 주문
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 냉기, 지속시간, 폭발
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **폭파** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[25]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 으스스한 기둥
  근거: `block[0]`, `itemName`
- **기둥** — 기둥
  근거: `block[9]`, `TextGem TitleBar`
- **폭파** — 폭파
  근거: `block[20]`, `TextGem TitleBar`
