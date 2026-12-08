# 정전기 감전 / Static Shocks

분류: Support, Trigger 관련 (snapshot 태그) · slug: `static_shocks`

태그(출처 행 표시): 보조 [SupportGem], 주문 [Spell], 효과 범위 [AoESkill], 발동 [Trigger], 지속형 [Sustained], 번개 [Lightning], 지속시간 [DurationSkill]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `support_gems:483` (Support) → `0bd5ab7ef4f4294e7370d32ea094e5a2b0a9a570cb7d38b473a7c45406e2748c:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_support_gems.json) `/483` · [페이지](https://poe2db.tw/kr/Static_Shocks)

## 팝업 0bd5ab7ef4f4 · ko

전체 변형 ID: `0bd5ab7ef4f4294e7370d32ea094e5a2b0a9a570cb7d38b473a7c45406e2748c:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/f9fa8a4687dbf4eef19bf1ccff8fe4658edbcded9446a80042672726543f97cd) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/f9fa8a4687dbf4eef19bf1ccff8fe4658edbcded9446a80042672726543f97cd.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 속성 요구, 쿨다운, 지속시간.

수치 원문 자료 부재: 비용 배율, 점유, 요구 레벨. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 속도.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 적을 명중할 수 있는 스킬에 적용됩니다. 보조 대상 스킬 명중으로 적을 감전시키면 정전기 감전이 발동하여, 그 적이 주변의 적들에게 번개 피해의 파동을 내보냅니다.
  근거: `block[6]`, `secDescrText`
- **보조** — 보조 대상 스킬로 적을 감전시키면 정전기 감전 발동
  근거: `block[8]`, `explicitMod`
- **정전기 감전** — 대상에게 정전기 감전을 부착합니다. 정전기 감전은 대상과 주변 적들에게 고동치는 번개 피해를 방출합니다. 한 대상에게는 정전기 감전이 최대 1개 부착되어 있을 수 있습니다.
  근거: `block[16]`, `secDescrText`
- **정전기 감전** — (1—7)~(4—142) 번개 피해
  근거: `block[17]`, `explicitMod`
- **정전기 감전** — 감전 불가
  근거: `block[18]`, `explicitMod`
- **정전기 감전** — 정전기 감전이 영향을 받은 대상으로부터 3미터 내의 적을 대상으로 지정
  근거: `block[19]`, `explicitMod`
- **정전기 감전** — 정전기 감전 지속시간 4초
  근거: `block[20]`, `explicitMod`
- **정전기 감전** — 정전기 감전이 적 최대 6마리를 향해 파동
  근거: `block[21]`, `explicitMod`
- **정전기 감전** — 정전기 감전이 0.65초마다 파동
  근거: `block[22]`, `explicitMod`
- **정전기 감전** — 부착된 정전기 감전 최대치 5
  근거: `block[23]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 유형: 정전기 감전
  근거: `block[3]`, `property`
- **기본 / Main** — 등급: 3
  근거: `block[4]`, `property`
- **정전기 감전** — 레벨: (1—20)
  근거: `block[10]`, `hybridProperty`
- **정전기 감전** — 소모: 마나 0
  근거: `block[12]`, `hybridProperty`
- **정전기 감전** — 재사용 대기시간: 0.40 초 (3 Times)
  근거: `block[13]`, `hybridProperty`
- **정전기 감전** — 시전 속도: 즉시 시전
  근거: `block[14]`, `hybridProperty`
- **정전기 감전** — 치명타 명중 확률: 9.00%
  근거: `block[15]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 보조 요구사항: +5 지능
  근거: `block[5]`, `requirements`
  요구사항 종류: 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

- **정전기 감전** — 스킬 창에서 스킬의 보조 젬 홈에 삽입해서 젬의 효과를 해당 스킬에 적용합니다. 한 스킬에 동일한 유형의 보조 젬을 동시에 여러 개 삽입할 수 없습니다.
  근거: `block[24]`, `default fst-italic`

### 레벨 적용 조건

- **정전기 감전** — 이 스킬은 스킬이 장착되어 있는 젬의 레벨을 따릅니다.
  근거: `block[11]`, `hybridProperty`

### 일반 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 보조
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 주문, 효과 범위, 발동, 지속형, 번개, 지속시간
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 이름·제목·배경 원문

- **기본 / Main** — 정전기 감전
  근거: `block[0]`, `itemName`
- **보조** — 보조
  근거: `block[7]`, `TextGem TitleBar`
- **정전기 감전** — 정전기 감전
  근거: `block[9]`, `TextGem TitleBar`
