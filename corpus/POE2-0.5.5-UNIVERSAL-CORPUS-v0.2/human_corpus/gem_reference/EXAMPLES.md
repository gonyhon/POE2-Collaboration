# 실제 젬 조회 예시

현재 snapshot 조회 결과. 모든 사례는 같은 검색/렌더링 코드를 사용합니다.

선정: **mace_strike** — 일반 무기 공격: 같은 이름의 복수 팝업

명령: `python scripts/search_corpus.py "mace_strike" --gems`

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

---

선정: **boneshatter** — 공격: 타격/충격파 조건과 두 Quality 분리

명령: `python scripts/search_corpus.py "boneshatter" --gems`

# 뼈 박살 / Boneshatter

분류: Active Skill · slug: `boneshatter`

태그(출처 행 표시): 공격 [Attack], 효과 범위 [AoESkill], 근접 [Melee], 타격 [Strike]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:0` (Active Skill) → `a23b7f64b13d70da4714a882ae93e3027618145a17498b1c9f9f9741bb1166e8:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/0` · [페이지](https://poe2db.tw/kr/Boneshatter)

## 팝업 a23b7f64b13d · ko

전체 변형 ID: `a23b7f64b13d70da4714a882ae93e3027618145a17498b1c9f9f9741bb1166e8:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/731aedce9429b94b8769df58c41932d146a57d0c1a3cc00d08fbad827642842a) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/731aedce9429b94b8769df58c41932d146a57d0c1a3cc00d08fbad827642842a.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 속도.

수치 원문 자료 부재: 비용 배율, 점유, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 근접 타격으로 적들을 공격합니다. 타격은 기절 준비 완료 상태의 적들에게 강력 기절을 유발합니다. 강력 기절을 유발하면 충격파를 생성하여 범위 내에 대량의 피해를 줍니다.
  근거: `block[10]`, `secDescrText`
- **최초 타격** — 근접 타격 범위 +0.2미터
  근거: `block[12]`, `explicitMod`
- **최초 타격** — 쌍수 장착 시 두 무기 모두 30% 감폭한 피해로 명중
  근거: `block[13]`, `explicitMod`
- **최초 타격** — 기절 축적을 유발하지 않음
  근거: `block[14]`, `explicitMod`
- **충격파** — 쌍수 장착 시 두 무기 모두 30% 감폭한 피해로 명중
  근거: `block[19]`, `explicitMod`
- **충격파** — 충격파 반경 2미터
  근거: `block[20]`, `explicitMod`
- **충격파** — 고유 적에게서 비롯되는 충격파의 명중 피해 50% 증폭
  근거: `block[21]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 1
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 마나 (9—60)
  근거: `block[5]`, `property`
- **기본 / Main** — 공격 속도: 기본 수치의 60%
  근거: `block[6]`, `property`
- **기본 / Main** — 공격 피해: 기본 수치의 (100—312)%
  근거: `block[7]`, `property`
- **충격파** — 공격 피해: (200—724)%
  근거: `block[18]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—157) 힘
  근거: `block[8]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구
- **기본 / Main** — 요구 사항: 한손 철퇴, 양손 철퇴
  근거: `block[9]`, `requirements`
  요구사항 종류: 무기 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **최초 타격** — 공격 속도 (0—20)% 증가
  근거: `block[15]`, `qualityMod`

### Gemling 추가 Quality

- **최초 타격** — 충격파 반경 (0—2)미터
  근거: `block[16]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 공격
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 근접, 타격
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **충격파** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[22]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 뼈 박살
  근거: `block[0]`, `itemName`
- **최초 타격** — 최초 타격
  근거: `block[11]`, `TextGem TitleBar`
- **충격파** — 충격파
  근거: `block[17]`, `TextGem TitleBar`

---

선정: **spark** — 주문: 같은 이름의 복수 변형 비교

명령: `python scripts/search_corpus.py "spark" --gems`

# 전기불꽃 / Spark

분류: Active Skill, Trigger 관련 (snapshot 태그) · slug: `spark`

