# 루잔의 광분 / Ruzhan's Fury

분류: Active Skill · slug: `ruzhans_fury`

태그(출처 행 표시): 명령 [Command], 효과 범위 [AoESkill], 투사체 [Projectile], 화염 [Fire]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:205` (Active Skill) → `710f656b26f4b755454d9ab9f5040ec5cdbc3aa4d488ad9d2752014ea9ebed62:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/205` · [페이지](https://poe2db.tw/kr/Ruzhans_Fury)

## 팝업 710f656b26f4 · ko

전체 변형 ID: `710f656b26f4b755454d9ab9f5040ec5cdbc3aa4d488ad9d2752014ea9ebed62:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/4a96bcc0d61815049119a179bc9485f36689a8c807f8672a41833dd63d80d23a) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/4a96bcc0d61815049119a179bc9485f36689a8c807f8672a41833dd63d80d23a.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속도, 쿨다운.

수치 원문 자료 부재: 비용 배율, 점유, 속성 요구, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

원문에 속성 요구 표기 없음. 게임상 힘·민첩·지능 요구치가 0이라는 뜻은 아닙니다.

### 효과·적용 조건

- **투사체** — 루잔에게 명령하여 타오르는 불씨의 포화를 두 개 생성하여 전방으로 발사합니다. 불씨는 충돌 시 폭발하며 주문 피해를 줍니다.
  근거: `block[12]`, `secDescrText`
- **투사체** — 3~4 화염 피해
  근거: `block[13]`, `explicitMod`
- **투사체** — 이동 불가 상태의 적에게 주는 피해 60% 증폭
  근거: `block[14]`, `explicitMod`
- **투사체** — 투사체 20개 발사
  근거: `block[15]`, `explicitMod`
- **폭파** — 이동 불가 상태의 적에게 주는 피해 60% 증폭
  근거: `block[18]`, `explicitMod`
- **폭파** — 불씨 폭발 반경 0.9미터
  근거: `block[19]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 레벨: (1—20)
  근거: `block[3]`, `property`
- **기본 / Main** — 소모: 마나 (4—41)
  근거: `block[4]`, `property`
- **투사체** — 재사용 대기시간: 7.00 초
  근거: `block[8]`, `hybridProperty`
- **투사체** — 시전 속도: 2.30 초
  근거: `block[9]`, `hybridProperty`
- **투사체** — 치명타 명중 확률: 7.00%
  근거: `block[10]`, `hybridProperty`
- **투사체** — 투사체 속도: 30 metres per Second
  근거: `block[11]`, `hybridProperty`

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

- **투사체** — 투사체 +(0—4)개 발사
  근거: `block[16]`, `qualityMod`

### Gemling 추가 Quality

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 팝업 태그

- **기본 / Main** — 명령
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 투사체, 화염
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **폭파** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[20]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 루잔의 광분
  근거: `block[0]`, `itemName`
- **숨겨짐** — 숨겨짐
  근거: `block[6]`, `TextGem TitleBar`
- **투사체** — 투사체
  근거: `block[7]`, `TextGem TitleBar`
- **폭파** — 폭파
  근거: `block[17]`, `TextGem TitleBar`
