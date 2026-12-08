# 몸부림치는 덩굴 / Thrashing Vines

분류: Active Skill · slug: `thrashing_vines`

태그(출처 행 표시): 주문 [Spell], 효과 범위 [AoESkill], 지속형 [Sustained], 물리 [Physical], 지속시간 [DurationSkill], 식물 [Plant]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:404` (Active Skill) → `627a51f5d7ed60991def6e9d753bef18a44b12978e772ffc63858587ae86a14e:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/404` · [페이지](https://poe2db.tw/kr/Thrashing_Vines)

## 팝업 627a51f5d7ed · ko

전체 변형 ID: `627a51f5d7ed60991def6e9d753bef18a44b12978e772ffc63858587ae86a14e:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/31f44f83ca3c199c0be826b3b8feeac90d231bf20b93a0f1242ae91b8c0f437b) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/31f44f83ca3c199c0be826b3b8feeac90d231bf20b93a0f1242ae91b8c0f437b.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 속도, 지속시간.

수치 원문 자료 부재: 비용 배율, 점유, 쿨다운. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 거대 덩굴의 성장을 촉진합니다. 덩굴은 대상 범위 내에서 무작위로 자라나고 바닥을 깔아뭉갠 후 물러나며, 가능하면 주위 적들을 대상으로 지정합니다.
  근거: `block[9]`, `secDescrText`
- **기본 / Main** — (5—151)~(8—226) 물리 피해
  근거: `block[10]`, `explicitMod`
- **기본 / Main** — 덩굴 길이 2.5미터
  근거: `block[11]`, `explicitMod`
- **기본 / Main** — 덩굴 성장 범위 반경 4미터
  근거: `block[12]`, `explicitMod`
- **기본 / Main** — 과성장한 덩굴의 크기 50% 증폭
  근거: `block[13]`, `explicitMod`
- **기본 / Main** — 덩굴 성장 사이의 시간이 이 스킬의 시전 시간의 50%
  근거: `block[14]`, `explicitMod`
- **기본 / Main** — 덩굴 성장 범위 1개로 제한
  근거: `block[15]`, `explicitMod`
- **기본 / Main** — 덩굴 성장 지속시간 8초
  근거: `block[16]`, `explicitMod`
- **기본 / Main** — 과성장한 덩굴이 주는 피해 50% 증폭
  근거: `block[17]`, `explicitMod`
- **기본 / Main** — 덩굴이 주변 대상들을 바라보고 성장함, 각 대상에 0.5초마다 한 번만 성장
  근거: `block[18]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 9
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 마나 (14—152)
  근거: `block[5]`, `property`
- **기본 / Main** — 시전 속도: 1.00 초
  근거: `block[6]`, `property`
- **기본 / Main** — 치명타 명중 확률: 10.00%
  근거: `block[7]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—86) 힘, (4—86) 지능
  근거: `block[8]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **기본 / Main** — 덩굴 길이 (0—0.5)미터
  근거: `block[19]`, `qualityMod`

### Gemling 추가 Quality

- **기본 / Main** — 명중 시 (0—30)%의 확률로 적 꿰뚫음
  근거: `block[20]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 주문
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 지속형, 물리, 지속시간, 식물
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **기본 / Main** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[21]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 몸부림치는 덩굴
  근거: `block[0]`, `itemName`