태그(출처 행 표시): 주문 [Spell], 투사체 [Projectile], 발동 [Trigger], 번개 [Lightning], 냉기 [Cold], 지속시간 [DurationSkill], 반복 가능 [Repeat]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:128` (Active Skill) → `7911c291b19e1b505ae5b5c17577ed1b3014674c3561d292b4f6f9c8ea21c861:0`, `c079fd6cca86ce7b3400271db6070400f91a88e273492090ce97ac7b9b20eaf0:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/128` · [페이지](https://poe2db.tw/kr/Spark)
- `skill_gems:137` (Active Skill) → `7911c291b19e1b505ae5b5c17577ed1b3014674c3561d292b4f6f9c8ea21c861:0`, `c079fd6cca86ce7b3400271db6070400f91a88e273492090ce97ac7b9b20eaf0:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/137` · [페이지](https://poe2db.tw/kr/Spark)

## 팝업 7911c291b19e · ko

전체 변형 ID: `7911c291b19e1b505ae5b5c17577ed1b3014674c3561d292b4f6f9c8ea21c861:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/c7a14199353ca505fb7cb6e6e33ad8bc0bfdb5768f88fe22ab9cc1a7355bc273) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/c7a14199353ca505fb7cb6e6e33ad8bc0bfdb5768f88fe22ab9cc1a7355bc273.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 속도, 지속시간.

수치 원문 자료 부재: 비용 배율, 점유, 쿨다운. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 적에게 명중하거나 만료될 때까지 천방지축으로 움직이는 전기불꽃 분사 투사체를 날립니다. 냉기 주입을 소모하여 전기불꽃 여러 개를 나선형으로 발사할 수 있습니다. 가능하면 냉기 주입을 소모해서 원형으로 여러 개의 전기불꽃을 발사합니다.
  근거: `block[10]`, `secDescrText`
- **기본** — (1—11)~(10—216) 번개 피해
  근거: `block[12]`, `explicitMod`
- **기본** — 투사체 (4—9)개 발사
  근거: `block[13]`, `explicitMod`
- **기본** — 투사체 지속시간 2초
  근거: `block[14]`, `explicitMod`
- **기본** — 동시에 발사된 투사체가 동일한 대상에게 0.66초마다 최대 1번 명중 가능
  근거: `block[15]`, `explicitMod`
- **냉기 주입** — (7—207)~(11—310) 냉기 피해
  근거: `block[20]`, `explicitMod`
- **냉기 주입** — (1—13)~(10—245) 번개 피해
  근거: `block[21]`, `explicitMod`
- **냉기 주입** — 원형으로 투사체 (12—16)개 발사
  근거: `block[22]`, `explicitMod`
- **냉기 주입** — 투사체 지속시간 2초
  근거: `block[23]`, `explicitMod`
- **냉기 주입** — 시전 시간 +0.5초
  근거: `block[24]`, `explicitMod`
- **냉기 주입** — 동시에 발사된 투사체가 동일한 대상에게 0.66초마다 최대 1번 명중 가능
  근거: `block[25]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 1
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 마나 (5—56)
  근거: `block[5]`, `property`
- **기본 / Main** — 시전 속도: 0.70 초
  근거: `block[6]`, `property`
- **기본 / Main** — 치명타 명중 확률: 9.00%
  근거: `block[7]`, `property`
- **기본 / Main** — 투사체 속도: 10 metres per Second
  근거: `block[8]`, `property`
- **냉기 주입** — 치명타 명중 확률: 11.00%
  근거: `block[19]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—157) 지능
  근거: `block[9]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **기본** — 투사체 속도 (0—30)% 증가
  근거: `block[16]`, `qualityMod`

### Gemling 추가 Quality

- **기본** — 투사체 +(0—4)개 발사
  근거: `block[17]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 주문
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 투사체, 번개, 지속시간, 반복 가능
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **냉기 주입** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[26]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 전기불꽃
  근거: `block[0]`, `itemName`
- **기본** — 기본
  근거: `block[11]`, `TextGem TitleBar`
- **냉기 주입** — 냉기 주입
  근거: `block[18]`, `TextGem TitleBar`

## 팝업 c079fd6cca86 · ko

