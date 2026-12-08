# 구형 번개 / Ball Lightning

분류: Active Skill · slug: `ball_lightning`

태그(출처 행 표시): 주문 [Spell], 효과 범위 [AoESkill], 투사체 [Projectile], 지속형 [Sustained], 번개 [Lightning], 지속시간 [DurationSkill], 연쇄 [Chain], 반복 가능 [Repeat]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:179` (Active Skill) → `01870e2ae6f133621fe884be250e14d9cfefcbba85d7ae5c435d0b09b8c3d50d:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/179` · [페이지](https://poe2db.tw/kr/Ball_Lightning)

## 팝업 01870e2ae6f1 · ko

전체 변형 ID: `01870e2ae6f133621fe884be250e14d9cfefcbba85d7ae5c435d0b09b8c3d50d:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/9a9882a74629795855551c9d3c47adb5f0fc90a790ba350c65e5419599bcb3f1) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/9a9882a74629795855551c9d3c47adb5f0fc90a790ba350c65e5419599bcb3f1.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 속도, 지속시간.

수치 원문 자료 부재: 비용 배율, 점유, 쿨다운. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 천천히 적 사이를 움직이는 투사체를 1개 발사합니다. 투사체 그 자체는 적을 명중하지 않지만, 주변의 적들에게 반복적으로 번개를 방출합니다. 가능하면 화염 주입을 소모하여 점점 느려지고, 이동하면서 점화 지대를 생성하고, 사라진 후에 폭발하며 범위 내에 화염 피해를 줍니다.
  근거: `block[10]`, `secDescrText`
- **구형 번개** — (1—6)~(4—105) 번개 피해
  근거: `block[12]`, `explicitMod`
- **구형 번개** — 0.2초마다 범위 내 적 명중
  근거: `block[13]`, `explicitMod`
- **구형 번개** — 감전 확률 375% 증폭
  근거: `block[14]`, `explicitMod`
- **구형 번개** — 번개가 1.8미터 내의 적을 대상으로 지정
  근거: `block[15]`, `explicitMod`
- **화염 주입** — 화염 주입 폭발 반경 2.6미터
  근거: `block[20]`, `explicitMod`
- **화염 주입** — 0.35초마다 점화 지대 생성
  근거: `block[21]`, `explicitMod`
- **화염 주입** — 화염 주입 폭발이 (19—570)~(29—856)의 화염 피해를 줌
  근거: `block[22]`, `explicitMod`
- **점화 지대** — 점화 지대 반경 0.9미터
  근거: `block[25]`, `explicitMod`
- **점화 지대** — 점화 지대 지속시간 4초
  근거: `block[26]`, `explicitMod`
- **점화 지대** — 화염 피해를 (22—744)~(33—1116) 준 것처럼 점화
  근거: `block[27]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 11
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 마나 (9—96)
  근거: `block[5]`, `property`
- **기본 / Main** — 시전 속도: 1.00 초
  근거: `block[6]`, `property`
- **기본 / Main** — 치명타 명중 확률: 9.00%
  근거: `block[7]`, `property`
- **기본 / Main** — 투사체 속도: 4 metres per Second
  근거: `block[8]`, `property`
- **화염 주입** — 치명타 명중 확률: 7.00%
  근거: `block[19]`, `hybridProperty`
- **점화 지대** — 치명타 명중 확률: 7.00%
  근거: `block[24]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—157) 지능
  근거: `block[9]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **구형 번개** — 번개가 +(0—0.4)미터 내의 적을 대상으로 지정
  근거: `block[16]`, `qualityMod`

### Gemling 추가 Quality

- **구형 번개** — 투사체 속도 (-30—0)% 증폭
  근거: `block[17]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 주문
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 투사체, 지속형, 번개, 지속시간, 연쇄, 반복 가능
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **점화 지대** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[28]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 구형 번개
  근거: `block[0]`, `itemName`
- **구형 번개** — 구형 번개
  근거: `block[11]`, `TextGem TitleBar`
- **화염 주입** — 화염 주입
  근거: `block[18]`, `TextGem TitleBar`
- **점화 지대** — 점화 지대
  근거: `block[23]`, `TextGem TitleBar`
