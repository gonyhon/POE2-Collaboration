# 타쇄하는 공포 / Crushing Fear

분류: Active Skill · slug: `crushing_fear`

태그(출처 행 표시): 공격 [Attack], 효과 범위 [AoESkill], 근접 [Melee], 타격 [Strike], 물리 [Physical], 카오스 [Chaos]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:247` (Active Skill) → `925764600a7f0a2afef4095790264660aa08b9e7fb4a3d2098727cbe432b3121:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/247` · [페이지](https://poe2db.tw/kr/Crushing_Fear)

## 팝업 925764600a7f · ko

전체 변형 ID: `925764600a7f0a2afef4095790264660aa08b9e7fb4a3d2098727cbe432b3121:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/6659533101a7a9e2df24f9b39c1947ef4bc0b35916080c2cd6ff3e88e93b4960) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/6659533101a7a9e2df24f9b39c1947ef4bc0b35916080c2cd6ff3e88e93b4960.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속도.

수치 원문 자료 부재: 비용 배율, 점유, 속성 요구, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

원문에 속성 요구 표기 없음. 게임상 힘·민첩·지능 요구치가 0이라는 뜻은 아닙니다.

### 효과·적용 조건

- **기본 / Main** — 적에게 질주하여 타격하고, 적의 생명력이 낮을 경우 마무리 타격을 가합니다. 이 타격으로 적이 죽으면, 적에게서 최후의 공포를 끌어내고 적을 타쇄하여 충격파를 생성합니다. 주변에서 마무리 타격을 가할 수 있는 적들은 강조 표시됩니다.
  근거: `block[9]`, `secDescrText`
- **타격** — 물리 피해의 50%를 카오스 피해로 전환
  근거: `block[11]`, `explicitMod`
- **타격** — 마무리 타격
  근거: `block[12]`, `explicitMod`
- **타격** — 회피 불가
  근거: `block[13]`, `explicitMod`
- **충격파** — 물리 피해의 80%를 카오스 피해로 전환
  근거: `block[17]`, `explicitMod`
- **충격파** — 마무리 타격
  근거: `block[18]`, `explicitMod`
- **충격파** — 회피 불가
  근거: `block[19]`, `explicitMod`
- **충격파** — 처치한 대상의 위세 1당 효과 범위 5% 증폭
  근거: `block[20]`, `explicitMod`
- **충격파** — 처치한 대상의 위세 1당 피해 10% 증폭
  근거: `block[21]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 레벨: (1—20)
  근거: `block[3]`, `property`
- **기본 / Main** — 소모: 마나 (6—42)
  근거: `block[4]`, `property`
- **기본 / Main** — 공격 속도: 기본 수치의 75%
  근거: `block[5]`, `property`
- **기본 / Main** — 공격 피해: 기본 수치의 (110—343)%
  근거: `block[6]`, `property`
- **충격파** — 공격 피해: (400—1449)%
  근거: `block[16]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90)
  근거: `block[7]`, `requirements`
  요구사항 종류: 레벨 요구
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

- **타격** — 효과 범위 (0—10)% 증폭
  근거: `block[14]`, `qualityMod`

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 공격
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 근접, 타격, 물리, 카오스
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **충격파** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[22]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 타쇄하는 공포
  근거: `block[0]`, `itemName`
- **타격** — 타격
  근거: `block[10]`, `TextGem TitleBar`
- **충격파** — 충격파
  근거: `block[15]`, `TextGem TitleBar`