전체 변형 ID: `c079fd6cca86ce7b3400271db6070400f91a88e273492090ce97ac7b9b20eaf0:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/227e9e1300aaddc284ff3163597bcb5689bd261dd86b6f307a956a076236d2f1) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/227e9e1300aaddc284ff3163597bcb5689bd261dd86b6f307a956a076236d2f1.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 속도, 지속시간.

수치 원문 자료 부재: 비용 배율, 점유, 쿨다운. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 적에게 명중하거나 만료될 때까지 천방지축으로 움직이는 전기불꽃 분사 투사체를 날립니다. 냉기 주입을 소모하여 전기불꽃 여러 개를 나선형으로 발사할 수 있습니다. 가능하면 냉기 주입을 소모해서 원형으로 여러 개의 전기불꽃을 발사합니다.
  근거: `block[9]`, `secDescrText`
- **전기불꽃** — (1—11)~(10—216) 번개 피해
  근거: `block[11]`, `explicitMod`
- **전기불꽃** — 투사체 (4—9)개 발사
  근거: `block[12]`, `explicitMod`
- **전기불꽃** — 투사체 지속시간 2초
  근거: `block[13]`, `explicitMod`
- **전기불꽃** — 동시에 발사된 투사체가 동일한 대상에게 0.66초마다 최대 1번 명중 가능
  근거: `block[14]`, `explicitMod`
- **냉기 주입** — (7—207)~(11—310) 냉기 피해
  근거: `block[18]`, `explicitMod`
- **냉기 주입** — (1—13)~(10—245) 번개 피해
  근거: `block[19]`, `explicitMod`
- **냉기 주입** — 원형으로 투사체 (12—16)개 발사
  근거: `block[20]`, `explicitMod`
- **냉기 주입** — 투사체 지속시간 2초
  근거: `block[21]`, `explicitMod`
- **냉기 주입** — 시전 시간 +0.5초
  근거: `block[22]`, `explicitMod`
- **냉기 주입** — 동시에 발사된 투사체가 동일한 대상에게 0.66초마다 최대 1번 명중 가능
  근거: `block[23]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 레벨: (1—20)
  근거: `block[3]`, `property`
- **기본 / Main** — 소모: 마나 (5—56)
  근거: `block[4]`, `property`
- **기본 / Main** — 시전 속도: 0.70 초
  근거: `block[5]`, `property`
- **기본 / Main** — 치명타 명중 확률: 9.00%
  근거: `block[6]`, `property`
- **기본 / Main** — 투사체 속도: 10 metres per Second
  근거: `block[7]`, `property`
- **냉기 주입** — 치명타 명중 확률: 11.00%
  근거: `block[17]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—157) 지능
  근거: `block[8]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **전기불꽃** — 투사체 속도 (0—30)% 증가
  근거: `block[15]`, `qualityMod`

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 주문
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 투사체, 발동, 번개, 냉기, 지속시간, 반복 가능
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **냉기 주입** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[24]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 전기불꽃
  근거: `block[0]`, `itemName`
- **전기불꽃** — 전기불꽃
  근거: `block[10]`, `TextGem TitleBar`
- **냉기 주입** — 냉기 주입
  근거: `block[16]`, `TextGem TitleBar`

---

선정: **herald_of_ash** — Spirit: 점유와 복수 팝업

명령: `python scripts/search_corpus.py "herald_of_ash" --gems`

# 재의 전령 / Herald of Ash

분류: Active Skill, Spirit · slug: `herald_of_ash`

