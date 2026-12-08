# 나비라의 우물 / Navira's Well

분류: Active Skill · slug: `naviras_well`

태그(출처 행 표시): 명령 [Command], 지속시간 [DurationSkill]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:209` (Active Skill) → `b09e95c159b05bce3cc175235e4ec07373aa0e7553901e0413fd4a988ab92847:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/209` · [페이지](https://poe2db.tw/kr/Naviras_Well)

## 팝업 b09e95c159b0 · ko

전체 변형 ID: `b09e95c159b05bce3cc175235e4ec07373aa0e7553901e0413fd4a988ab92847:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/3df51b6756c1a6475c05579b8aed318281795cceb6e78997f5857841b7ddcbab) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/3df51b6756c1a6475c05579b8aed318281795cceb6e78997f5857841b7ddcbab.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 비용, 요구 레벨, 속도, 쿨다운, 지속시간.

수치 원문 자료 부재: 피해, 비용 배율, 점유, 속성 요구. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

원문에 속성 요구 표기 없음. 게임상 힘·민첩·지능 요구치가 0이라는 뜻은 아닙니다.

### 효과·적용 조건

- **나비라의 우물** — 나비라에게 명령하여 에너지 보호막을 강화합니다. 에너지 보호막 재충전이 즉시 시작되고 일정 시간 동안 에너지 보호막 재충전 속도가 증가합니다.
  근거: `block[11]`, `secDescrText`
- **나비라의 우물** — 버프 지속시간 6초
  근거: `block[12]`, `explicitMod`
- **나비라의 우물** — 버프 시 에너지 보호막 재충전 속도 (10—109)% 증가
  근거: `block[13]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 레벨: (1—20)
  근거: `block[3]`, `property`
- **기본 / Main** — 소모: 마나 (6—63)
  근거: `block[4]`, `property`
- **나비라의 우물** — 레벨: (1—2)
  근거: `block[8]`, `hybridProperty`
- **나비라의 우물** — 재사용 대기시간: 12.00 초
  근거: `block[9]`, `hybridProperty`
- **나비라의 우물** — 시전 속도: 2.10 초
  근거: `block[10]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90)
  근거: `block[5]`, `requirements`
  요구사항 종류: 레벨 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **나비라의 우물** — 버프 시 에너지 보호막 재충전 속도 (0—20)% 증가
  근거: `block[14]`, `qualityMod`

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 명령
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 지속시간
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **나비라의 우물** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[15]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 나비라의 우물
  근거: `block[0]`, `itemName`
- **숨겨짐** — 숨겨짐
  근거: `block[6]`, `TextGem TitleBar`
- **나비라의 우물** — 나비라의 우물
  근거: `block[7]`, `TextGem TitleBar`
