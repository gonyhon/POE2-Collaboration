검색: mace_strike · 1개 그룹 중 1개 표시

# 철퇴 타격 / Mace Strike

분류: Active Skill · slug: `mace_strike`

태그(출처 행 표시): 공격 [Attack], 효과 범위 [AoESkill], 근접 [Melee], 타격 [Strike]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:279` (Active Skill) → `58b42421e3dc3ae50c47976429af1ee42301e45c955f6c0b6dbadd43415c7bfe:0`, `a35f9da25eae432c8e0f7c5b54ff84cf788e62732efcee7a580f1036e2641444:0`, `b2a02f07180933215f88e9e3e7275d63ce7b876bc5f01f54ec6ba5a6374febf1:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/279` · [페이지](https://poe2db.tw/kr/Mace_Strike)
- `skill_gems:282` (Active Skill) → `58b42421e3dc3ae50c47976429af1ee42301e45c955f6c0b6dbadd43415c7bfe:0`, `a35f9da25eae432c8e0f7c5b54ff84cf788e62732efcee7a580f1036e2641444:0`, `b2a02f07180933215f88e9e3e7275d63ce7b876bc5f01f54ec6ba5a6374febf1:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/282` · [페이지](https://poe2db.tw/kr/Mace_Strike)
- `skill_gems:292` (Active Skill) → `58b42421e3dc3ae50c47976429af1ee42301e45c955f6c0b6dbadd43415c7bfe:0`, `a35f9da25eae432c8e0f7c5b54ff84cf788e62732efcee7a580f1036e2641444:0`, `b2a02f07180933215f88e9e3e7275d63ce7b876bc5f01f54ec6ba5a6374febf1:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/292` · [페이지](https://poe2db.tw/kr/Mace_Strike)

## 팝업 58b42421e3dc · ko

전체 변형 ID: `58b42421e3dc3ae50c47976429af1ee42301e45c955f6c0b6dbadd43415c7bfe:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/0004bb08eece117b42708fbcaf1e55d9f9907237b4828721843949920cb66616) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/0004bb08eece117b42708fbcaf1e55d9f9907237b4828721843949920cb66616.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속도.

수치 원문 자료 부재: 비용 배율, 점유, 속성 요구, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

원문에 속성 요구 표기 없음. 게임상 힘·민첩·지능 요구치가 0이라는 뜻은 아닙니다.

### 효과·적용 조건

- **기본 / Main** — 철퇴로 타격합니다.
  근거: `block[9]`, `secDescrText`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 레벨: (1—20)
  근거: `block[3]`, `property`
- **기본 / Main** — 소모: 마나 0
  근거: `block[4]`, `property`
- **기본 / Main** — 공격 피해: 기본 수치의 (100—312)%
  근거: `block[5]`, `property`
- **기본 / Main** — 투사체 속도: 32.6 metres per Second
  근거: `block[6]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90)
  근거: `block[7]`, `requirements`
  요구사항 종류: 레벨 요구
- **기본 / Main** — 요구 사항: 한손 철퇴
  근거: `block[8]`, `requirements`
  요구사항 종류: 무기 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 공격
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 근접, 타격
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **기본 / Main** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[10]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 철퇴 타격
  근거: `block[0]`, `itemName`

## 팝업 a35f9da25eae · ko

전체 변형 ID: `a35f9da25eae432c8e0f7c5b54ff84cf788e62732efcee7a580f1036e2641444:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/45f929f236db75bd0c1b487a4d6cbe18c60022d698c739a45ca8b195654ced33) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/45f929f236db75bd0c1b487a4d6cbe18c60022d698c739a45ca8b195654ced33.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속도.

수치 원문 자료 부재: 비용 배율, 점유, 속성 요구, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

원문에 속성 요구 표기 없음. 게임상 힘·민첩·지능 요구치가 0이라는 뜻은 아닙니다.

### 효과·적용 조건

- **기본 / Main** — 철퇴로 타격합니다.
  근거: `block[9]`, `secDescrText`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 레벨: (1—20)
  근거: `block[3]`, `property`
- **기본 / Main** — 소모: 마나 0
  근거: `block[4]`, `property`
- **기본 / Main** — 공격 피해: 기본 수치의 (100—312)%
  근거: `block[5]`, `property`
- **기본 / Main** — 투사체 속도: 32.6 metres per Second
  근거: `block[6]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90)
  근거: `block[7]`, `requirements`
  요구사항 종류: 레벨 요구
- **기본 / Main** — 요구 사항: 양손 철퇴
  근거: `block[8]`, `requirements`
  요구사항 종류: 무기 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 공격
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 근접, 타격
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **기본 / Main** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[10]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 철퇴 타격
  근거: `block[0]`, `itemName`

## 팝업 b2a02f071809 · ko

전체 변형 ID: `b2a02f07180933215f88e9e3e7275d63ce7b876bc5f01f54ec6ba5a6374febf1:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/14a5a7102e93981bfb329c7cfd59fb5063766e8bcfaee48f6e827525e8b58ade) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/14a5a7102e93981bfb329c7cfd59fb5063766e8bcfaee48f6e827525e8b58ade.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속도.

수치 원문 자료 부재: 비용 배율, 점유, 속성 요구, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

원문에 속성 요구 표기 없음. 게임상 힘·민첩·지능 요구치가 0이라는 뜻은 아닙니다.

### 효과·적용 조건

- **기본 / Main** — 철퇴들로 타격합니다.
  근거: `block[9]`, `secDescrText`
- **기본 / Main** — 쌍수 장착 시 두 무기 모두 30% 감폭한 공격 속도로 명중
  근거: `block[10]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 레벨: (1—20)
  근거: `block[3]`, `property`
- **기본 / Main** — 소모: 마나 0
  근거: `block[4]`, `property`
- **기본 / Main** — 공격 피해: 기본 수치의 (100—312)%
  근거: `block[5]`, `property`
- **기본 / Main** — 투사체 속도: 32.6 metres per Second
  근거: `block[6]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90)
  근거: `block[7]`, `requirements`
  요구사항 종류: 레벨 요구
- **기본 / Main** — 요구 사항: 한손 철퇴, 양손 철퇴
  근거: `block[8]`, `requirements`
  요구사항 종류: 무기 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 공격
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 근접, 타격
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **기본 / Main** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[11]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 철퇴 타격
  근거: `block[0]`, `itemName`
