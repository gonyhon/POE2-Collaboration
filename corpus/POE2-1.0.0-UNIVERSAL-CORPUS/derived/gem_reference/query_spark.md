검색: spark · 1개 그룹 중 1개 표시

# 전기불꽃 / Spark

분류: Active Skill, Trigger 관련 (snapshot 태그) · slug: `spark`

태그(출처 행 표시): 주문 [Spell], 투사체 [Projectile], 발동 [Trigger], 번개 [Lightning], 냉기 [Cold], 지속시간 [DurationSkill], 반복 가능 [Repeat]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:128` (Active Skill) → `7911c291b19e1b505ae5b5c17577ed1b3014674c3561d292b4f6f9c8ea21c861:0`, `c079fd6cca86ce7b3400271db6070400f91a88e273492090ce97ac7b9b20eaf0:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/128` · [페이지](https://poe2db.tw/kr/Spark)
- `skill_gems:137` (Active Skill) → `7911c291b19e1b505ae5b5c17577ed1b3014674c3561d292b4f6f9c8ea21c861:0`, `c079fd6cca86ce7b3400271db6070400f91a88e273492090ce97ac7b9b20eaf0:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/137` · [페이지](https://poe2db.tw/kr/Spark)

## 팝업 7911c291b19e · ko

전체 변형 ID: `7911c291b19e1b505ae5b5c17577ed1b3014674c3561d292b4f6f9c8ea21c861:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/c7a14199353ca505fb7cb6e6e33ad8bc0bfdb5768f88fe22ab9cc1a7355bc273) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/c7a14199353ca505fb7cb6e6e33ad8bc0bfdb5768f88fe22ab9cc1a7355bc273.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 속도, 지속시간.

수치 원문 자료 부재: 비용 배율, 점유, 쿨다운. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 적에게 명중하거나 만료될 때까지 천방지축으로 움직이는 전기불꽃 분사 투사체를 날립니다. 냉기 주입을 소모하여 전기불꽃 여러 개를 나선형으로 발사할 수 있습니다. 가능하면 냉기 주입을 소모해서 원형으로 여러 개의 전기불꽃을 발사합니다.
  근거: `block[10]`, `secDescrText`
- **기본** — (1—11)~(10—216) 번개 피해
  근거: `block[12]`, `explicitMod`
- **기본** — 투사체 (4—9)개 발사
  근거: `block[13]`, `explicitMod`
- **기본** — 투사체 지속시간 2초
  근거: `block[14]`, `explicitMod`
- **기본** — 동시에 발사된 투사체가 동일한 대상에게 0.66초마다 최대 1번 명중 가능
  근거: `block[15]`, `explicitMod`
- **냉기 주입** — (7—207)~(11—310) 냉기 피해
  근거: `block[20]`, `explicitMod`
- **냉기 주입** — (1—13)~(10—245) 번개 피해
  근거: `block[21]`, `explicitMod`
- **냉기 주입** — 원형으로 투사체 (12—16)개 발사
  근거: `block[22]`, `explicitMod`
- **냉기 주입** — 투사체 지속시간 2초
  근거: `block[23]`, `explicitMod`
- **냉기 주입** — 시전 시간 +0.5초
  근거: `block[24]`, `explicitMod`
- **냉기 주입** — 동시에 발사된 투사체가 동일한 대상에게 0.66초마다 최대 1번 명중 가능
  근거: `block[25]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 1
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 마나 (5—56)
  근거: `block[5]`, `property`
- **기본 / Main** — 시전 속도: 0.70 초
  근거: `block[6]`, `property`
- **기본 / Main** — 치명타 명중 확률: 9.00%
  근거: `block[7]`, `property`
- **기본 / Main** — 투사체 속도: 10 metres per Second
  근거: `block[8]`, `property`
- **냉기 주입** — 치명타 명중 확률: 11.00%
  근거: `block[19]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—157) 지능
  근거: `block[9]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **기본** — 투사체 속도 (0—30)% 증가
  근거: `block[16]`, `qualityMod`

### Gemling 추가 Quality

- **기본** — 투사체 +(0—4)개 발사
  근거: `block[17]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 주문
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 투사체, 번개, 지속시간, 반복 가능
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **냉기 주입** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[26]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 전기불꽃
  근거: `block[0]`, `itemName`
