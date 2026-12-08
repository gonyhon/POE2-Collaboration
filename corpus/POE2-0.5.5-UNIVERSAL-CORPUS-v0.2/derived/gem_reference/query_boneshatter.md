검색: boneshatter · 1개 그룹 중 1개 표시

# 뼈 박살 / Boneshatter

분류: Active Skill · slug: `boneshatter`

태그(출처 행 표시): 공격 [Attack], 효과 범위 [AoESkill], 근접 [Melee], 타격 [Strike]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:0` (Active Skill) → `a23b7f64b13d70da4714a882ae93e3027618145a17498b1c9f9f9741bb1166e8:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/0` · [페이지](https://poe2db.tw/kr/Boneshatter)

## 팝업 a23b7f64b13d · ko

전체 변형 ID: `a23b7f64b13d70da4714a882ae93e3027618145a17498b1c9f9f9741bb1166e8:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/731aedce9429b94b8769df58c41932d146a57d0c1a3cc00d08fbad827642842a) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/731aedce9429b94b8769df58c41932d146a57d0c1a3cc00d08fbad827642842a.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 속도.

수치 원문 자료 부재: 비용 배율, 점유, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 근접 타격으로 적들을 공격합니다. 타격은 기절 준비 완료 상태의 적들에게 강력 기절을 유발합니다. 강력 기절을 유발하면 충격파를 생성하여 범위 내에 대량의 피해를 줍니다.
  근거: `block[10]`, `secDescrText`
- **최초 타격** — 근접 타격 범위 +0.2미터
  근거: `block[12]`, `explicitMod`
- **최초 타격** — 쌍수 장착 시 두 무기 모두 30% 감폭한 피해로 명중
  근거: `block[13]`, `explicitMod`
- **최초 타격** — 기절 축적을 유발하지 않음
  근거: `block[14]`, `explicitMod`
- **충격파** — 쌍수 장착 시 두 무기 모두 30% 감폭한 피해로 명중
  근거: `block[19]`, `explicitMod`
- **충격파** — 충격파 반경 2미터
  근거: `block[20]`, `explicitMod`
- **충격파** — 고유 적에게서 비롯되는 충격파의 명중 피해 50% 증폭
  근거: `block[21]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 1
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 마나 (9—60)
  근거: `block[5]`, `property`
- **기본 / Main** — 공격 속도: 기본 수치의 60%
  근거: `block[6]`, `property`
- **기본 / Main** — 공격 피해: 기본 수치의 (100—312)%
  근거: `block[7]`, `property`
- **충격파** — 공격 피해: (200—724)%
  근거: `block[18]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—157) 힘
  근거: `block[8]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구
- **기본 / Main** — 요구 사항: 한손 철퇴, 양손 철퇴
  근거: `block[9]`, `requirements`
  요구사항 종류: 무기 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **최초 타격** — 공격 속도 (0—20)% 증가
  근거: `block[15]`, `qualityMod`

### Gemling 추가 Quality

- **최초 타격** — 충격파 반경 (0—2)미터
  근거: `block[16]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 공격
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 근접, 타격
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **충격파** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[22]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 뼈 박살
  근거: `block[0]`, `itemName`
- **최초 타격** — 최초 타격
  근거: `block[11]`, `TextGem TitleBar`
- **충격파** — 충격파
  근거: `block[17]`, `TextGem TitleBar`
