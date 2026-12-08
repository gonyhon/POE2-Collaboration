# 점화 시 시전 / Cast on Ignite

분류: Active Skill, Meta (명시적 snapshot 태그), Trigger 관련 (snapshot 태그) · slug: `cast_on_ignite`

태그(출처 행 표시): 버프 [Buff], 유지형 [Persistent], 발동 [Trigger], 화염 [Fire], 메타 [Meta]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:89` (Active Skill) → `191d5ca453a2ce78a2b13ecaa15a02973f16c75e88005fed94453d9ff98a31da:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/89` · [페이지](https://poe2db.tw/kr/Cast_on_Ignite)

## 팝업 191d5ca453a2 · ko

전체 변형 ID: `191d5ca453a2ce78a2b13ecaa15a02973f16c75e88005fed94453d9ff98a31da:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/037920db89c7b69867f0d01cc8c776a6dc981fffa3d1a21ccca8404c7374863e) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/037920db89c7b69867f0d01cc8c776a6dc981fffa3d1a21ccca8404c7374863e.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 점유, 요구 레벨, 속성 요구, 속도.

수치 원문 자료 부재: 피해, 비용, 비용 배율, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 활성화된 동안 적을 점화시키면 에너지를 얻고, 에너지가 최대에 도달하면 장착된 주문을 발동합니다.
  근거: `block[6]`, `secDescrText`
- **점화 시 시전** — 플레이어가 스킬 명중으로 점화시킨 적들의 위세 하나당 에너지 2 획득, 적에게 점화로 준 상태 이상 한계치의 비율에 따라 조정됨
  근거: `block[8]`, `explicitMod`
- **점화 시 시전** — 에너지 획득량 (0—57)% 증가
  근거: `block[9]`, `explicitMod`
- **점화 시 시전** — 장착된 모든 주문을 발동하고 최대 에너지 도달 시 모든 에너지 상실
  근거: `block[10]`, `explicitMod`
- **보조** — 장착된 주문의 기본 시전 시간 0.1초당 최대 에너지 10 보유
  근거: `block[13]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 레벨: (1—20)
  근거: `block[3]`, `property`
- **기본 / Main** — 점유: 60 정신력
  근거: `block[4]`, `property`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—157) 지능
  근거: `block[5]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **점화 시 시전** — 에너지 획득량 (0—15)% 증가
  근거: `block[11]`, `qualityMod`

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 버프
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 유지형, 발동, 화염, 메타
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **보조** — 스킬 창에서 이 메타 젬의 홈에 스킬 젬을 하나 이상 삽입하십시오. 삽입한 스킬은 메타 젬의 효과에 통합됩니다.
  근거: `block[14]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 점화 시 시전
  근거: `block[0]`, `itemName`
- **점화 시 시전** — 점화 시 시전
  근거: `block[7]`, `TextGem TitleBar`
- **보조** — 보조
  근거: `block[12]`, `TextGem TitleBar`