태그(출처 행 표시): 버프 [Buff], 유지형 [Persistent], 효과 범위 [AoESkill], 화염 [Fire], 지속시간 [DurationSkill], 전령 [Herald]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:7` (Active Skill) → `96c34a9abf92e9ba75ef4d3ea74113fb4ecd812c49c49268ef864d0ae49898d7:0`, `a398138d9c48bffcb138ea8dd1cb4abc3988b8ba3d293323f35bd278818240d6:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/7` · [페이지](https://poe2db.tw/kr/Herald_of_Ash)
- `skill_gems:327` (Active Skill) → `96c34a9abf92e9ba75ef4d3ea74113fb4ecd812c49c49268ef864d0ae49898d7:0`, `a398138d9c48bffcb138ea8dd1cb4abc3988b8ba3d293323f35bd278818240d6:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/327` · [페이지](https://poe2db.tw/kr/Herald_of_Ash)
- `spirit_gems:0` (Spirit) → `96c34a9abf92e9ba75ef4d3ea74113fb4ecd812c49c49268ef864d0ae49898d7:0`, `a398138d9c48bffcb138ea8dd1cb4abc3988b8ba3d293323f35bd278818240d6:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_spirit_gems.json) `/0` · [페이지](https://poe2db.tw/kr/Herald_of_Ash)

## 팝업 96c34a9abf92 · ko

전체 변형 ID: `96c34a9abf92e9ba75ef4d3ea74113fb4ecd812c49c49268ef864d0ae49898d7:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/0f4962ab24e50f6466ad4e41f2aa29397bb049024ef3233b1af8faeeaa132bb0) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/0f4962ab24e50f6466ad4e41f2aa29397bb049024ef3233b1af8faeeaa132bb0.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 요구 레벨, 지속시간.

수치 원문 자료 부재: 비용, 비용 배율, 점유, 속성 요구, 속도, 쿨다운. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

원문에 속성 요구 표기 없음. 게임상 힘·민첩·지능 요구치가 0이라는 뜻은 아닙니다.

### 효과·적용 조건

- **기본 / Main** — 활성화된 동안, 비-전령 공격으로 충분한 과잉살상 피해를 줘서 적을 처치하면 폭발을 일으켜 준 과잉살상 피해에 기반하여 주변의 적들을 점화시킵니다.
  근거: `block[6]`, `secDescrText`
- **버프** — 과잉살상 피해가 적의 최대 생명력의 20% 이상이면 주변 적들을 점화
  근거: `block[8]`, `explicitMod`
- **폭파** — 폭발 반경 1.2미터
  근거: `block[10]`, `explicitMod`
- **폭파** — 점화 지속시간 3초
  근거: `block[11]`, `explicitMod`
- **폭파** — 기본 점화 피해는 과잉살상 피해의 (16.67—23)%와 같음
  근거: `block[12]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 레벨: (1—20)
  근거: `block[3]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90)
  근거: `block[4]`, `requirements`
  요구사항 종류: 레벨 요구
- **기본 / Main** — 요구 사항: 모든 무도 무기
  근거: `block[5]`, `requirements`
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

- **기본 / Main** — 버프
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 유지형, 효과 범위, 화염, 지속시간, 전령
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **폭파** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[13]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 재의 전령
  근거: `block[0]`, `itemName`
- **버프** — 버프
  근거: `block[7]`, `TextGem TitleBar`
- **폭파** — 폭파
  근거: `block[9]`, `TextGem TitleBar`

## 팝업 a398138d9c48 · ko

전체 변형 ID: `a398138d9c48bffcb138ea8dd1cb4abc3988b8ba3d293323f35bd278818240d6:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/35d56ddb9130f1bb1116fedfc58c13956c094a9f01ba4fa96ef57e5a7ae7f7d5) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/35d56ddb9130f1bb1116fedfc58c13956c094a9f01ba4fa96ef57e5a7ae7f7d5.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 점유, 요구 레벨, 속성 요구, 지속시간.

수치 원문 자료 부재: 비용, 비용 배율, 속도, 쿨다운. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 활성화된 동안, 비-전령 공격으로 충분한 과잉살상 피해를 줘서 적을 처치하면 폭발을 일으켜 준 과잉살상 피해에 기반하여 주변의 적들을 점화시킵니다.
  근거: `block[8]`, `secDescrText`
- **버프** — 과잉살상 피해가 적의 최대 생명력의 20% 이상이면 주변 적들을 점화
  근거: `block[10]`, `explicitMod`
- **폭파** — 폭발 반경 1.2미터
  근거: `block[12]`, `explicitMod`
- **폭파** — 점화 지속시간 3초
  근거: `block[13]`, `explicitMod`
