# 뼈 폭풍 / Bonestorm

분류: Active Skill · slug: `bonestorm`

태그(출처 행 표시): 주문 [Spell], 효과 범위 [AoESkill], 투사체 [Projectile], 물리 [Physical], 집중 유지 [Channelling]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:155` (Active Skill) → `d5ab4e294199b2687e3c117f65b84391045f59a3fe66a7558575ac8573d409e4:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/155` · [페이지](https://poe2db.tw/kr/Bonestorm)

## 팝업 d5ab4e294199 · ko

전체 변형 ID: `d5ab4e294199b2687e3c117f65b84391045f59a3fe66a7558575ac8573d409e4:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/b6f2a6158d67aec22e3153aa57d9c47349a3cce9297cbd405816785162db766f) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/b6f2a6158d67aec22e3153aa57d9c47349a3cce9297cbd405816785162db766f.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 속도.

수치 원문 자료 부재: 비용 배율, 점유, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 집중을 유지하여 공중에 뼈 가시 무리를 생성한 후 적들을 향해 발사하고 폭발시킵니다. 파편은 명중한 적을 꿰뚫고, 해당 대상에 대한 다음 공격 명중 시 추가 피해를 줍니다. 권능 충전을 소모하면 더 큰 폭발을 일으킵니다.
  근거: `block[10]`, `secDescrText`
- **투사체** — (4—116)~(7—175) 물리 피해
  근거: `block[12]`, `explicitMod`
- **투사체** — 꿰뚫기 강도 200% 증폭
  근거: `block[13]`, `explicitMod`
- **투사체** — 주문 명중 시 적 꿰뚫음
  근거: `block[14]`, `explicitMod`
- **투사체** — 투사체 +1개 발사
  근거: `block[15]`, `explicitMod`
- **투사체** — 시전 속도 속성이 이 스킬의 비용에도 영향을 줌
  근거: `block[16]`, `explicitMod`
- **투사체** — 투사체 최대 20개 발사
  근거: `block[17]`, `explicitMod`
- **폭파** — (3—89)~(5—134) 물리 피해
  근거: `block[21]`, `explicitMod`
- **폭파** — 꿰뚫기 강도 200% 증폭
  근거: `block[22]`, `explicitMod`
- **폭파** — 주문 명중 시 적 꿰뚫음
  근거: `block[23]`, `explicitMod`
- **폭파** — 시전 속도 속성이 이 스킬의 비용에도 영향을 줌
  근거: `block[24]`, `explicitMod`
- **폭파** — 폭발 반경 0.5미터
  근거: `block[25]`, `explicitMod`
- **폭파** — 소모한 권능 충전 하나당 효과 범위 40% 증폭
  근거: `block[26]`, `explicitMod`
- **폭파** — 권능 충전을 소모한 경우 폭발 반경 +0.7미터
  근거: `block[27]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 5
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 1초당 마나 (5.92—60.57)
  근거: `block[5]`, `property`
- **기본 / Main** — 시전 속도: 0.12 초
  근거: `block[6]`, `property`
- **기본 / Main** — 치명타 명중 확률: 15.00%
  근거: `block[7]`, `property`
- **기본 / Main** — 투사체 속도: 27 metres per Second
  근거: `block[8]`, `property`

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

- **투사체** — 시전 속도 (0—10)% 증폭
  근거: `block[18]`, `qualityMod`

### Gemling 추가 Quality

- **투사체** — 사용 시 (0—20)% 확률로 충전을 소모하지 않음
  근거: `block[19]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 주문
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 투사체, 물리, 집중 유지
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **폭파** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[28]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 뼈 폭풍
  근거: `block[0]`, `itemName`
- **투사체** — 투사체
  근거: `block[11]`, `TextGem TitleBar`
- **폭파** — 폭파
  근거: `block[20]`, `TextGem TitleBar`
