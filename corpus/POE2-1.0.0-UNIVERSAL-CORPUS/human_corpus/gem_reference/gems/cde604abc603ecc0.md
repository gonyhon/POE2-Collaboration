# 앗지리의 매혹 / Atziri's Allure

분류: Lineage, Support · slug: `atziris_allure`

태그(출처 행 표시): 보조 [SupportGem], 혈통 [LineageSupports], 저주 [Curse], 보조 [keyword 자료 없음], 혈통 [keyword 자료 없음], 저주 [keyword 자료 없음], 주문 [Spell], 제한 [Limit]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `support_gems:349` (Support) → `08a5129f863b960790970107afcca4626ff9d26b044047d3b32a900aac538ee4:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_support_gems.json) `/349` · [페이지](https://poe2db.tw/kr/Atziris_Allure)
- `lineage_supports:34` (Lineage) → `08a5129f863b960790970107afcca4626ff9d26b044047d3b32a900aac538ee4:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_lineage_supports.json) `/34` · [페이지](https://poe2db.tw/kr/Atziris_Allure)

## 팝업 08a5129f863b · ko

전체 변형 ID: `08a5129f863b960790970107afcca4626ff9d26b044047d3b32a900aac538ee4:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/152509475ac97b6381d23cb5d01fba9f62cf4977a1055eb575907ec4f971cae9) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/152509475ac97b6381d23cb5d01fba9f62cf4977a1055eb575907ec4f971cae9.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 요구 레벨, 속성 요구.

수치 원문 자료 부재: 피해, 비용, 비용 배율, 점유, 속도, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 직접 시전하는 저주 주문에 적용됩니다. 저주가 평소의 저주 제한을 무시하지만, 유발되면 플레이어에게 반사됩니다.
  근거: `block[6]`, `secDescrText`
- **기본 / Main** — 보조 대상 스킬로 유발한 저주가 저주 제한 무시
  근거: `block[7]`, `explicitMod`
- **기본 / Main** — 보조 대상 스킬로 유발되는 저주가 플레이어에게 반사됨
  근거: `block[8]`, `explicitMod`
- **기본 / Main** — 보조 대상 스킬의 저주 효과 20% 감폭
  근거: `block[9]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 유형: 앗지리의 매혹
  근거: `block[3]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 65
  근거: `block[4]`, `requirements`
  요구사항 종류: 레벨 요구
- **기본 / Main** — 보조 요구사항: +5 지능
  근거: `block[5]`, `requirements`
  요구사항 종류: 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

- **기본 / Main** — 스킬 창에서 스킬의 보조 젬 홈에 삽입해서 젬의 효과를 해당 스킬에 적용합니다. 한 스킬에 동일한 유형의 보조 젬을 동시에 여러 개 삽입할 수 없습니다.
  근거: `block[11]`, `default fst-italic`

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 보조
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 혈통, 저주
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 이름·제목·배경 원문

- **기본 / Main** — 앗지리의 매혹
  근거: `block[0]`, `itemName`
- **기본 / Main** — 그녀는 어찌나 매혹적이었는지, 궁정의 모든 귀족이 앞다투어 그녀의 뜻을 받들었다. 그녀가 거울에서 눈을 떼어 한 번이라도 시선을 준다면, 그들은 목숨조차 바칠 수 있었다.
  근거: `block[10]`, `FlavourText`
