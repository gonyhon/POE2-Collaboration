# 압도적인 존재감 / Overwhelming Presence

분류: Active Skill, Spirit · slug: `overwhelming_presence`

태그(출처 행 표시): 버프 [Buff], 유지형 [Persistent], 오라 [Aura]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:18` (Active Skill) → `ef2d1a65cdff6bdefe6aaf6fedf867b18c1a4ad0b5338df8dfa2828dfd12e2e7:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/18` · [페이지](https://poe2db.tw/kr/Overwhelming_Presence)
- `spirit_gems:4` (Spirit) → `ef2d1a65cdff6bdefe6aaf6fedf867b18c1a4ad0b5338df8dfa2828dfd12e2e7:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_spirit_gems.json) `/4` · [페이지](https://poe2db.tw/kr/Overwhelming_Presence)

## 팝업 ef2d1a65cdff · ko

전체 변형 ID: `ef2d1a65cdff6bdefe6aaf6fedf867b18c1a4ad0b5338df8dfa2828dfd12e2e7:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/dda3979e67d005b7e020ca21fdeeaced708b0d0d11f476530ac2c89992b641f9) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/dda3979e67d005b7e020ca21fdeeaced708b0d0d11f476530ac2c89992b641f9.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 점유, 요구 레벨, 속성 요구.

수치 원문 자료 부재: 피해, 비용, 비용 배율, 속도, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 활성화된 동안 접근해 있는 적들에게 기절 및 원소 상태 이상이 더 쉽게 유발되도록 하는 오라를 방출합니다.
  근거: `block[7]`, `secDescrText`
- **기본 / Main** — 접근해 있는 적들의 원소 상태 이상 한계치 (15—24)% 감소
  근거: `block[8]`, `explicitMod`
- **기본 / Main** — 접근해 있는 적들의 기절 한계치 (15—25)% 감소
  근거: `block[9]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 8
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 점유: 30 정신력
  근거: `block[5]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—157) 힘
  근거: `block[6]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **기본 / Main** — 오라 강도 (0—15)% 증가
  근거: `block[10]`, `qualityMod`

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 버프
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 유지형, 오라
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **기본 / Main** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[11]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 압도적인 존재감
  근거: `block[0]`, `itemName`
