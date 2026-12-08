# 뇌진탕 룬 / Concussive Runes

분류: Support, Trigger 관련 (snapshot 태그) · slug: `concussive_runes`

태그(출처 행 표시): 보조 [SupportGem], 공격 [Attack], 효과 범위 [AoESkill], 근접 [Melee], 강타 [Slam], 발동 [Trigger]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `support_gems:533` (Support) → `b5e6c28f3c291d8bb2cb86294871811e901ac8d1e37d095645133666e2f135a5:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_support_gems.json) `/533` · [페이지](https://poe2db.tw/kr/Concussive_Runes)

## 팝업 b5e6c28f3c29 · ko

전체 변형 ID: `b5e6c28f3c291d8bb2cb86294871811e901ac8d1e37d095645133666e2f135a5:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/3b99f32dbb9454d4bdf75bf2302bb5fad7c38e731bb37f5c70c9118138a7b5c0) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/3b99f32dbb9454d4bdf75bf2302bb5fad7c38e731bb37f5c70c9118138a7b5c0.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용.

수치 원문 자료 부재: 비용 배율, 점유, 요구 레벨, 속성 요구, 속도, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

원문에 속성 요구 표기 없음. 게임상 힘·민첩·지능 요구치가 0이라는 뜻은 아닙니다.

### 효과·적용 조건

- **기본 / Main** — 공격에 적용되어, 보조 대상 공격이 강력 기절시키는 적 아래에서 룬 충격파가 분출되게 합니다. 이 충격파는 룬 수호를 소모하며, 룬 수호가 부족하면 발동되지 않습니다.
  근거: `block[4]`, `secDescrText`
- **보조** — 적 강력 기절 시 보조 대상 스킬이 룬 충격파 발동
  근거: `block[6]`, `explicitMod`
- **룬 충격파** — 기절 축적을 유발하지 않음
  근거: `block[12]`, `explicitMod`
- **룬 충격파** — 충격파 반경 2미터
  근거: `block[13]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 유형: 뇌진탕 룬
  근거: `block[3]`, `property`
- **룬 충격파** — 레벨: (1—20)
  근거: `block[8]`, `hybridProperty`
- **룬 충격파** — 소모: 수호 (7—37)
  근거: `block[10]`, `hybridProperty`
- **룬 충격파** — 공격 피해: 기본 수치의 (130—531)%
  근거: `block[11]`, `hybridProperty`

### 요구사항

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

- **룬 충격파** — 스킬 창에서 스킬의 보조 젬 홈에 삽입해서 젬의 효과를 해당 스킬에 적용합니다. 한 스킬에 동일한 유형의 보조 젬을 동시에 여러 개 삽입할 수 없습니다.
  근거: `block[14]`, `default fst-italic`

### 레벨 적용 조건

- **룬 충격파** — 이 스킬은 스킬이 장착되어 있는 젬의 레벨을 따릅니다.
  근거: `block[9]`, `hybridProperty`

### 일반 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 보조
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 공격, 효과 범위, 근접, 강타, 발동
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 이름·제목·배경 원문

- **기본 / Main** — 뇌진탕 룬
  근거: `block[0]`, `itemName`
- **보조** — 보조
  근거: `block[5]`, `TextGem TitleBar`
- **룬 충격파** — 룬 충격파
  근거: `block[7]`, `TextGem TitleBar`
