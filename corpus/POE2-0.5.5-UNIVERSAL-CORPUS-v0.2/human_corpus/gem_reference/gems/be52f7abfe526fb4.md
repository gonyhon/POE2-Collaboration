# 켈라리의 심판 / Kelari's Judgment

분류: Active Skill · slug: `kelaris_judgment`

태그(출처 행 표시): 명령 [Command], 효과 범위 [AoESkill], 물리 [Physical], 집중 유지 [Channelling]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:208` (Active Skill) → `2b4f3686912a3e111f5793a3f246bdef1281c0655cce28ae3ef5a871f3c29ce8:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/208` · [페이지](https://poe2db.tw/kr/Kelaris_Judgment)

## 팝업 2b4f3686912a · ko

전체 변형 ID: `2b4f3686912a3e111f5793a3f246bdef1281c0655cce28ae3ef5a871f3c29ce8:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/584aeeda5da59518c37dbeda292244cb376d2286e76de22fe391b2a8b1d67c77) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/584aeeda5da59518c37dbeda292244cb376d2286e76de22fe391b2a8b1d67c77.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속도, 쿨다운.

수치 원문 자료 부재: 비용 배율, 점유, 속성 요구, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

원문에 속성 요구 표기 없음. 게임상 힘·민첩·지능 요구치가 0이라는 뜻은 아닙니다.

### 효과·적용 조건

- **켈라리의 심판** — 집중을 유지하며 켈라리에게 함께 집중 유지하라고 명령하여, 목표 지점 위에 걸려 있는 칼날을 생성합니다. 집중 유지를 오래 할수록 켈라리가 칼날을 많이 생성합니다. 집중을 중단하면 켈라리의 칼날이 바닥에 내리꽂히며 주문 피해를 주는 충격파를 생성합니다.
  근거: `block[11]`, `secDescrText`
- **켈라리의 심판** — 15~23 물리 피해
  근거: `block[12]`, `explicitMod`
- **켈라리의 심판** — 기절 축적 100% 감폭
  근거: `block[13]`, `explicitMod`
- **켈라리의 심판** — 충격파 길이 3.5미터
  근거: `block[14]`, `explicitMod`
- **켈라리의 심판** — 명중 시 추가 치명타 약화 4 유발
  근거: `block[15]`, `explicitMod`
- **켈라리의 심판** — 단계 하나당 효과 범위 25% 증폭
  근거: `block[16]`, `explicitMod`
- **켈라리의 심판** — 단계마다 명중 피해 125% 증폭
  근거: `block[17]`, `explicitMod`
- **켈라리의 심판** — 최대 4단계
  근거: `block[18]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 레벨: (1—20)
  근거: `block[3]`, `property`
- **기본 / Main** — 소모: 1초당 마나 (3.87—39.52)
  근거: `block[4]`, `property`
- **켈라리의 심판** — 재사용 대기시간: 12.00 초
  근거: `block[8]`, `hybridProperty`
- **켈라리의 심판** — 시전 속도: 0.50 초
  근거: `block[9]`, `hybridProperty`
- **켈라리의 심판** — 치명타 명중 확률: 15.00%
  근거: `block[10]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90)
  근거: `block[5]`, `requirements`
  요구사항 종류: 레벨 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **켈라리의 심판** — 명중 시 추가 치명타 약화 (0—2) 유발
  근거: `block[19]`, `qualityMod`

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 명령
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 물리, 집중 유지
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **켈라리의 심판** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[20]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 켈라리의 심판
  근거: `block[0]`, `itemName`
- **숨겨짐** — 숨겨짐
  근거: `block[6]`, `TextGem TitleBar`
- **켈라리의 심판** — 켈라리의 심판
  근거: `block[7]`, `TextGem TitleBar`
