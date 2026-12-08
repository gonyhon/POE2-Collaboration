검색: herald_of_ash · 1개 그룹 중 1개 표시

# 재의 전령 / Herald of Ash

분류: Active Skill, Spirit · slug: `herald_of_ash`

태그(출처 행 표시): 버프 [Buff], 유지형 [Persistent], 효과 범위 [AoESkill], 화염 [Fire], 지속시간 [DurationSkill], 전령 [Herald]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:7` (Active Skill) → `96c34a9abf92e9ba75ef4d3ea74113fb4ecd812c49c49268ef864d0ae49898d7:0`, `a398138d9c48bffcb138ea8dd1cb4abc3988b8ba3d293323f35bd278818240d6:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/7` · [페이지](https://poe2db.tw/kr/Herald_of_Ash)
- `skill_gems:327` (Active Skill) → `96c34a9abf92e9ba75ef4d3ea74113fb4ecd812c49c49268ef864d0ae49898d7:0`, `a398138d9c48bffcb138ea8dd1cb4abc3988b8ba3d293323f35bd278818240d6:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/327` · [페이지](https://poe2db.tw/kr/Herald_of_Ash)
- `spirit_gems:0` (Spirit) → `96c34a9abf92e9ba75ef4d3ea74113fb4ecd812c49c49268ef864d0ae49898d7:0`, `a398138d9c48bffcb138ea8dd1cb4abc3988b8ba3d293323f35bd278818240d6:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_spirit_gems.json) `/0` · [페이지](https://poe2db.tw/kr/Herald_of_Ash)

## 팝업 96c34a9abf92 · ko

전체 변형 ID: `96c34a9abf92e9ba75ef4d3ea74113fb4ecd812c49c49268ef864d0ae49898d7:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/0f4962ab24e50f6466ad4e41f2aa29397bb049024ef3233b1af8faeeaa132bb0) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/0f4962ab24e50f6466ad4e41f2aa29397bb049024ef3233b1af8faeeaa132bb0.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 요구 레벨, 지속시간.

수치 원문 자료 부재: 비용, 비용 배율, 점유, 속성 요구, 속도, 쿨다운. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

원문에 속성 요구 표기 없음. 게임상 힘·민첩·지능 요구치가 0이라는 뜻은 아닙니다.

### 효과·적용 조건

- **기본 / Main** — 활성화된 동안, 비-전령 공격으로 충분한 과잉살상 피해를 줘서 적을 처치하면 폭발을 일으켜 준 과잉살상 피해에 기반하여 주변의 적들을 점화시킵니다.
  근거: `block[6]`, `secDescrText`
- **버프** — 과잉살상 피해가 적의 최대 생명력의 20% 이상이면 주변 적들을 점화
  근거: `block[8]`, `explicitMod`
- **폭파** — 폭발 반경 1.2미터
  근거: `block[10]`, `explicitMod`
- **폭파** — 점화 지속시간 3초
  근거: `block[11]`, `explicitMod`
- **폭파** — 기본 점화 피해는 과잉살상 피해의 (16.67—23)%와 같음
  근거: `block[12]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 레벨: (1—20)
  근거: `block[3]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90)
  근거: `block[4]`, `requirements`
  요구사항 종류: 레벨 요구
- **기본 / Main** — 요구 사항: 모든 무도 무기
  근거: `block[5]`, `requirements`
  요구사항 종류: 무기 요구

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
- **기본 / Main** — 유지형, 효과 범위, 화염, 지속시간, 전령
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **폭파** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[13]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 재의 전령
  근거: `block[0]`, `itemName`
- **버프** — 버프
  근거: `block[7]`, `TextGem TitleBar`
- **폭파** — 폭파
  근거: `block[9]`, `TextGem TitleBar`

## 팝업 a398138d9c48 · ko

전체 변형 ID: `a398138d9c48bffcb138ea8dd1cb4abc3988b8ba3d293323f35bd278818240d6:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/35d56ddb9130f1bb1116fedfc58c13956c094a9f01ba4fa96ef57e5a7ae7f7d5) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/35d56ddb9130f1bb1116fedfc58c13956c094a9f01ba4fa96ef57e5a7ae7f7d5.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 점유, 요구 레벨, 속성 요구, 지속시간.

수치 원문 자료 부재: 비용, 비용 배율, 속도, 쿨다운. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 활성화된 동안, 비-전령 공격으로 충분한 과잉살상 피해를 줘서 적을 처치하면 폭발을 일으켜 준 과잉살상 피해에 기반하여 주변의 적들을 점화시킵니다.
  근거: `block[8]`, `secDescrText`
- **버프** — 과잉살상 피해가 적의 최대 생명력의 20% 이상이면 주변 적들을 점화
  근거: `block[10]`, `explicitMod`
- **폭파** — 폭발 반경 1.2미터
  근거: `block[12]`, `explicitMod`
- **폭파** — 점화 지속시간 3초
  근거: `block[13]`, `explicitMod`
- **폭파** — 기본 점화 피해는 과잉살상 피해의 (16.67—23)%와 같음
  근거: `block[14]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 4
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 점유: 30 정신력
  근거: `block[5]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—157) 힘
  근거: `block[6]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구
- **기본 / Main** — 요구 사항: 모든 무도 무기
  근거: `block[7]`, `requirements`
  요구사항 종류: 무기 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **폭파** — 기본 점화 피해는 과잉살상 피해의 (0—5)%와 같음
  근거: `block[15]`, `qualityMod`

### Gemling 추가 Quality

- **폭파** — 버프 시 화염 피해 (0—20)% 증가
  근거: `block[16]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 버프
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 유지형, 효과 범위, 화염, 지속시간, 전령
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **폭파** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[17]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 재의 전령
  근거: `block[0]`, `itemName`
- **버프** — 버프
  근거: `block[9]`, `TextGem TitleBar`
- **폭파** — 폭파
  근거: `block[11]`, `TextGem TitleBar`
