# 에오니르의 천둥 / Eonyr's Thunder

분류: Lineage, Support, Trigger 관련 (snapshot 태그) · slug: `eonyrs_thunder`

태그(출처 행 표시): 보조 [SupportGem], 혈통 [LineageSupports], 주문 [Spell], 효과 범위 [AoESkill], 발동 [Trigger], 번개 [Lightning], 보조 [keyword 자료 없음], 혈통 [keyword 자료 없음], 주문 [keyword 자료 없음], 효과 범위 [keyword 자료 없음], 발동 [keyword 자료 없음], 번개 [keyword 자료 없음], 전기 처형 [Electrocute], 감전 [Shock]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `support_gems:201` (Support) → `7ef288e8a90d49e0250bad07e85a9ef5526a352a772e50e77398c132f19a9a50:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_support_gems.json) `/201` · [페이지](https://poe2db.tw/kr/Eonyrs_Thunder)
- `lineage_supports:6` (Lineage) → `7ef288e8a90d49e0250bad07e85a9ef5526a352a772e50e77398c132f19a9a50:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_lineage_supports.json) `/6` · [페이지](https://poe2db.tw/kr/Eonyrs_Thunder)

## 팝업 7ef288e8a90d · ko

전체 변형 ID: `7ef288e8a90d49e0250bad07e85a9ef5526a352a772e50e77398c132f19a9a50:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/fc456a320888522609681ee30320b3374f0fafeeb40d3c655b5f437dfbe47e3e) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/fc456a320888522609681ee30320b3374f0fafeeb40d3c655b5f437dfbe47e3e.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 요구 레벨, 속성 요구, 쿨다운.

수치 원문 자료 부재: 비용, 비용 배율, 점유, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 속도.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 피해를 줄 수 있는 모든 스킬에 적용됩니다. 보조 대상 스킬로 주는 번개 피해가 전기 처형을 유발할 수 있지만, 보조 대상 스킬이 감전을 유발할 수 없습니다. 보조 대상 스킬로 전기 처형을 유발당한 상태에서 죽는 적은 폭발하며, 자신의 생명력 최대치의 일정 비율을 번개 피해로 줍니다.
  근거: `block[6]`, `secDescrText`
- **보조** — 보조 대상 스킬로 감전 유발 불가
  근거: `block[8]`, `explicitMod`
- **보조** — 보조 대상 스킬의 번개 피해가 전기 처형 축적에 반영
  근거: `block[9]`, `explicitMod`
- **보조** — 보조 대상 스킬이 전기 처형된 적 처치 시 전도성 뇌전 발동
  근거: `block[10]`, `explicitMod`
- **전도성 뇌전** — 폭발 반경 (1.5—2.1)미터
  근거: `block[16]`, `explicitMod`
- **전도성 뇌전** — 시신의 최대 생명력의 (5—14)%와 동일한 번개 피해를 줌
  근거: `block[17]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 유형: 전기 처형
  근거: `block[3]`, `property`
- **전도성 뇌전** — 레벨: (1—20)
  근거: `block[12]`, `hybridProperty`
- **전도성 뇌전** — 재사용 대기시간: (0.30—0.20) 초 (5 Times)
  근거: `block[14]`, `hybridProperty`
- **전도성 뇌전** — 시전 속도: 즉시 시전
  근거: `block[15]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 65
  근거: `block[4]`, `requirements`
  요구사항 종류: 레벨 요구
- **기본 / Main** — 보조 요구사항: +5 민첩
  근거: `block[5]`, `requirements`
  요구사항 종류: 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

- **전도성 뇌전** — 스킬 창에서 스킬의 보조 젬 홈에 삽입해서 젬의 효과를 해당 스킬에 적용합니다. 한 스킬에 동일한 유형의 보조 젬을 동시에 여러 개 삽입할 수 없습니다.
  근거: `block[19]`, `default fst-italic`

### 레벨 적용 조건

- **전도성 뇌전** — 이 스킬은 스킬이 장착되어 있는 젬의 레벨을 따릅니다.
  근거: `block[13]`, `hybridProperty`

### 일반 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 보조
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 혈통, 주문, 효과 범위, 발동, 번개
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 이름·제목·배경 원문

- **기본 / Main** — 에오니르의 천둥
  근거: `block[0]`, `itemName`
- **보조** — 보조
  근거: `block[7]`, `TextGem TitleBar`
- **전도성 뇌전** — 전도성 뇌전
  근거: `block[11]`, `TextGem TitleBar`
- **전도성 뇌전** — "어떻게 그랬냐고? 물론 위대한 와이번이 그녀를 통과시켜 주었지. 에오니르와 그의 무리는 우리와 달 사이의 바람을 타고 솟구친다. 우르릉거리는 폭풍 소리... 그것이 그들이 사냥하고 우는 소리다."
  근거: `block[18]`, `FlavourText`
