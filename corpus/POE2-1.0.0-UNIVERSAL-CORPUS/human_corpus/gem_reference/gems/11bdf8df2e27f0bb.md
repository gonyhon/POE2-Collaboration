# 브룬의 필연 / Vruun's Inevitability

분류: Lineage, Support · slug: `vruuns_inevitability`

태그(출처 행 표시): 보조 [SupportGem], 혈통 [LineageSupports], 공격 [Attack], 근접 [Melee], 조건부 [Conditional], 보조 [keyword 자료 없음], 혈통 [keyword 자료 없음], 공격 [keyword 자료 없음], 근접 [keyword 자료 없음], 조건부 [keyword 자료 없음], 타격 [Strike], 연계 [Combo], 소환수 [Minion]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `support_gems:22` (Support) → `eb7f18ec7bdb84231b3a8c7b88c7a05c1682423962b0cc1615f12fb7d6317841:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_support_gems.json) `/22` · [페이지](https://poe2db.tw/kr/Vruuns_Inevitability)
- `lineage_supports:64` (Lineage) → `eb7f18ec7bdb84231b3a8c7b88c7a05c1682423962b0cc1615f12fb7d6317841:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_lineage_supports.json) `/64` · [페이지](https://poe2db.tw/kr/Vruuns_Inevitability)

## 팝업 eb7f18ec7bdb · ko

전체 변형 ID: `eb7f18ec7bdb84231b3a8c7b88c7a05c1682423962b0cc1615f12fb7d6317841:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/ef53268ff1985bc459b642b51f2d829b96d0a5fff005fefa5f7012a681186795) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/ef53268ff1985bc459b642b51f2d829b96d0a5fff005fefa5f7012a681186795.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 요구 레벨, 속성 요구.

수치 원문 자료 부재: 피해, 비용 배율, 점유, 속도, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 비용.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 근접 공격 스킬에 적용됩니다. 보조 대상 스킬이 아닌 근접 공격으로 적을 타격하면 보조 대상 스킬이 연계를 얻습니다. 보조 대상 스킬 사용 시 연계가 소모되고, 사용 시점의 연계가 높을수록 효과 범위가 늘어납니다. 이미 연계를 얻는 스킬에는 적용되지 않습니다. 소환수의 스킬에는 적용되지 않습니다.
  근거: `block[6]`, `secDescrText`
- **기본 / Main** — 보조 대상 스킬이 연계 최대 10 획득 가능 보조 대상 스킬 사용 시 모든 연계 소모
  근거: `block[7]`, `explicitMod`
- **기본 / Main** — 소모한 연계 하나당 보조 대상 스킬의 효과 범위 6% 증가
  근거: `block[8]`, `explicitMod`
- **기본 / Main** — 보조 대상 스킬이 6초 동안 연계를 생성하지 않으면 연계 상실
  근거: `block[9]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 유형: 효과 범위 증가
  근거: `block[3]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 65
  근거: `block[4]`, `requirements`
  요구사항 종류: 레벨 요구
- **기본 / Main** — 보조 요구사항: +5 힘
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
- **기본 / Main** — 혈통, 공격, 근접, 조건부
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 이름·제목·배경 원문

- **기본 / Main** — 브룬의 필연
  근거: `block[0]`, `itemName`
- **기본 / Main** — "네가 이겼다고 생각한다면 그들의 전략을 이해하지 못하는 것이다. 브룬을 하나씩 죽여 봤자 다음 브룬이 너를 당해 낼 방법을 배울 뿐이다."
  근거: `block[10]`, `FlavourText`