- **기본** — 기본
  근거: `block[11]`, `TextGem TitleBar`
- **냉기 주입** — 냉기 주입
  근거: `block[18]`, `TextGem TitleBar`

## 팝업 c079fd6cca86 · ko

전체 변형 ID: `c079fd6cca86ce7b3400271db6070400f91a88e273492090ce97ac7b9b20eaf0:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/227e9e1300aaddc284ff3163597bcb5689bd261dd86b6f307a956a076236d2f1) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/227e9e1300aaddc284ff3163597bcb5689bd261dd86b6f307a956a076236d2f1.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 속도, 지속시간.

수치 원문 자료 부재: 비용 배율, 점유, 쿨다운. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 적에게 명중하거나 만료될 때까지 천방지축으로 움직이는 전기불꽃 분사 투사체를 날립니다. 냉기 주입을 소모하여 전기불꽃 여러 개를 나선형으로 발사할 수 있습니다. 가능하면 냉기 주입을 소모해서 원형으로 여러 개의 전기불꽃을 발사합니다.
  근거: `block[9]`, `secDescrText`
- **전기불꽃** — (1—11)~(10—216) 번개 피해
  근거: `block[11]`, `explicitMod`
- **전기불꽃** — 투사체 (4—9)개 발사
  근거: `block[12]`, `explicitMod`
- **전기불꽃** — 투사체 지속시간 2초
  근거: `block[13]`, `explicitMod`
- **전기불꽃** — 동시에 발사된 투사체가 동일한 대상에게 0.66초마다 최대 1번 명중 가능
  근거: `block[14]`, `explicitMod`
- **냉기 주입** — (7—207)~(11—310) 냉기 피해
  근거: `block[18]`, `explicitMod`
- **냉기 주입** — (1—13)~(10—245) 번개 피해
  근거: `block[19]`, `explicitMod`
- **냉기 주입** — 원형으로 투사체 (12—16)개 발사
  근거: `block[20]`, `explicitMod`
- **냉기 주입** — 투사체 지속시간 2초
  근거: `block[21]`, `explicitMod`
- **냉기 주입** — 시전 시간 +0.5초
  근거: `block[22]`, `explicitMod`
- **냉기 주입** — 동시에 발사된 투사체가 동일한 대상에게 0.66초마다 최대 1번 명중 가능
  근거: `block[23]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 레벨: (1—20)
  근거: `block[3]`, `property`
- **기본 / Main** — 소모: 마나 (5—56)
  근거: `block[4]`, `property`
- **기본 / Main** — 시전 속도: 0.70 초
  근거: `block[5]`, `property`
- **기본 / Main** — 치명타 명중 확률: 9.00%
  근거: `block[6]`, `property`
- **기본 / Main** — 투사체 속도: 10 metres per Second
  근거: `block[7]`, `property`
- **냉기 주입** — 치명타 명중 확률: 11.00%
  근거: `block[17]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—157) 지능
  근거: `block[8]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **전기불꽃** — 투사체 속도 (0—30)% 증가
  근거: `block[15]`, `qualityMod`

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 주문
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 투사체, 발동, 번개, 냉기, 지속시간, 반복 가능
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **냉기 주입** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[24]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 전기불꽃
  근거: `block[0]`, `itemName`
- **전기불꽃** — 전기불꽃
  근거: `block[10]`, `TextGem TitleBar`
- **냉기 주입** — 냉기 주입
  근거: `block[16]`, `TextGem TitleBar`
