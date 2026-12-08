# 영구 결빙 볼트 / Permafrost Bolts

분류: Active Skill · slug: `permafrost_bolts`

태그(출처 행 표시): 공격 [Attack], 효과 범위 [AoESkill], 탄약 [Ammunition], 투사체 [Projectile], 냉기 [Cold], 합쳐짐 [Merging]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:350` (Active Skill) → `fd0ecc134bb0b1d91b0bca1bb499df8f36f0a0e433c8b603acc8f13bf29cd6e4:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/350` · [페이지](https://poe2db.tw/kr/Permafrost_Bolts)

## 팝업 fd0ecc134bb0 · ko

전체 변형 ID: `fd0ecc134bb0b1d91b0bca1bb499df8f36f0a0e433c8b603acc8f13bf29cd6e4:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/cf8f78d9601a4b0c4a8e81822c1b8cdd20b562949c1106c1d62ad6f89c9f9727) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/cf8f78d9601a4b0c4a8e81822c1b8cdd20b562949c1106c1d62ad6f89c9f9727.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 속도.

수치 원문 자료 부재: 비용 배율, 점유, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 날아가면서 파편이 되어 명중한 적들과 마지막 대상 뒤쪽 작은 부채꼴 범위에 피해를 주는 얼음 볼트를 석궁에 장전합니다. 볼트를 감싼 얼음장이 매우 강력하게 적을 동결시킵니다. 이 파편들은 합쳐질 수 있습니다.
  근거: `block[8]`, `secDescrText`
- **탄약** — 탄창 1개당 장전되는 볼트 +1개
  근거: `block[10]`, `explicitMod`
- **투사체** — 날아가면서 파편이 되는 얼음 볼트를 발사하여 명중한 적들과 마지막 대상 뒤쪽 작은 부채꼴 범위에 피해를 줍니다. 볼트를 감싼 얼음장이 매우 강력하게 적을 동결시킵니다. 이 파편들은 합쳐질 수 있습니다.
  근거: `block[16]`, `secDescrText`
- **투사체** — 물리 피해의 80%를 냉기 피해로 전환
  근거: `block[17]`, `explicitMod`
- **투사체** — 대상 (2—4)개 관통
  근거: `block[18]`, `explicitMod`
- **투사체** — 유발하는 냉각의 강도 (200—504)% 증폭
  근거: `block[19]`, `explicitMod`
- **투사체** — 동결 축적 (200—504)% 증폭
  근거: `block[20]`, `explicitMod`
- **투사체** — 볼트가 충돌 시 산산조각 나며 2.7미터의 부채꼴 범위 내에 피해를 줌
  근거: `block[21]`, `explicitMod`
- **투사체** — 확산 사격 1회당 볼트 10개 발사
  근거: `block[22]`, `explicitMod`
- **숨겨짐** — 물리 피해의 80%를 냉기 피해로 전환
  근거: `block[25]`, `explicitMod`
- **숨겨짐** — 볼트가 충돌 시 산산조각 나며 2.7미터의 부채꼴 범위 내에 피해를 줌
  근거: `block[26]`, `explicitMod`
- **숨겨짐** — 확산 사격 1회당 볼트 10개 발사
  근거: `block[27]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 1
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 마나 (6—44)
  근거: `block[5]`, `property`
- **투사체** — 소모: 마나 0
  근거: `block[13]`, `hybridProperty`
- **투사체** — 공격 피해: 기본 수치의 (17—49)%
  근거: `block[14]`, `hybridProperty`
- **투사체** — 투사체 속도: 28 metres per Second
  근거: `block[15]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—86) 힘, (4—86) 민첩
  근거: `block[6]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구
- **기본 / Main** — 요구 사항: 쇠뇌
  근거: `block[7]`, `requirements`
  요구사항 종류: 무기 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **투사체** — 확산 사격 1회당 볼트 (0—2)개 발사
  근거: `block[23]`, `qualityMod`

### Gemling 추가 Quality

- **탄약** — 재장전 속도 (0—100)% 증폭
  근거: `block[11]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 공격
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 탄약, 투사체, 냉기, 합쳐짐
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **숨겨짐** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[28]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 영구 결빙 볼트
  근거: `block[0]`, `itemName`
- **탄약** — 탄약
  근거: `block[9]`, `TextGem TitleBar`
- **투사체** — 투사체
  근거: `block[12]`, `TextGem TitleBar`
- **숨겨짐** — 숨겨짐
  근거: `block[24]`, `TextGem TitleBar`
