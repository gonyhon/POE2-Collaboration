# 치명적인 중독 II / Deadly Poison II

분류: Support · slug: `deadly_poison_ii`

태그(출처 행 표시): 보조 [SupportGem], 카오스 [Chaos]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `support_gems:308` (Support) → `d063fbac3fb64e4a92a9f90f58d45cf0b5f7a68928cc688be1412d445e9aa150:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_support_gems.json) `/308` · [페이지](https://poe2db.tw/kr/Deadly_Poison_II)

## 팝업 d063fbac3fb6 · ko

전체 변형 ID: `d063fbac3fb64e4a92a9f90f58d45cf0b5f7a68928cc688be1412d445e9aa150:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/7b5bc99d0ce10937eb87b6424c869fbbb0f5adcc85a5fc06d93a24daa5f91556) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/7b5bc99d0ce10937eb87b6424c869fbbb0f5adcc85a5fc06d93a24daa5f91556.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 속성 요구.

수치 원문 자료 부재: 비용, 비용 배율, 점유, 요구 레벨, 속도, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 적을 명중하는 모든 스킬에 적용됩니다. 보조 대상 스킬이 주는 피해는 줄어들지만 효력이 더 큰 중독을 유발합니다.
  근거: `block[6]`, `secDescrText`
- **기본 / Main** — 보조 대상 스킬이 주는 명중 피해 30% 감폭
  근거: `block[7]`, `explicitMod`
- **기본 / Main** — 보조 대상 스킬로 유발하는 중독의 강도 100% 증폭
  근거: `block[8]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 유형: 치명적인 중독
  근거: `block[3]`, `property`
- **기본 / Main** — 등급: 4
  근거: `block[4]`, `property`

### 요구사항

- **기본 / Main** — 보조 요구사항: +5 민첩
  근거: `block[5]`, `requirements`
  요구사항 종류: 속성 요구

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
- **기본 / Main** — 카오스
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 이름·제목·배경 원문

- **기본 / Main** — 치명적인 중독 II
  근거: `block[0]`, `itemName`
