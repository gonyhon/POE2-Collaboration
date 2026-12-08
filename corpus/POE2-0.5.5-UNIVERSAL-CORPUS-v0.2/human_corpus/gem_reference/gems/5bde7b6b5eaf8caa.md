# 달의 축복 / Lunar Blessing

분류: Active Skill, Trigger 관련 (snapshot 태그) · slug: `lunar_blessing`

태그(출처 행 표시): 함성 [Warcry], 공격 [Attack], 형태 변환 [Shapeshift], 버프 [Buff], 늑대인간 [Werewolf], 효과 범위 [AoESkill], 발동 [Trigger], 냉기 [Cold], 지속시간 [DurationSkill]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:419` (Active Skill) → `2321132ac784e86a084797d410c04a89f35ea909a92188358644ee5805344c4d:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/419` · [페이지](https://poe2db.tw/kr/Lunar_Blessing)

## 팝업 2321132ac784 · ko

전체 변형 ID: `2321132ac784e86a084797d410c04a89f35ea909a92188358644ee5805344c4d:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/25b41a7630adaad6dd64bcf6859e6f10832f6e35f12da6e4df1ad4bdb540c965) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/25b41a7630adaad6dd64bcf6859e6f10832f6e35f12da6e4df1ad4bdb540c965.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 속도, 쿨다운, 지속시간.

수치 원문 자료 부재: 비용 배율, 점유. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 늑대인간으로 형태 변환하여 격노를 달에 바치고 축복을 받아, 플레이어가 늑대 무리 또는 포식자의 징표를 통해 보유하고 있는 늑대 소환수들이 보너스 냉기 피해를 획득합니다. 격노를 모두 써서 버프 지속시간을 연장합니다. 버프가 활성화되어 있는 동안 늑대인간 근접 공격 명중 시 달의 광선을 불러내립니다.
  근거: `block[10]`, `secDescrText`
- **달의 축복** — 각 적을 초마다 한 번만 명중 가능
  근거: `block[12]`, `explicitMod`
- **달의 축복** — 4미터 반경 내의 적들을 밀어냄
  근거: `block[13]`, `explicitMod`
- **달의 축복** — 버프 지속시간 5초 + 소모한 격노 하나당 0.2초
  근거: `block[14]`, `explicitMod`
- **달의 축복** — 버프가 피해의 (40—59)%를 냉기 피해로 획득 효과 부여
  근거: `block[15]`, `explicitMod`
- **달의 광선** — 물리 피해의 100%를 냉기 피해로 전환
  근거: `block[22]`, `explicitMod`
- **달의 광선** — 충격 반경 1.6미터
  근거: `block[23]`, `explicitMod`
- **달의 광선** — 명중한 대상과 6미터 내 다른 대상 최대 (4—5)마리에게 달의 광선을 불러내림
  근거: `block[24]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 13
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 마나 (24—166)
  근거: `block[5]`, `property`
- **기본 / Main** — 재사용 대기시간: 22.00 초
  근거: `block[6]`, `property`
- **기본 / Main** — 사용 시간: 1.00 초
  근거: `block[7]`, `property`
- **달의 광선** — 재사용 대기시간: 1.00 초
  근거: `block[19]`, `hybridProperty`
- **달의 광선** — 사용 시간: 1.00 초
  근거: `block[20]`, `hybridProperty`
- **달의 광선** — 공격 피해: 기본 수치의 (65—235)%
  근거: `block[21]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—86) 힘, (4—86) 지능
  근거: `block[8]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구
- **기본 / Main** — 요구 사항: 부적
  근거: `block[9]`, `requirements`
  요구사항 종류: 무기 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **달의 축복** — 버프가 피해의 +(0—10)%를 냉기 피해로 획득 효과 부여
  근거: `block[16]`, `qualityMod`

### Gemling 추가 Quality

- **달의 축복** — 재사용 대기시간 회복 속도 (0—40)% 증가
  근거: `block[17]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 함성
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 공격, 형태 변환, 버프, 늑대인간, 효과 범위, 발동, 냉기, 지속시간
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **달의 광선** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[25]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 달의 축복
  근거: `block[0]`, `itemName`
- **달의 축복** — 달의 축복
  근거: `block[11]`, `TextGem TitleBar`
- **달의 광선** — 달의 광선
  근거: `block[18]`, `TextGem TitleBar`
