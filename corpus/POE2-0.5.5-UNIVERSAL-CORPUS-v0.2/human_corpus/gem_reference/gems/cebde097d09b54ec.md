# 화산 분출 / Volcanic Eruption

분류: Support, Trigger 관련 (snapshot 태그) · slug: `volcanic_eruption`

태그(출처 행 표시): 보조 [SupportGem], 공격 [Attack], 효과 범위 [AoESkill], 근접 [Melee], 타격 [Strike], 투사체 [Projectile], 발동 [Trigger], 화염 [Fire]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `support_gems:88` (Support) → `92c43f5e87a02ce5158805e1690ebb08104e548629327500bdc8d4a2036c87c3:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_support_gems.json) `/88` · [페이지](https://poe2db.tw/kr/Volcanic_Eruption)

## 팝업 92c43f5e87a0 · ko

전체 변형 ID: `92c43f5e87a02ce5158805e1690ebb08104e548629327500bdc8d4a2036c87c3:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/2a26d9dcb030dd290b3c909f9d6a16798ad68f06b83cb1661dfb96569556e566) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/2a26d9dcb030dd290b3c909f9d6a16798ad68f06b83cb1661dfb96569556e566.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 비용 배율, 속성 요구, 속도, 쿨다운.

수치 원문 자료 부재: 점유, 요구 레벨, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 직접 사용하는 근접 타격 스킬에 적용됩니다. 보조 대상 스킬이 점화된 적을 명중하면 화산 분출이 발동됩니다.
  근거: `block[7]`, `secDescrText`
- **보조** — 보조 대상 타격이 점화된 적 명중 시 화산 분출 발동
  근거: `block[9]`, `explicitMod`
- **화산 분출** — 타격한 대상으로부터 용암 투사체를 발사합니다. 투사체는 가까운 곳에 떨어지며 범위 내에 공격 피해를 줍니다.
  근거: `block[14]`, `secDescrText`
- **화산 분출** — 물리 피해의 80%를 화염 피해로 전환
  근거: `block[15]`, `explicitMod`
- **화산 분출** — 이 스킬의 공격 피해가 기본 공격 피해의 20%
  근거: `block[16]`, `explicitMod`
- **화산 분출** — 충격 반경 1미터
  근거: `block[17]`, `explicitMod`
- **화산 분출** — 용암 투사체 4개 발사
  근거: `block[18]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 유형: 화산 분출
  근거: `block[3]`, `property`
- **기본 / Main** — 등급: 2
  근거: `block[4]`, `property`
- **화산 분출** — 소모: 마나 0
  근거: `block[11]`, `hybridProperty`
- **화산 분출** — 재사용 대기시간: 0.40 초
  근거: `block[12]`, `hybridProperty`
- **화산 분출** — 투사체 속도: 4 metres per Second
  근거: `block[13]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 보조 요구사항: +5 힘
  근거: `block[6]`, `requirements`
  요구사항 종류: 속성 요구

### 비용 배율 (고정 비용과 별도)

- **기본 / Main** — 소모 배율: 120%
  근거: `block[5]`, `property`

### 적용·중복 장착 제한

- **화산 분출** — 스킬 창에서 스킬의 보조 젬 홈에 삽입해서 젬의 효과를 해당 스킬에 적용합니다. 한 스킬에 동일한 유형의 보조 젬을 동시에 여러 개 삽입할 수 없습니다.
  근거: `block[19]`, `default fst-italic`

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 보조
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 공격, 효과 범위, 근접, 타격, 투사체, 발동, 화염
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 이름·제목·배경 원문

- **기본 / Main** — 화산 분출
  근거: `block[0]`, `itemName`
- **보조** — 보조
  근거: `block[8]`, `TextGem TitleBar`
- **화산 분출** — 화산 분출
  근거: `block[10]`, `TextGem TitleBar`