- **폭파** — 기본 점화 피해는 과잉살상 피해의 (16.67—23)%와 같음
  근거: `block[14]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 4
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 점유: 30 정신력
  근거: `block[5]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—157) 힘
  근거: `block[6]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구
- **기본 / Main** — 요구 사항: 모든 무도 무기
  근거: `block[7]`, `requirements`
  요구사항 종류: 무기 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **폭파** — 기본 점화 피해는 과잉살상 피해의 (0—5)%와 같음
  근거: `block[15]`, `qualityMod`

### Gemling 추가 Quality

- **폭파** — 버프 시 화염 피해 (0—20)% 증가
  근거: `block[16]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 버프
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 유지형, 효과 범위, 화염, 지속시간, 전령
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **폭파** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[17]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 재의 전령
  근거: `block[0]`, `itemName`
- **버프** — 버프
  근거: `block[9]`, `TextGem TitleBar`
- **폭파** — 폭파
  근거: `block[11]`, `TextGem TitleBar`

---

선정: **cast_on_critical** — Meta/Trigger: 발동 조건과 에너지

명령: `python scripts/search_corpus.py "cast_on_critical" --gems`

# 치명타 시 시전 / Cast on Critical

분류: Active Skill, Spirit, Meta (명시적 snapshot 태그), Trigger 관련 (snapshot 태그) · slug: `cast_on_critical`

태그(출처 행 표시): 버프 [Buff], 유지형 [Persistent], 발동 [Trigger], 메타 [Meta]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:192` (Active Skill) → `a5ff78e92a1e366ac1e2a81038950dd19933db5f7983dca33ba473d28fb1c17c:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/192` · [페이지](https://poe2db.tw/kr/Cast_on_Critical)
- `spirit_gems:29` (Spirit) → `a5ff78e92a1e366ac1e2a81038950dd19933db5f7983dca33ba473d28fb1c17c:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_spirit_gems.json) `/29` · [페이지](https://poe2db.tw/kr/Cast_on_Critical)

## 팝업 a5ff78e92a1e · ko

전체 변형 ID: `a5ff78e92a1e366ac1e2a81038950dd19933db5f7983dca33ba473d28fb1c17c:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/4bec23a80bcf57b2c27156b3cf0f4e7aba15d041c49f1a209de8553cae9b45f7) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/4bec23a80bcf57b2c27156b3cf0f4e7aba15d041c49f1a209de8553cae9b45f7.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 점유, 요구 레벨, 속성 요구, 속도.

수치 원문 자료 부재: 비용, 비용 배율, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 활성화된 동안 치명타 명중 시 에너지를 얻고, 에너지가 최대에 도달하면 장착된 주문을 발동합니다.
  근거: `block[7]`, `secDescrText`
- **치명타 시 시전** — 플레이어의 스킬이 치명타 명중한 적들의 위세 하나당 에너지 1 획득, 적에게 치명타 명중으로 준 상태 이상 한계치의 비율에 따라 조정됨
  근거: `block[9]`, `explicitMod`
- **치명타 시 시전** — 에너지 획득량 (0—57)% 증가
  근거: `block[10]`, `explicitMod`
- **치명타 시 시전** — 장착된 모든 주문을 발동하고 최대 에너지 도달 시 모든 에너지 상실
  근거: `block[11]`, `explicitMod`
- **보조** — 장착된 주문의 기본 시전 시간 0.1초당 최대 에너지 10 보유
  근거: `block[15]`, `explicitMod`
- **보조** — 장착된 스킬로 주는 피해 20% 감폭
  근거: `block[16]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 14
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 점유: 100 정신력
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

- **치명타 시 시전** — 점유 효율 (0—10)% 증가
  근거: `block[12]`, `qualityMod`

### Gemling 추가 Quality

- **치명타 시 시전** — 버프 시 치명타 명중 확률 (0—20)% 증가
  근거: `block[13]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 버프
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 유지형, 발동, 메타
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **보조** — 스킬 창에서 이 메타 젬의 홈에 스킬 젬을 하나 이상 삽입하십시오. 삽입한 스킬은 메타 젬의 효과에 통합됩니다.
  근거: `block[17]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 치명타 시 시전
  근거: `block[0]`, `itemName`
- **치명타 시 시전** — 치명타 시 시전
  근거: `block[8]`, `TextGem TitleBar`
- **보조** — 보조
  근거: `block[14]`, `TextGem TitleBar`

---

선정: **abiding_hex** — Support: 적용 대상/조건과 호환성 검증 상태

명령: `python scripts/search_corpus.py "abiding_hex" --gems`

# 변치 않는 사술 / Abiding Hex

분류: Support · slug: `abiding_hex`

태그(출처 행 표시): 보조 [SupportGem], 저주 [Curse]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `support_gems:409` (Support) → `5e79463c22732f1e6d24f1a60ed34f14f48d8fac86d3b1f7aa461d1840944d91:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_support_gems.json) `/409` · [페이지](https://poe2db.tw/kr/Abiding_Hex)

## 팝업 5e79463c2273 · ko

전체 변형 ID: `5e79463c22732f1e6d24f1a60ed34f14f48d8fac86d3b1f7aa461d1840944d91:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/e538fbee48f2dbc692c6706370b38091bc8ba8e289e7cea85f4fd1d3aae28451) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/e538fbee48f2dbc692c6706370b38091bc8ba8e289e7cea85f4fd1d3aae28451.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 속성 요구, 지속시간.

