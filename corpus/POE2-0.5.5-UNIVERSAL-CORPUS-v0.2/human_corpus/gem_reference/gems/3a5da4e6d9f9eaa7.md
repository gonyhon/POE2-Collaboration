# 북극성 II / Zenith II

분류: Support · slug: `zenith_ii`

태그(출처 행 표시): 보조 [SupportGem], 주문 [Spell]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `support_gems:491` (Support) → `d6e38768aa37474d28618dc9f1e36e0a29062949d577d8d032e00cd31dfedf55:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_support_gems.json) `/491` · [페이지](https://poe2db.tw/kr/Zenith_II)

## 팝업 d6e38768aa37 · ko

전체 변형 ID: `d6e38768aa37474d28618dc9f1e36e0a29062949d577d8d032e00cd31dfedf55:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/25ab34a1744d0c06d2a95bb7364c54f515d991cfa5f62b41aaccd300b27a303d) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/25ab34a1744d0c06d2a95bb7364c54f515d991cfa5f62b41aaccd300b27a303d.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 속성 요구.

수치 원문 자료 부재: 비용 배율, 점유, 요구 레벨, 속도, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 비용.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 주문 스킬에 적용됩니다. 보조 대상 스킬의 마나 비용 효율이 증가하고 마나가 최대 마나의 90% 위일 때 보조 대상 스킬이 더 많은 피해를 줍니다. 소환수가 사용하는 스킬은 변경하지 않습니다.
  근거: `block[6]`, `secDescrText`
- **기본 / Main** — 보조 대상 스킬의 마나 소모 효율 25% 증가
  근거: `block[7]`, `explicitMod`
- **기본 / Main** — 최대 마나의 90% 위일 때 보조 대상 주문으로 주는 피해 30% 증폭
  근거: `block[8]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 유형: 북극성
  근거: `block[3]`, `property`
- **기본 / Main** — 등급: 3
  근거: `block[4]`, `property`

### 요구사항

- **기본 / Main** — 보조 요구사항: +5 지능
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
- **기본 / Main** — 주문
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 이름·제목·배경 원문

- **기본 / Main** — 북극성 II
  근거: `block[0]`, `itemName`
