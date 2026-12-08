# 좀비 소환 / Raise Zombie

분류: Active Skill · slug: `raise_zombie`

태그(출처 행 표시): 소환수 [Minion], 물리 [Physical], 지속시간 [DurationSkill]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:159` (Active Skill) → `5977aa8e9470e6c5d493a38fafb26cb869c619957dbc9c9fe29e3d837ea59595:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/159` · [페이지](https://poe2db.tw/kr/Raise_Zombie)

## 팝업 5977aa8e9470 · ko

전체 변형 ID: `5977aa8e9470e6c5d493a38fafb26cb869c619957dbc9c9fe29e3d837ea59595:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/160cac4591e715222c2285398e2fded5f7a1fda0a39e6f06580e61ce0a92c1ee) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/160cac4591e715222c2285398e2fded5f7a1fda0a39e6f06580e61ce0a92c1ee.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 속도, 지속시간.

수치 원문 자료 부재: 비용 배율, 점유, 쿨다운. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 시신 또는 권능 충전을 소모하여 단명하는 좀비 하나를 소환합니다. 권능 충전으로 소환한 좀비는 강화되고, 강화되지 않은 좀비 둘을 추가로 생성합니다.
  근거: `block[7]`, `secDescrText`
- **기본 / Main** — 소환한 좀비 10마리로 제한
  근거: `block[8]`, `explicitMod`
- **기본 / Main** — 좀비 지속시간 20초
  근거: `block[9]`, `explicitMod`
- **기본 / Main** — 강화된 좀비가 받는 피해 30% 감폭
  근거: `block[10]`, `explicitMod`
- **기본 / Main** — 강화된 좀비가 주는 명중 피해 (100—253)% 증폭
  근거: `block[11]`, `explicitMod`
- **기본 / Main** — 강화된 좀비의 이동 속도 25% 증폭
  근거: `block[12]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 5
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 마나 (10—102)
  근거: `block[5]`, `property`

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

- **기본 / Main** — 소환한 좀비의 강화 효과 (0—25)% 증가
  근거: `block[13]`, `qualityMod`

### Gemling 추가 Quality

- **기본 / Main** — 소환한 좀비 (0—4)마리로 제한
  근거: `block[14]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 소환수
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 물리, 지속시간
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **기본 / Main** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[15]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 좀비 소환
  근거: `block[0]`, `itemName`