수치 원문 자료 부재: 피해, 비용 배율, 점유, 요구 레벨, 속도, 쿨다운. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 비용.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 직접 시전하는 저주 스킬에 적용됩니다. 보조 대상 스킬이 사용 시 권능 충전을 소모하여 상당한 저주 지속시간을 획득합니다. 권능 충전을 소모하는 스킬에는 적용되지 않습니다.
  근거: `block[6]`, `secDescrText`
- **기본 / Main** — 보조 대상 스킬 사용 시 권능 충전 소모 권능 충전 소모 시 보조 대상 스킬의 지속시간 80% 증폭
  근거: `block[7]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 유형: 변치 않는 사술
  근거: `block[3]`, `property`
- **기본 / Main** — 등급: 2
  근거: `block[4]`, `property`

### 요구사항

- **기본 / Main** — 보조 요구사항: +5 지능
  근거: `block[5]`, `requirements`
  요구사항 종류: 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

- **기본 / Main** — 스킬 창에서 스킬의 보조 젬 홈에 삽입해서 젬의 효과를 해당 스킬에 적용합니다. 한 스킬에 동일한 유형의 보조 젬을 동시에 여러 개 삽입할 수 없습니다.
  근거: `block[8]`, `default fst-italic`

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 보조
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 저주
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 이름·제목·배경 원문

- **기본 / Main** — 변치 않는 사술
  근거: `block[0]`, `itemName`

---

선정: **styrns_mountain** — Lineage: 한국어/영어 표현을 별도 보존

명령: `python scripts/search_corpus.py "styrns_mountain" --gems`

# 스티른의 산 / Styrn's Mountain

분류: Lineage, Support · slug: `styrns_mountain`

태그(출처 행 표시): 보조 [SupportGem], 혈통 [LineageSupports], 보조 [keyword 자료 없음], 혈통 [keyword 자료 없음]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `support_gems:549` (Support) → `88c71b7c4fb61fd66b8727b816862319a5b23a7176378d062bf59de175251488:0`, `8cb6595bb117d5a4a2ccfa3a0463c1489adcf7284bf8ef2971b958cb200494ef:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_support_gems.json) `/549` · [페이지](https://poe2db.tw/kr/Styrns_Mountain)
- `lineage_supports:68` (Lineage) → `88c71b7c4fb61fd66b8727b816862319a5b23a7176378d062bf59de175251488:0`, `8cb6595bb117d5a4a2ccfa3a0463c1489adcf7284bf8ef2971b958cb200494ef:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_lineage_supports.json) `/68` · [페이지](https://poe2db.tw/kr/Styrns_Mountain)

## 팝업 88c71b7c4fb6 · ko

전체 변형 ID: `88c71b7c4fb61fd66b8727b816862319a5b23a7176378d062bf59de175251488:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/4e2442ee4d35eb84664076b299260ff5fb441f94b424a8cb1cc917117327ca8c) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/4e2442ee4d35eb84664076b299260ff5fb441f94b424a8cb1cc917117327ca8c.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 요구 레벨.

