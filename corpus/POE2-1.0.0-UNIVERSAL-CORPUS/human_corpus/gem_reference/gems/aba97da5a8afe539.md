# 원시 하사품 / Primal Bounty

분류: Active Skill, Trigger 관련 (snapshot 태그) · slug: `primal_bounty`

태그(출처 행 표시): 버프 [Buff], 발동 [Trigger]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:300` (Active Skill) → `220e9797680c5c38d1f01a2612bc8e498a04cb45606b13765e1862a3bac355ce:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/300` · [페이지](https://poe2db.tw/kr/Primal_Bounty)

## 팝업 220e9797680c · ko

전체 변형 ID: `220e9797680c5c38d1f01a2612bc8e498a04cb45606b13765e1862a3bac355ce:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/e61a66122a02b5e5f73d61b6d2fb1095724a33881bff3a29ffe9ad5f139a8087) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/e61a66122a02b5e5f73d61b6d2fb1095724a33881bff3a29ffe9ad5f139a8087.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 요구 레벨, 속도.

수치 원문 자료 부재: 피해, 비용 배율, 점유, 속성 요구, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 비용.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

원문에 속성 요구 표기 없음. 게임상 힘·민첩·지능 요구치가 0이라는 뜻은 아닙니다.

### 효과·적용 조건

- **기본 / Main** — 다음으로 사용하는 투사체 스킬이 강화되어, 추가 투사체를 생성하고 더 빨리 날아갑니다.
  근거: `block[5]`, `secDescrText`
- **기본 / Main** — 강화된 스킬이 투사체 2개 추가 발사 강화된 스킬의 투사체 속도 (30—68)% 증가
  근거: `block[6]`, `explicitMod`
- **기본 / Main** — 회피 구르기 시 원시 올빼미 깃털을 소모하여 이 스킬 발동
  근거: `block[7]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 레벨: (1—20)
  근거: `block[3]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90)
  근거: `block[4]`, `requirements`
  요구사항 종류: 레벨 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **기본 / Main** — 강화된 스킬의 투사체 속도 (0—30)% 증가
  근거: `block[8]`, `qualityMod`

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 버프
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 발동
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **기본 / Main** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[9]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 원시 하사품
  근거: `block[0]`, `itemName`
