# 몰려오는 강타 / Rolling Slam

분류: Active Skill · slug: `rolling_slam`

태그(출처 행 표시): 공격 [Attack], 효과 범위 [AoESkill], 근접 [Melee], 강타 [Slam]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:2` (Active Skill) → `4041f43ec7072c068d218800825c32056fad8f2647818cd286f0e2112c7ecf91:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/2` · [페이지](https://poe2db.tw/kr/Rolling_Slam)

## 팝업 4041f43ec707 · ko

전체 변형 ID: `4041f43ec7072c068d218800825c32056fad8f2647818cd286f0e2112c7ecf91:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/79d319216b0db2290394daa266fef6edf4a15b70fc45c53ce1517dabff3725fd) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/79d319216b0db2290394daa266fef6edf4a15b70fc45c53ce1517dabff3725fd.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 속도.

수치 원문 자료 부재: 비용 배율, 점유, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 지면을 강타해서 적들을 기절시키고 뒤로 밀어낸 후 계속 앞으로 전진하며 강력한 두 번째 강타를 수행합니다.
  근거: `block[9]`, `secDescrText`
- **몰려오는 강타** — 총 공격 시간 +1초
  근거: `block[11]`, `explicitMod`
- **몰려오는 강타** — 쌍수 장착 시 두 무기 모두 30% 감폭한 피해로 명중
  근거: `block[12]`, `explicitMod`
- **1차 강타** — 총 공격 시간 +1초
  근거: `block[17]`, `explicitMod`
- **1차 강타** — 쌍수 장착 시 두 무기 모두 30% 감폭한 피해로 명중
  근거: `block[18]`, `explicitMod`
- **1차 강타** — 기절 축적 50% 감폭
  근거: `block[19]`, `explicitMod`
- **1차 강타** — 충격 반경 1.4미터
  근거: `block[20]`, `explicitMod`
- **2차 강타** — 총 공격 시간 +1초
  근거: `block[25]`, `explicitMod`
- **2차 강타** — 강력 기절 상태의 적에게 주는 피해 50% 증폭
  근거: `block[26]`, `explicitMod`
- **2차 강타** — 쌍수 장착 시 두 무기 모두 30% 감폭한 피해로 명중
  근거: `block[27]`, `explicitMod`
- **2차 강타** — 충격 반경 1.8미터
  근거: `block[28]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 1
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 마나 (14—96)
  근거: `block[5]`, `property`
- **기본 / Main** — 투사체 속도: 32.6 metres per Second
  근거: `block[6]`, `property`
- **1차 강타** — 공격 피해: (75—272)%
  근거: `block[16]`, `hybridProperty`
- **2차 강타** — 공격 피해: (150—543)%
  근거: `block[24]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—157) 힘
  근거: `block[7]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구
- **기본 / Main** — 요구 사항: 한손 철퇴, 양손 철퇴
  근거: `block[8]`, `requirements`
  요구사항 종류: 무기 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **몰려오는 강타** — 스킬 사용 시 기절 한계치 (0—100)% 증가
  근거: `block[13]`, `qualityMod`
- **1차 강타** — 스킬 사용 시 기절 한계치 (0—100)% 증가
  근거: `block[21]`, `qualityMod`
- **2차 강타** — 스킬 사용 시 기절 한계치 (0—100)% 증가
  근거: `block[29]`, `qualityMod`

### Gemling 추가 Quality

- **몰려오는 강타** — 준 물리 피해의 (0—40)%와 동일한 방어구 파괴
  근거: `block[14]`, `secondaryQualityMod`
- **1차 강타** — 준 물리 피해의 (0—40)%와 동일한 방어구 파괴
  근거: `block[22]`, `secondaryQualityMod`
- **2차 강타** — 준 물리 피해의 (0—40)%와 동일한 방어구 파괴
  근거: `block[30]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 공격
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 근접, 강타
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **2차 강타** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[31]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 몰려오는 강타
  근거: `block[0]`, `itemName`
- **몰려오는 강타** — 몰려오는 강타
  근거: `block[10]`, `TextGem TitleBar`
- **1차 강타** — 1차 강타
  근거: `block[15]`, `TextGem TitleBar`
- **2차 강타** — 2차 강타
  근거: `block[23]`, `TextGem TitleBar`