수치 원문 자료 부재: 비용, 비용 배율, 점유, 속성 요구, 속도, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

원문에 속성 요구 표기 없음. 게임상 힘·민첩·지능 요구치가 0이라는 뜻은 아닙니다.

### 효과·적용 조건

- **기본 / Main** — 방패를 올리는 스킬에 적용되어, 막아낼 시 다른 근접 스킬이 주는 피해를 증폭시킵니다.
  근거: `block[5]`, `secDescrText`
- **기본 / Main** — 최근 4초 이내 보조 대상 스킬을 사용하는 동안 막아낸 경우 방패를 올리지 않는 근접 스킬로 주는 피해 20% 증폭
  근거: `block[6]`, `explicitMod`
- **기본 / Main** — 보조 대상 스킬을 사용하는 동안 강력 기절의 기절 한계치 50% 증폭
  근거: `block[7]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 유형: 스티른의 산
  근거: `block[3]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 65
  근거: `block[4]`, `requirements`
  요구사항 종류: 레벨 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

- **기본 / Main** — 스킬 창에서 스킬의 보조 젬 홈에 삽입해서 젬의 효과를 해당 스킬에 적용합니다. 한 스킬에 동일한 유형의 보조 젬을 동시에 여러 개 삽입할 수 없습니다.
  근거: `block[9]`, `default fst-italic`

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 보조
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 혈통
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 이름·제목·배경 원문

- **기본 / Main** — 스티른의 산
  근거: `block[0]`, `itemName`
- **기본 / Main** — 룬 아버지들에 대한 맹세에 묶인 불굴의 스티른은 캐디건 1세에게 무릎 꿇기를 거부했다. 그의 반항은 훗날 더 거센 저항의 씨앗이 되었다.
  근거: `block[8]`, `FlavourText`

## 팝업 8cb6595bb117 · en

전체 변형 ID: `8cb6595bb117d5a4a2ccfa3a0463c1489adcf7284bf8ef2971b958cb200494ef:0`

