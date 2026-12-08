# 얼어붙은 궤적 / Frozen Locus

분류: Active Skill · slug: `frozen_locus`

태그(출처 행 표시): 공격 [Attack], 효과 범위 [AoESkill], 근접 [Melee], 냉기 [Cold], 지속시간 [DurationSkill]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:345` (Active Skill) → `985ac6feb50d953e6c3a84fd2ccda770156af419b08fccff1cc7b0312569ff15:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/345` · [페이지](https://poe2db.tw/kr/Frozen_Locus)

## 팝업 985ac6feb50d · ko

전체 변형 ID: `985ac6feb50d953e6c3a84fd2ccda770156af419b08fccff1cc7b0312569ff15:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/04bd825507c95282390f3cd8b8fb664daa3fbc8d60ca7d286da6ed4c7b687db8) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/04bd825507c95282390f3cd8b8fb664daa3fbc8d60ca7d286da6ed4c7b687db8.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 속도, 지속시간.

수치 원문 자료 부재: 비용 배율, 점유, 쿨다운. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 뒤쪽으로 도약하며 지팡이로 지면을 깨트려 얼음 결정을 생성합니다. 결정은 플레이어와 적에게 피해를 받고, 결정이 파괴되면 얼음 폭발이 일어납니다. 이 스킬은 다른 스킬을 사용하는 동안 사용할 수 있습니다.
  근거: `block[9]`, `secDescrText`
- **수정** — 얼음 결정 1개로 제한
  근거: `block[11]`, `explicitMod`
- **수정** — 얼음 결정 지속시간 10초
  근거: `block[12]`, `explicitMod`
- **수정** — 얼음 결정의 최대 생명력 (27—9536)
  근거: `block[13]`, `explicitMod`
- **폭파** — 물리 피해의 100%를 냉기 피해로 전환
  근거: `block[16]`, `explicitMod`
- **폭파** — 동결 축적 50% 증폭
  근거: `block[17]`, `explicitMod`
- **폭파** — 폭발 반경 3.4미터
  근거: `block[18]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 1
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 마나 (12—81)
  근거: `block[5]`, `property`
- **기본 / Main** — 공격 속도: 기본 수치의 70%
  근거: `block[6]`, `property`
- **폭파** — 공격 피해: (150—612)%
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

- **폭파** — 유발하는 냉각의 강도 (0—20)% 증폭
  근거: `block[19]`, `qualityMod`

### Gemling 추가 Quality

- **폭파** — base number of frozen locus allowed [0,1]
  근거: `block[20]`, `secondaryQualityMod`
  추출 미지원: 미번역 내부 stat 표기입니다. 의미·수치를 추정하지 않습니다.

### 팝업 태그

- **기본 / Main** — 공격
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 근접, 냉기, 지속시간
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **폭파** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[21]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 얼어붙은 궤적
  근거: `block[0]`, `itemName`
- **수정** — 수정
  근거: `block[10]`, `TextGem TitleBar`
- **폭파** — 폭파
  근거: `block[14]`, `TextGem TitleBar`
