# 달리는 돌 II / Skittering Stone II

분류: Support, Trigger 관련 (snapshot 태그) · slug: `skittering_stone_ii`

태그(출처 행 표시): 보조 [SupportGem], 소환수 [Minion], 발동 [Trigger], 물리 [Physical], 지속시간 [DurationSkill]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `support_gems:154` (Support) → `6262da6b811586cb4e7d663072f5ff4a9009b06decdf1036413d9b971416ecf8:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_support_gems.json) `/154` · [페이지](https://poe2db.tw/kr/Skittering_Stone_II)

## 팝업 6262da6b8115 · ko

전체 변형 ID: `6262da6b811586cb4e7d663072f5ff4a9009b06decdf1036413d9b971416ecf8:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/61ec1c39aa0588b494ea7265694bf9dfb1b0641e736176ad1305a3fbc394498d) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/61ec1c39aa0588b494ea7265694bf9dfb1b0641e736176ad1305a3fbc394498d.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 속성 요구, 지속시간.

수치 원문 자료 부재: 비용 배율, 점유, 요구 레벨, 속도, 쿨다운. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 산산조각 날 수 있는 흙 물체를 생성하는 스킬에 적용됩니다. 이 물체의 범위 내에 있는 적을 일정 수 이상 처치한 후, 물체가 산산조각 나며 달리는 돌 소환수가 튀어나옵니다.
  근거: `block[6]`, `secDescrText`
- **보조** — 보조 대상 스킬로 생성된 물체의 4미터 내에서 적이 5마리 처치되면 물체가 산산이 조각나며 달리는 돌 발동
  근거: `block[8]`, `explicitMod`
- **달리는 돌** — 보조 대상 스킬이 생성하는 산산이 조각난 물체에서 달리는 돌 소환수가 생성됩니다.
  근거: `block[11]`, `secDescrText`
- **달리는 돌** — 플레이어의 힘 1당 이 스킬로 소환된 소환수의 피해 1% 증가
  근거: `block[12]`, `explicitMod`
- **달리는 돌** — 달리는 돌 2개 생성
  근거: `block[13]`, `explicitMod`
- **달리는 돌** — 소환수의 레벨이 발동하는 스킬의 레벨에 따라 정해짐
  근거: `block[14]`, `explicitMod`
- **달리는 돌** — 소환수 지속시간 20초
  근거: `block[15]`, `explicitMod`
- **달리는 돌** — 달리는 돌 12개 제한
  근거: `block[16]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 유형: 달리는 돌
  근거: `block[3]`, `property`
- **기본 / Main** — 등급: 4
  근거: `block[4]`, `property`
- **달리는 돌** — 소모: 마나 0
  근거: `block[10]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 보조 요구사항: +5 힘
  근거: `block[5]`, `requirements`
  요구사항 종류: 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

- **달리는 돌** — 스킬 창에서 스킬의 보조 젬 홈에 삽입해서 젬의 효과를 해당 스킬에 적용합니다. 한 스킬에 동일한 유형의 보조 젬을 동시에 여러 개 삽입할 수 없습니다.
  근거: `block[17]`, `default fst-italic`

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 보조
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 소환수, 발동, 물리, 지속시간
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 이름·제목·배경 원문

- **기본 / Main** — 달리는 돌 II
  근거: `block[0]`, `itemName`
- **보조** — 보조
  근거: `block[7]`, `TextGem TitleBar`
- **달리는 돌** — 달리는 돌
  근거: `block[9]`, `TextGem TitleBar`
