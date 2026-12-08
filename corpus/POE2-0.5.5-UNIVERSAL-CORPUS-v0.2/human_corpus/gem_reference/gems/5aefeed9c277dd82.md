# 마술의 수호 / Sorcery Ward

분류: Active Skill · slug: `sorcery_ward`

태그(출처 행 표시): 주문 [Spell], 버프 [Buff], 유지형 [Persistent], 번개 [Lightning], 냉기 [Cold], 화염 [Fire]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:315` (Active Skill) → `785c2d8ea57900834aa285d9e0e74053a145c607eac662470bc0815a5dd156ab:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/315` · [페이지](https://poe2db.tw/kr/Sorcery_Ward)

## 팝업 785c2d8ea579 · ko

전체 변형 ID: `785c2d8ea57900834aa285d9e0e74053a145c607eac662470bc0815a5dd156ab:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/26bcb3485e5a289f4bc23bb304c2e1b591401f4322d530ddfaffc33db4c4abe4) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/26bcb3485e5a289f4bc23bb304c2e1b591401f4322d530ddfaffc33db4c4abe4.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 요구 레벨, 속도.

수치 원문 자료 부재: 비용, 비용 배율, 점유, 속성 요구, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

원문에 속성 요구 표기 없음. 게임상 힘·민첩·지능 요구치가 0이라는 뜻은 아닙니다.

### 효과·적용 조건

- **기본 / Main** — 따로 조작하지 않아도, 고갈될 때까지 플레이어에게 명중한 원소 피해를 대신 받아주는 보호 방벽을 칩니다. 방벽은 피해를 받지 않게 되거나 완전히 고갈되면 잠시 후 즉시 최대치로 충전됩니다.
  근거: `block[6]`, `secDescrText`
- **기본 / Main** — (6.1—8)초 후 버프 재충전
  근거: `block[7]`, `explicitMod`
- **기본 / Main** — 명중으로 받는 원소 피해가 생명력, 마나, 에너지 보호막보다 방어막에 먼저 적용 방어막이 플레이어의 방어도 및 회피의 30%와 동일한 원소 피해를 최대 32,000까지 받을 수 있음
  근거: `block[8]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 레벨: (1—20)
  근거: `block[3]`, `property`
- **기본 / Main** — 시전 속도: 1.00 초
  근거: `block[4]`, `property`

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

- **기본 / Main** — 방어막이 플레이어의 방어도 및 회피의 +(0—5)%와 동일한 원소 피해를 받을 수 있음
  근거: `block[9]`, `qualityMod`

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 주문
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 버프, 유지형, 번개, 냉기, 화염
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **기본 / Main** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[10]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 마술의 수호
  근거: `block[0]`, `itemName`
