# 공성 폭포 / Siege Cascade

분류: Active Skill · slug: `siege_cascade`

태그(출처 행 표시): 공격 [Attack], 효과 범위 [AoESkill], 탄약 [Ammunition], 투사체 [Projectile], 지속형 [Sustained]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:417` (Active Skill) → `659cb8642d6b30e2842acdd0babf26ff88fcdbaecad055cdff68d52700192c6a:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/417` · [페이지](https://poe2db.tw/kr/Siege_Cascade)

## 팝업 659cb8642d6b · ko

전체 변형 ID: `659cb8642d6b30e2842acdd0babf26ff88fcdbaecad055cdff68d52700192c6a:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/0b1894f056eeaae1bebd7e49e952ffd98614d4c24c08c20e12653f49958e7bbf) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/0b1894f056eeaae1bebd7e49e952ffd98614d4c24c08c20e12653f49958e7bbf.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 속도.

수치 원문 자료 부재: 비용 배율, 점유, 쿨다운, 지속시간. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 적을 추적하는 탄두를 석궁에 장전하고 공중으로 발사하여 대상 지역 내 모든 적 근처에 볼트를 떨어뜨립니다. 이 볼트는 지면에 박히고 잠시 후 폭발합니다.
  근거: `block[8]`, `secDescrText`
- **탄약** — 재장전 속도 30% 감폭
  근거: `block[10]`, `explicitMod`
- **탄약** — 탄창 1개당 장전되는 볼트 +1개
  근거: `block[11]`, `explicitMod`
- **충격** — 공중을 조준하고 적을 추적하는 탄두를 발사하여 대상 지역 내 모든 적 근처에 볼트를 떨어뜨립니다. 이 볼트는 지면에 박히고 잠시 후 폭발합니다.
  근거: `block[18]`, `secDescrText`
- **충격** — 이동 불가 상태의 적에게 주는 피해 100% 증폭
  근거: `block[19]`, `explicitMod`
- **충격** — 투사체 +1개 발사
  근거: `block[20]`, `explicitMod`
- **충격** — 4미터 반경 내의 모든 적에게 볼트 발사
  근거: `block[21]`, `explicitMod`
- **충격** — 번개 폭발 반경 0.4미터
  근거: `block[22]`, `explicitMod`
- **폭파** — 이동 불가 상태의 적에게 주는 피해 100% 증폭
  근거: `block[26]`, `explicitMod`
- **폭파** — 투사체 +1개 발사
  근거: `block[27]`, `explicitMod`
- **폭파** — 4미터 반경 내의 모든 적에게 볼트 발사
  근거: `block[28]`, `explicitMod`
- **폭파** — 번개 폭발 반경 0.8미터
  근거: `block[29]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 13
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 마나 (12—81)
  근거: `block[5]`, `property`
- **충격** — 소모: 마나 0
  근거: `block[14]`, `hybridProperty`
- **충격** — 공격 속도: 기본 수치의 75%
  근거: `block[15]`, `hybridProperty`
- **충격** — 공격 피해: 기본 수치의 (40—145)%
  근거: `block[16]`, `hybridProperty`
- **충격** — 투사체 속도: 20 metres per Second
  근거: `block[17]`, `hybridProperty`
- **폭파** — 공격 피해: (150—543)%
  근거: `block[25]`, `hybridProperty`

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

- **충격** — 이동 불가 상태의 적에게 주는 피해 +(0—40)% 증폭
  근거: `block[23]`, `qualityMod`

### Gemling 추가 Quality

- **탄약** — 탄창 1개당 장전되는 볼트 +(0—3)개
  근거: `block[12]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 공격
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 탄약, 투사체, 지속형
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **폭파** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[30]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 공성 폭포
  근거: `block[0]`, `itemName`
- **탄약** — 탄약
  근거: `block[9]`, `TextGem TitleBar`
- **충격** — 충격
  근거: `block[13]`, `TextGem TitleBar`
- **폭파** — 폭파
  근거: `block[24]`, `TextGem TitleBar`
