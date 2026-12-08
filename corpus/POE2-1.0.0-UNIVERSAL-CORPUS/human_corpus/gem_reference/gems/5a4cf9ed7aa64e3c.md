# 솔라리스의 창 / Spear of Solaris

분류: Active Skill · slug: `spear_of_solaris`

태그(출처 행 표시): 공격 [Attack], 효과 범위 [AoESkill], 투사체 [Projectile], 지속형 [Sustained], 화염 [Fire], 조건부 [Conditional]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:79` (Active Skill) → `fa6ea5ffc4e7482f17ac77c8ca7cf18395a1547f1ca5c62d20d8acf775ef085a:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/79` · [페이지](https://poe2db.tw/kr/Spear_of_Solaris)

## 팝업 fa6ea5ffc4e7 · ko

전체 변형 ID: `fa6ea5ffc4e7482f17ac77c8ca7cf18395a1547f1ca5c62d20d8acf775ef085a:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/0bac2909226b784bbe004809ea814b926509c431cab7d486b5b29b4ff0245395) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/0bac2909226b784bbe004809ea814b926509c431cab7d486b5b29b4ff0245395.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구.

수치 원문 자료 부재: 비용 배율, 점유, 속도, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 적에게 동결, 감전, 점화를 유발하여 영광을 축적합니다. 영광이 최대일 때, 아즈메리 여신 솔라리스를 불러내 뒤로 뛰면서 공중으로 창을 던질 수 있습니다. 창은 바닥에 떨어지면서 범위 내에 큰 피해를 주고, 주기적으로 맥동하는 신성한 하늘 광선을 부르고 점차 넓어지는 점화 지대를 생성합니다. 이 스킬에는 발사되는 투사체 개수에 적용되는 속성이 적용되지 않습니다.
  근거: `block[9]`, `secDescrText`
- **충격** — 물리 피해의 75%를 화염 피해로 전환
  근거: `block[11]`, `explicitMod`
- **충격** — 총 공격 시간 +1.4초
  근거: `block[12]`, `explicitMod`
- **충격** — 사용하려면 영광 20 필요
  근거: `block[13]`, `explicitMod`
- **충격** — 회피 불가
  근거: `block[14]`, `explicitMod`
- **충격** — 충격 반경 2미터
  근거: `block[15]`, `explicitMod`
- **파동** — 지면의 창이 0.2초마다 파동, 최대 20회 파동
  근거: `block[20]`, `explicitMod`
- **파동** — 물리 피해의 75%를 화염 피해로 전환
  근거: `block[21]`, `explicitMod`
- **파동** — 파동 반경 2미터
  근거: `block[22]`, `explicitMod`
- **점화 지대** — 물리 피해의 100%를 화염 피해로 전환
  근거: `block[25]`, `explicitMod`
- **점화 지대** — 점화 지대 반경 2미터
  근거: `block[26]`, `explicitMod`
- **점화 지대** — 지면의 창 수명에 따라 반경 획득, 창의 수명 종료 시 반경 최대 100% 증폭
  근거: `block[27]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 13
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 마나 (13—91)
  근거: `block[5]`, `property`
- **기본 / Main** — 공격 피해: 기본 수치의 (150—612)%
  근거: `block[6]`, `property`
- **파동** — 공격 피해: (27—110)%
  근거: `block[19]`, `hybridProperty`
- **점화 지대** — 공격 피해: (350—1429)%
  근거: `block[24]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—157) 민첩
  근거: `block[7]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구
- **기본 / Main** — 요구 사항: 창
  근거: `block[8]`, `requirements`
  요구사항 종류: 무기 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **충격** — 사용 시 (0—25)% 확률로 영광의 40%를 유지
  근거: `block[16]`, `qualityMod`

### Gemling 추가 Quality

- **충격** — 주는 화염 피해 (0—20)% 증폭
  근거: `block[17]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 공격
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 투사체, 지속형, 화염, 조건부
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **점화 지대** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[28]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 솔라리스의 창
  근거: `block[0]`, `itemName`
- **충격** — 충격
  근거: `block[10]`, `TextGem TitleBar`
- **파동** — 파동
  근거: `block[18]`, `TextGem TitleBar`
- **점화 지대** — 점화 지대
  근거: `block[23]`, `TextGem TitleBar`