[출처 URL](https://cdn.poe2db.tw/cache2/us/Poe_Data_GemEffects_hover/34b951f44f92d9014322095e00240c9454284a19152decc236e3a9cf8952a20d) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/34b951f44f92d9014322095e00240c9454284a19152decc236e3a9cf8952a20d.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 요구 레벨.

수치 원문 자료 부재: 비용, 비용 배율, 점유, 속성 요구, 속도, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

원문에 속성 요구 표기 없음. 게임상 힘·민첩·지능 요구치가 0이라는 뜻은 아닙니다.

### 효과·적용 조건

- **기본 / Main** — Supports Skills that Raise your Shield causing your other melee skills to deal more damage if you block.
  근거: `block[5]`, `secDescrText`
- **기본 / Main** — Melee Skills that don't raise a Shield deal 20% more Damage if you've Blocked while using Supported Skills Recently
  근거: `block[6]`, `explicitMod`
- **기본 / Main** — 50% more Stun Threshold for Heavy Stuns while using Supported Skills
  근거: `block[7]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — Category: Styrn's Mountain
  근거: `block[3]`, `property`

### 요구사항

- **기본 / Main** — Requires: Level 65
  근거: `block[4]`, `requirements`
  요구사항 종류: 레벨 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

- **기본 / Main** — Place into a Skill's Support Gem socket in the Skills Panel to apply its effects to that Skill. You cannot have multiple Support Gems of the same Category socketed within one Skill.
  근거: `block[9]`, `default fst-italic`

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — Support
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — Lineage
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 이름·제목·배경 원문

- **기본 / Main** — Styrn's Mountain
  근거: `block[0]`, `itemName`
- **기본 / Main** — Bound by his oath to the Runefathers, Styrn the Indomitable refused to bow to Cadigan the First. His resistance laid the seeds for future defiance.
  근거: `block[8]`, `FlavourText`

---

선정: **skeletal_sniper** — 공유 hover: 두 출처 행, 명령/충격/구름/폭파 하위 효과

명령: `python scripts/search_corpus.py "skeletal_sniper" --gems`

# 해골 저격수 / Skeletal Sniper

분류: Active Skill · slug: `skeletal_sniper`

태그(출처 행 표시): 소환수 [Minion], 유지형 [Persistent], 물리 [Physical], 화염 [Fire], 카오스 [Chaos]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:120` (Active Skill) → `4fb0bed782c7a37615d168742538cd27113114c7578f794bd0a0df03af07d95a:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/120` · [페이지](https://poe2db.tw/kr/Skeletal_Sniper)
- `skill_gems:136` (Active Skill) → `4fb0bed782c7a37615d168742538cd27113114c7578f794bd0a0df03af07d95a:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/136` · [페이지](https://poe2db.tw/kr/Skeletal_Sniper)

## 팝업 4fb0bed782c7 · ko

전체 변형 ID: `4fb0bed782c7a37615d168742538cd27113114c7578f794bd0a0df03af07d95a:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/0e08df02772d7fba2f3776cfd6efe71390e6d489dea22fd0ad2878fb2147efff) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/0e08df02772d7fba2f3776cfd6efe71390e6d489dea22fd0ad2878fb2147efff.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 점유, 요구 레벨, 속성 요구, 속도, 쿨다운, 지속시간.

수치 원문 자료 부재: 비용 배율. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 활성화 시 부활 능력이 있는 원거리 해골 저격수를 소환합니다. 명령을 내리면 가스 화살을 발사합니다.
  근거: `block[6]`, `secDescrText`
- **충격** — 위에서 화살을 비처럼 쏟아부어 떨어진 지점에 가연성 독성 가스 구름을 생성합니다. 구름에 기폭 장치 스킬이 명중하거나 점화 상태의 적이 접촉하면 화염 폭발이 일어납니다.
  근거: `block[16]`, `secDescrText`
- **충격** — 충격 반경 1.4미터
  근거: `block[17]`, `explicitMod`
- **중독 구름** — 명중하지 않지만, 명중한 것처럼 적들을 중독
  근거: `block[20]`, `explicitMod`
- **중독 구름** — 1초마다 반경 20% 증폭, 최대 80% 증폭
  근거: `block[21]`, `explicitMod`
- **중독 구름** — 구름 반경 1.4미터
  근거: `block[22]`, `explicitMod`
- **중독 구름** — 구름 지속시간 8초
  근거: `block[23]`, `explicitMod`
- **폭파** — 물리 피해의 100%를 화염 피해로 전환
  근거: `block[25]`, `explicitMod`
- **폭파** — 충격 반경 1.4미터
  근거: `block[26]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 레벨: (1—20)
  근거: `block[3]`, `property`
- **기본 / Main** — 점유: (90—30) 정신력
  근거: `block[4]`, `property`
- **명령** — 소모: 마나 (8—85)
  근거: `block[10]`, `hybridProperty`
- **충격** — 재사용 대기시간: 6.00 초
  근거: `block[12]`, `hybridProperty`
- **충격** — 공격 속도: 기본 수치의 120%
  근거: `block[13]`, `hybridProperty`
- **충격** — 공격 피해: 기본 수치의 80%
  근거: `block[14]`, `hybridProperty`
- **충격** — 투사체 속도: 7.5 metres per Second
  근거: `block[15]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—157) 지능
  근거: `block[5]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **소환수 정보** — 소환수가 주는 피해 (0—20)% 증폭
  근거: `block[8]`, `qualityMod`

### Gemling 추가 Quality

- **충격** — 주는 화염 피해 (0—50)% 증폭
  근거: `block[18]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 소환수
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 유지형, 물리, 화염, 카오스
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **폭파** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[27]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 해골 저격수
  근거: `block[0]`, `itemName`
- **소환수 정보** — 소환수 정보
  근거: `block[7]`, `TextGem TitleBar`
- **명령** — 명령
  근거: `block[9]`, `TextGem TitleBar`
- **충격** — 충격
  근거: `block[11]`, `TextGem TitleBar`
- **중독 구름** — 중독 구름
  근거: `block[19]`, `TextGem TitleBar`
- **폭파** — 폭파
  근거: `block[24]`, `TextGem TitleBar`

---
