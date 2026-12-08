# 야생의 기원 / Feral Invocation

분류: Active Skill, Spirit, Meta (명시적 snapshot 태그) · slug: `feral_invocation`

태그(출처 행 표시): 버프 [Buff], 유지형 [Persistent], 기원 [Invocation], 메타 [Meta]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:424` (Active Skill) → `fa4e7b10bacf76de518a258c2cd53b18c119ef2f0f168d31af0707bf909405f0:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/424` · [페이지](https://poe2db.tw/kr/Feral_Invocation)
- `spirit_gems:50` (Spirit) → `fa4e7b10bacf76de518a258c2cd53b18c119ef2f0f168d31af0707bf909405f0:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_spirit_gems.json) `/50` · [페이지](https://poe2db.tw/kr/Feral_Invocation)

## 팝업 fa4e7b10bacf · ko

전체 변형 ID: `fa4e7b10bacf76de518a258c2cd53b18c119ef2f0f168d31af0707bf909405f0:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/b334dccc78e78478f3243472f417a01aa321b7bcea0b732d1d340264a364ea7f) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/b334dccc78e78478f3243472f417a01aa321b7bcea0b732d1d340264a364ea7f.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 점유, 요구 레벨, 속성 요구, 쿨다운.

수치 원문 자료 부재: 피해, 비용 배율, 속도, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 비용.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 활성화된 동안, 플레이어가 마나를 사용하면 에너지를 얻습니다. 에너지를 충분히 모았을 때 기원을 다시 사용하면 에너지를 소모하여 장착된 형태 변환 공격으로 한 번 공격하는 상을 생성합니다. 에너지가 충분한 경우 상이 여러 개 생성됩니다.
  근거: `block[9]`, `secDescrText`
- **야생의 기원** — 에너지 획득량 (0—57)% 증가
  근거: `block[11]`, `explicitMod`
- **야생의 기원** — 사용한 마나 20당 에너지 1 획득
  근거: `block[12]`, `explicitMod`
- **야생의 기원** — 최대 에너지 500
  근거: `block[13]`, `explicitMod`
- **보조** — 장착된 공격이 기본 스킬 공격 시간 0.1초당 에너지를 10 소모하여 상 생성
  근거: `block[17]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 14
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 점유: 60 정신력
  근거: `block[5]`, `property`
- **기본 / Main** — 재사용 대기시간: 0.20 초
  근거: `block[6]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—86) 힘, (4—86) 지능
  근거: `block[7]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구
- **기본 / Main** — 요구 사항: 부적
  근거: `block[8]`, `requirements`
  요구사항 종류: 무기 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **야생의 기원** — 에너지 획득량 (0—20)% 증가
  근거: `block[14]`, `qualityMod`

### Gemling 추가 Quality

- **야생의 기원** — 점유 효율 (0—40)% 증가
  근거: `block[15]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 버프
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 유지형, 기원, 메타
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **보조** — 스킬 창에서 이 메타 젬의 홈에 스킬 젬을 하나 이상 삽입하십시오. 삽입한 스킬은 메타 젬의 효과에 통합됩니다.
  근거: `block[18]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 야생의 기원
  근거: `block[0]`, `itemName`
- **야생의 기원** — 야생의 기원
  근거: `block[10]`, `TextGem TitleBar`
- **보조** — 보조
  근거: `block[16]`, `TextGem TitleBar`
