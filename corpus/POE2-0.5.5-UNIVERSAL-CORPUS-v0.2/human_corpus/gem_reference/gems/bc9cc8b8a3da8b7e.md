# 철의 수호 / Iron Ward

분류: Active Skill, Spirit · slug: `iron_ward`

태그(출처 행 표시): 버프 [Buff], 유지형 [Persistent], 효과 범위 [AoESkill], 물리 [Physical], 폭발 [Nova]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:8` (Active Skill) → `aeeb2aacf55a10fc2171433540c5505e97863bc45614adb3c7c9cfcc3adbffb0:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/8` · [페이지](https://poe2db.tw/kr/Iron_Ward)
- `spirit_gems:1` (Spirit) → `aeeb2aacf55a10fc2171433540c5505e97863bc45614adb3c7c9cfcc3adbffb0:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_spirit_gems.json) `/1` · [페이지](https://poe2db.tw/kr/Iron_Ward)

## 팝업 aeeb2aacf55a · ko

전체 변형 ID: `aeeb2aacf55a10fc2171433540c5505e97863bc45614adb3c7c9cfcc3adbffb0:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/55b0b6f5be270581cbf13ac6bd51de460e78189943279f0f56d29529f8cda0e0) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/55b0b6f5be270581cbf13ac6bd51de460e78189943279f0f56d29529f8cda0e0.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 점유, 요구 레벨, 속성 요구.

수치 원문 자료 부재: 비용 배율, 속도, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 활성화된 동안, 방어도 또는 기타 피해 감소 수단으로 방지되는 물리 피해의 일부를 저장합니다. 이 스킬을 사용하면 저장된 피해를 가시 폭발로 방출합니다.
  근거: `block[7]`, `secDescrText`
- **철의 수호** — 완화된 물리 피해의 (100—480)% 저장, 최대 (65—22886)
  근거: `block[9]`, `explicitMod`
- **철의 수호** — 기절 축적 200% 감폭
  근거: `block[12]`, `explicitMod`
- **철의 수호** — 폭발 반경 6미터
  근거: `block[13]`, `explicitMod`
- **철의 수호** — 저장된 피해가 효과 범위 최대 200% 증폭 효과 부여
  근거: `block[14]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 4
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 점유: 30 정신력
  근거: `block[5]`, `property`
- **철의 수호** — 소모: 마나 0
  근거: `block[11]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—157) 힘
  근거: `block[6]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **철의 수호** — 기절 축적 (0—50)% 감폭
  근거: `block[15]`, `qualityMod`

### Gemling 추가 Quality

- **철의 수호** — 주는 물리 피해 (0—20)% 증폭
  근거: `block[16]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 버프
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 유지형, 효과 범위, 물리, 폭발
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **철의 수호** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[17]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 철의 수호
  근거: `block[0]`, `itemName`
- **철의 수호** — 철의 수호
  근거: `block[8]`, `TextGem TitleBar`
- **철의 수호** — 철의 수호
  근거: `block[10]`, `TextGem TitleBar`
