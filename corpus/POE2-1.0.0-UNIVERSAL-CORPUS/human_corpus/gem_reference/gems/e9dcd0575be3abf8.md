# 탕마주의 향로 / Tangmazu's Thurible

분류: Lineage, Support · slug: `tangmazus_thurible`

태그(출처 행 표시): 보조 [SupportGem], 혈통 [LineageSupports], 소환수 [Minion], 유지형 [Persistent], 보조 [keyword 자료 없음], 혈통 [keyword 자료 없음], 소환수 [keyword 자료 없음], 유지형 [keyword 자료 없음], 반려수 [Companion], 방대 [Gigantic], 회피 [Evasion], 튕겨내기 [Deflect]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `support_gems:550` (Support) → `e7325986813a7770e06510a506e1b4226e4178479417828c40a5fbeeed619bb5:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_support_gems.json) `/550` · [페이지](https://poe2db.tw/kr/Tangmazus_Thurible)
- `lineage_supports:59` (Lineage) → `e7325986813a7770e06510a506e1b4226e4178479417828c40a5fbeeed619bb5:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_lineage_supports.json) `/59` · [페이지](https://poe2db.tw/kr/Tangmazus_Thurible)

## 팝업 e7325986813a · ko

전체 변형 ID: `e7325986813a7770e06510a506e1b4226e4178479417828c40a5fbeeed619bb5:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/6368e427307aedddc9a5d5add77fea4673995ca64979ed075f30101700df99ba) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/6368e427307aedddc9a5d5add77fea4673995ca64979ed075f30101700df99ba.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 점유, 요구 레벨.

수치 원문 자료 부재: 피해, 비용, 비용 배율, 속성 요구, 속도, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

원문에 속성 요구 표기 없음. 게임상 힘·민첩·지능 요구치가 0이라는 뜻은 아닙니다.

### 효과·적용 조건

- **기본 / Main** — 반려수를 소환하는 스킬에 적용됩니다. 해당 반려수가 방대해지고, 플레이어의 회피 및 튕겨내기에 따라 회피 및 튕겨내기를 획득합니다.
  근거: `block[6]`, `secDescrText`
- **기본 / Main** — 보조 대상 스킬로 소환된 반려수가 방대함
  근거: `block[7]`, `explicitMod`
- **기본 / Main** — 플레이어의 회피 10당 보조 대상 스킬로 소환된 반려수의 회피 +4
  근거: `block[8]`, `explicitMod`
- **기본 / Main** — 플레이어의 튕겨내기 평점 10당 보조 대상 스킬로 소환된 반려수의 튕겨내기 평점 +4
  근거: `block[9]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 유형: 육중한 소환수
  근거: `block[3]`, `property`
- **기본 / Main** — 추가 점유: 30 정신력
  근거: `block[4]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 65
  근거: `block[5]`, `requirements`
  요구사항 종류: 레벨 요구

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
- **기본 / Main** — 혈통, 소환수, 유지형
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 이름·제목·배경 원문

- **기본 / Main** — 탕마주의 향로
  근거: `block[0]`, `itemName`
- **기본 / Main** — 들끓는 안개 속에서, 그들의 두려움은 형상을 얻는다. 장막이 어두운 진실을 드러내고, 그들이 보는 것은 그에 대한 자신의 인식뿐이다. 그리하여 그는 다시 만들어진다.
  근거: `block[10]`, `FlavourText`
