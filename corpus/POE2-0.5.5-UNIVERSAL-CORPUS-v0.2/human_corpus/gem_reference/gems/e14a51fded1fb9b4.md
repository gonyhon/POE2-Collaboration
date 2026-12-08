# 점멸 / Blink

분류: Active Skill, Spirit · slug: `blink`

태그(출처 행 표시): 버프 [Buff], 주문 [Spell], 유지형 [Persistent], 이동 전용 [Travel]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:170` (Active Skill) → `5a414d6d3c4e42f52b9eba47aa4930a2ace0b50541d05e57337ad6d854e1a207:0`, `80dcc86c30ebd9cef665ded2c1884d9ff118beecf68d7ddae6bd36f5250b3e8a:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/170` · [페이지](https://poe2db.tw/kr/Blink)
- `skill_gems:236` (Active Skill) → `5a414d6d3c4e42f52b9eba47aa4930a2ace0b50541d05e57337ad6d854e1a207:0`, `80dcc86c30ebd9cef665ded2c1884d9ff118beecf68d7ddae6bd36f5250b3e8a:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/236` · [페이지](https://poe2db.tw/kr/Blink)
- `spirit_gems:25` (Spirit) → `5a414d6d3c4e42f52b9eba47aa4930a2ace0b50541d05e57337ad6d854e1a207:0`, `80dcc86c30ebd9cef665ded2c1884d9ff118beecf68d7ddae6bd36f5250b3e8a:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_spirit_gems.json) `/25` · [페이지](https://poe2db.tw/kr/Blink)

## 팝업 5a414d6d3c4e · ko

전체 변형 ID: `5a414d6d3c4e42f52b9eba47aa4930a2ace0b50541d05e57337ad6d854e1a207:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/ab78085b138e88eca80939e42bcfa48b7d4a0ebdd6d89f51c1f857fbc4a1398f) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/ab78085b138e88eca80939e42bcfa48b7d4a0ebdd6d89f51c1f857fbc4a1398f.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 요구 레벨, 속도, 쿨다운.

수치 원문 자료 부재: 피해, 비용, 비용 배율, 점유, 속성 요구, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

원문에 속성 요구 표기 없음. 게임상 힘·민첩·지능 요구치가 0이라는 뜻은 아닙니다.

### 효과·적용 조건

- **기본 / Main** — 활성화된 동안, 구르기를 공간을 돌파하여 즉시 어느 정도 떨어진 곳에 나타나게 하는 재사용 대기시간이 짧은 주문으로 교체합니다.
  근거: `block[7]`, `secDescrText`
- **기본 / Main** — (4—4.9)미터 순간이동
  근거: `block[8]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 레벨: (1—20)
  근거: `block[3]`, `property`
- **기본 / Main** — 재사용 대기시간: (4.50—3.50) 초 (3 Times)
  근거: `block[4]`, `property`
- **기본 / Main** — 시전 속도: 0.70 초
  근거: `block[5]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90)
  근거: `block[6]`, `requirements`
  요구사항 종류: 레벨 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 버프
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 주문, 이동 전용
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **기본 / Main** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[9]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 점멸
  근거: `block[0]`, `itemName`

## 팝업 80dcc86c30eb · ko

전체 변형 ID: `80dcc86c30ebd9cef665ded2c1884d9ff118beecf68d7ddae6bd36f5250b3e8a:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/b0389a4c587f124918a3486532a4f72078291fb64f1a0e287f896bdc9d8bd9a8) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/b0389a4c587f124918a3486532a4f72078291fb64f1a0e287f896bdc9d8bd9a8.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 비용, 점유, 요구 레벨, 속성 요구, 속도, 쿨다운.

수치 원문 자료 부재: 피해, 비용 배율, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 활성화된 동안, 구르기를 공간을 돌파하여 즉시 어느 정도 떨어진 곳에 나타나게 하는 재사용 대기시간이 짧은 주문으로 교체합니다.
  근거: `block[7]`, `secDescrText`
- **점멸** — 두 무기 세트 모두에서 활성화되어야 함
  근거: `block[9]`, `explicitMod`
- **점멸** — 활성화된 동안, 구르기를 공간을 돌파하여 즉시 어느 정도 떨어진 곳에 나타나게 하는 재사용 대기시간이 짧은 주문으로 교체합니다.
  근거: `block[14]`, `secDescrText`
- **점멸** — (4—4.9)미터 순간이동
  근거: `block[15]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 8
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 점유: 60 정신력
  근거: `block[5]`, `property`
- **점멸** — 소모: 마나 0
  근거: `block[11]`, `hybridProperty`
- **점멸** — 재사용 대기시간: (4.50—3.50) 초
  근거: `block[12]`, `hybridProperty`
- **점멸** — 시전 속도: 0.70 초
  근거: `block[13]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—157) 지능
  근거: `block[6]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **점멸** — 재사용 대기시간 회복 속도 (0—10)% 증가
  근거: `block[16]`, `qualityMod`

### Gemling 추가 Quality

- **점멸** — (0—2.5)미터 순간이동
  근거: `block[17]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 버프
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 주문, 유지형, 이동 전용
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **점멸** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[18]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 점멸
  근거: `block[0]`, `itemName`
- **점멸** — 점멸
  근거: `block[8]`, `TextGem TitleBar`
- **점멸** — 점멸
  근거: `block[10]`, `TextGem TitleBar`
