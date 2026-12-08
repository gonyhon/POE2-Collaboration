# 대장간 망치 / Forge Hammer

분류: Active Skill · slug: `forge_hammer`

태그(출처 행 표시): 공격 [Attack], 효과 범위 [AoESkill], 근접 [Melee], 강타 [Slam], 화염 [Fire], 지속시간 [DurationSkill]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:20` (Active Skill) → `3f05473b42435ab0aa70aba364150594a7b1b1456879a35d581fa2058e19f4f5:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/20` · [페이지](https://poe2db.tw/kr/Forge_Hammer)

## 팝업 3f05473b4243 · ko

전체 변형 ID: `3f05473b42435ab0aa70aba364150594a7b1b1456879a35d581fa2058e19f4f5:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/19bf31dba2902434819203d35bfb2d24d4fd48b7eb7068e442a27bb5bdb66810) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/19bf31dba2902434819203d35bfb2d24d4fd48b7eb7068e442a27bb5bdb66810.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 요구 레벨, 속성 요구, 속도, 쿨다운, 지속시간.

수치 원문 자료 부재: 비용 배율, 점유. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 불타는 망치를 던집니다. 망치는 바닥을 강타하고 바닥에 꽂힙니다. 망치가 바닥에 꽂혀 있는 동안 이 스킬을 다시 사용하면 망치가 돌아오고 스킬의 재사용 대기시간이 초기화됩니다. 또는, 바닥에 꽂힌 망치 근처에서 함성을 사용하면 망치가 박살 나며, 여러 개의 용암 균열이 나선형으로 뻗어 나갑니다.
  근거: `block[11]`, `secDescrText`
- **충격** — 물리 피해의 30%를 화염 피해로 전환
  근거: `block[13]`, `explicitMod`
- **충격** — 균열 5개 생성
  근거: `block[14]`, `explicitMod`
- **충격** — 쌍수 장착 시 두 무기 모두 30% 감폭한 피해로 명중
  근거: `block[15]`, `explicitMod`
- **충격** — 충격 반경 1.8미터
  근거: `block[16]`, `explicitMod`
- **충격** — 망치 지속시간 12초
  근거: `block[17]`, `explicitMod`
- **충격** — 망치가 꽂힌 동안 재사용 대기시간을 채우지 않음
  근거: `block[18]`, `explicitMod`
- **균열** — 물리 피해의 100%를 화염 피해로 전환
  근거: `block[23]`, `explicitMod`
- **균열** — 균열 5개 생성
  근거: `block[24]`, `explicitMod`
- **균열** — 쌍수 장착 시 두 무기 모두 30% 감폭한 피해로 명중
  근거: `block[25]`, `explicitMod`
- **균열** — 버프 효과를 발휘하는 동안 재사용 대기시간을 채우지 않음
  근거: `block[26]`, `explicitMod`
- **균열** — 균열 지속시간 8초
  근거: `block[27]`, `explicitMod`
- **균열** — 균열 10개로 제한
  근거: `block[28]`, `explicitMod`
- **숨겨짐** — 공격 속도 70% 증폭
  근거: `block[31]`, `explicitMod`
- **숨겨짐** — 물리 피해의 30%를 화염 피해로 전환
  근거: `block[32]`, `explicitMod`
- **숨겨짐** — 균열 5개 생성
  근거: `block[33]`, `explicitMod`
- **숨겨짐** — 쌍수 장착 시 두 무기 모두 30% 감폭한 피해로 명중
  근거: `block[34]`, `explicitMod`
- **숨겨짐** — 충격 반경 1.8미터
  근거: `block[35]`, `explicitMod`
- **숨겨짐** — 망치 지속시간 12초
  근거: `block[36]`, `explicitMod`
- **숨겨짐** — 망치가 꽂힌 동안 재사용 대기시간을 채우지 않음
  근거: `block[37]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 등급: 9
  근거: `block[3]`, `property`
- **기본 / Main** — 레벨: (1—20)
  근거: `block[4]`, `property`
- **기본 / Main** — 소모: 마나 (9—60)
  근거: `block[5]`, `property`
- **기본 / Main** — 재사용 대기시간: 8.00 초
  근거: `block[6]`, `property`
- **기본 / Main** — 공격 속도: 기본 수치의 70%
  근거: `block[7]`, `property`
- **기본 / Main** — 공격 피해: 기본 수치의 (185—577)%
  근거: `block[8]`, `property`
- **균열** — 공격 피해: (75—198)%
  근거: `block[22]`, `hybridProperty`
- **숨겨짐** — 공격 피해: (80—327)%
  근거: `block[30]`, `hybridProperty`

### 요구사항

- **기본 / Main** — 요구 사항: 레벨 (1—90), (4—157) 힘
  근거: `block[9]`, `requirements`
  요구사항 종류: 레벨 요구, 속성 요구
- **기본 / Main** — 요구 사항: 한손 철퇴, 양손 철퇴
  근거: `block[10]`, `requirements`
  요구사항 종류: 무기 요구

### 비용 배율 (고정 비용과 별도)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 적용·중복 장착 제한

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 레벨 적용 조건

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 일반 Quality

- **충격** — 재사용 대기시간 회복 속도 (0—10)% 증가
  근거: `block[19]`, `qualityMod`

### Gemling 추가 Quality

- **충격** — 피해의 (0—20)%를 추가 화염 피해로 획득
  근거: `block[20]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 공격
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 효과 범위, 근접, 강타, 화염, 지속시간
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **숨겨짐** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[38]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 대장간 망치
  근거: `block[0]`, `itemName`
- **충격** — 충격
  근거: `block[12]`, `TextGem TitleBar`
- **균열** — 균열
  근거: `block[21]`, `TextGem TitleBar`
- **숨겨짐** — 숨겨짐
  근거: `block[29]`, `TextGem TitleBar`
