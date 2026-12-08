# 치명적인 투지 / Deadly Resolve

분류: Support, Trigger 관련 (snapshot 태그) · slug: `deadly_resolve`

태그(출처 행 표시): 보조 [SupportGem], 공격 [Attack], 효과 범위 [AoESkill], 발동 [Trigger], 물리 [Physical], 집중 유지 [Channelling], 단계 [GainsStages]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `support_gems:101` (Support) → `45c74af99636f107d02056248dd0a91bb51ebc442f3deaac28b585d422b57d5a:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_support_gems.json) `/101` · [페이지](https://poe2db.tw/kr/Deadly_Resolve)

## 팝업 45c74af99636 · ko

전체 변형 ID: `45c74af99636f107d02056248dd0a91bb51ebc442f3deaac28b585d422b57d5a:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/c3432574885a40e55d4ce1944a7f9669b30674087502d2e78e11b44ec501a135) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/c3432574885a40e55d4ce1944a7f9669b30674087502d2e78e11b44ec501a135.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 속성 요구, 지속시간.

수치 원문 자료 부재: 비용 배율, 점유, 요구 레벨, 속도, 쿨다운. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 직접 사용하는 집중 유지 스킬에 적용됩니다. 보조 대상 스킬에 집중 유지하는 동안 주기적으로 치명적인 투지의 단계를 획득합니다. 적이 플레이어를 명중하면 치명적인 투지를 한 단계 없애고 그 적을 향해 치명적인 베기 공격을 발동시켜 플레이어의 방어도에 따라 더 많은 피해를 줍니다.
  근거: `block[6]`, `secDescrText`
- **보조** — 0.3초마다 치명적인 투지 발동 가능
  근거: `block[8]`, `explicitMod`
- **보조** — 단계 지속시간 10초
  근거: `block[9]`, `explicitMod`
- **보조** — 1초마다 단계 1만큼 획득
  근거: `block[10]`, `explicitMod`
- **보조** — 최대 3단계
  근거: `block[11]`, `explicitMod`
- **치명적인 투지** — 대상을 향해 치명적인 베기 공격을 가해 플레이어의 무기에 기반하지 않은 공격 피해를 줍니다.
  근거: `block[18]`, `secDescrText`
- **치명적인 투지** — 방어도 (5—108)당 피해 1% 증폭, 최대 200% 증폭
  근거: `block[19]`, `explicitMod`
- **치명적인 투지** — 기본 물리 피해 (7—196)~(11—294)
  근거: `block[20]`, `explicitMod`
- **치명적인 투지** — 베기 반경 3미터
  근거: `block[21]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 유형: 치명적인 투지
  근거: `block[3]`, `property`
- **기본 / Main** — 등급: 3
  근거: `block[4]`, `property`
- **치명적인 투지** — 레벨: (1—20)
  근거: `block[13]`, `hybridProperty`
- **치명적인 투지** — 소모: 마나 0
  근거: `block[15]`, `hybridProperty`
- **치명적인 투지** — 치명타 명중 확률: 5.00%
  근거: `block[16]`, `hybridProperty`
- **치명적인 투지** — 공격 피해: 기본 수치의 (90—367)%
  근거: `block[17]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 보조 요구사항: +5 힘
  근거: `block[5]`, `requirements`
  요구사항 종류: 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

- **치명적인 투지** — 스킬 창에서 스킬의 보조 젬 홈에 삽입해서 젬의 효과를 해당 스킬에 적용합니다. 한 스킬에 동일한 유형의 보조 젬을 동시에 여러 개 삽입할 수 없습니다.
  근거: `block[22]`, `default fst-italic`

### 레벨 적용 조건

- **치명적인 투지** — 이 스킬은 스킬이 장착되어 있는 젬의 레벨을 따릅니다.
  근거: `block[14]`, `hybridProperty`

### 일반 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 보조
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 공격, 효과 범위, 발동, 물리, 집중 유지, 단계
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 이름·제목·배경 원문

- **기본 / Main** — 치명적인 투지
  근거: `block[0]`, `itemName`
- **보조** — 보조
  근거: `block[7]`, `TextGem TitleBar`
- **치명적인 투지** — 치명적인 투지
  근거: `block[12]`, `TextGem TitleBar`
