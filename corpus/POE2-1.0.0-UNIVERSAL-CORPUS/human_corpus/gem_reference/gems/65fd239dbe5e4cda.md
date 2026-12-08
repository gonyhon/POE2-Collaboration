# 혈액수정 / Haemocrystals

분류: Support, Trigger 관련 (snapshot 태그) · slug: `haemocrystals`

태그(출처 행 표시): 보조 [SupportGem], 공격 [Attack], 효과 범위 [AoESkill], 발동 [Trigger], 물리 [Physical]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `support_gems:105` (Support) → `4e92e46a141a9a0bf2e8c58d603d9ff6fb68a18aca9295bb13dd2ade39cd4923:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_support_gems.json) `/105` · [페이지](https://poe2db.tw/kr/Haemocrystals)

## 팝업 4e92e46a141a · ko

전체 변형 ID: `4e92e46a141a9a0bf2e8c58d603d9ff6fb68a18aca9295bb13dd2ade39cd4923:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/2fab2648e8fcd84e9d9173cb14457ca0df3c974b49ef91b9b0b3ba2b6cbb2ce3) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/2fab2648e8fcd84e9d9173cb14457ca0df3c974b49ef91b9b0b3ba2b6cbb2ce3.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 속성 요구.

수치 원문 자료 부재: 비용 배율, 점유, 요구 레벨, 속도, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 직접 사용하여 피해를 주는 명중을 유발하는 공격 스킬에 적용됩니다. 보조 대상 스킬이 명중 시 출혈을 소모하여 폭발하는 피가 든 수정을 생성하지만, 직접 출혈을 유발하지는 않습니다. 이미 출혈을 소모하는 스킬에는 적용되지 않습니다.
  근거: `block[6]`, `secDescrText`
- **보조** — 보조 대상 공격으로 출혈 유발 불가
  근거: `block[8]`, `explicitMod`
- **보조** — 보조 대상 스킬이 명중한 적에게 적용된 출혈을 소모하여 혈액수정 4개 생성
  근거: `block[9]`, `explicitMod`
- **보조** — 보조 대상 스킬이 가중된 출혈 소모 시 혈액수정 2개 추가 생성
  근거: `block[10]`, `explicitMod`
- **보조** — 활성화되는 혈액수정 최대 20개
  근거: `block[11]`, `explicitMod`
- **혈액수정** — 소모된 출혈의 예상 피해의 일정 비율에 따라 일정 범위 내에 물리 피해를 줍니다.
  근거: `block[14]`, `secDescrText`
- **혈액수정** — 출혈 유발 불가
  근거: `block[15]`, `explicitMod`
- **혈액수정** — 혈액수정 반경 1미터
  근거: `block[16]`, `explicitMod`
- **혈액수정** — 혈액수정이 1.5초 후 폭발
  근거: `block[17]`, `explicitMod`
- **혈액수정** — 소모한 출혈의 2.5미터 내에 혈액수정이 무작위로 생성됨
  근거: `block[18]`, `explicitMod`
- **혈액수정** — 혈액수정이 소모한 출혈의 예상되는 남은 피해의 8%와 동일한 피해를 줌
  근거: `block[19]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 유형: 혈액수정
  근거: `block[3]`, `property`
- **기본 / Main** — 등급: 3
  근거: `block[4]`, `property`
- **혈액수정** — 소모: 마나 0
  근거: `block[13]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 보조 요구사항: +5 힘
  근거: `block[5]`, `requirements`
  요구사항 종류: 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

- **혈액수정** — 스킬 창에서 스킬의 보조 젬 홈에 삽입해서 젬의 효과를 해당 스킬에 적용합니다. 한 스킬에 동일한 유형의 보조 젬을 동시에 여러 개 삽입할 수 없습니다.
  근거: `block[20]`, `default fst-italic`

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 보조
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 공격, 효과 범위, 발동, 물리
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 이름·제목·배경 원문

- **기본 / Main** — 혈액수정
  근거: `block[0]`, `itemName`
- **보조** — 보조
  근거: `block[7]`, `TextGem TitleBar`
- **혈액수정** — 혈액수정
  근거: `block[12]`, `TextGem TitleBar`
