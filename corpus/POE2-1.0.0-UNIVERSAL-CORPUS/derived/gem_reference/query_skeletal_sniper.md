검색: skeletal_sniper · 1개 그룹 중 1개 표시

# 해골 저격수 / Skeletal Sniper

분류: Active Skill · slug: `skeletal_sniper`

태그(출처 행 표시): 소환수 [Minion], 유지형 [Persistent], 물리 [Physical], 화염 [Fire], 카오스 [Chaos]

**현재 로컬 snapshot · target 0.5.5 · AUDITED_PARTIAL**

범위 표기 `(1—20)` 등은 원문 범위이며 특정 레벨 값이 아닙니다. 수치·단위·조건은 원문 그대로이며 레벨별 계산 추출은 미지원입니다.

**Support compatibility: 현재 버전 검증 자료 없음. 0.5 baseline 관계는 최신 호환성으로 확정하지 않습니다.**

## 출처 행과 변형 연결

아래 연결은 기존 정규화의 slug 기반 후보 연결을 보존한 것입니다. 개별 행과 특정 효과 변형의 1:1 대응을 확정하지 않습니다.

- `skill_gems:120` (Active Skill) → `4fb0bed782c7a37615d168742538cd27113114c7578f794bd0a0df03af07d95a:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/120` · [페이지](https://poe2db.tw/kr/Skeletal_Sniper)
- `skill_gems:136` (Active Skill) → `4fb0bed782c7a37615d168742538cd27113114c7578f794bd0a0df03af07d95a:0`
  [인덱스 원문](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/derived/poe2db_live_skill_gems.json) `/136` · [페이지](https://poe2db.tw/kr/Skeletal_Sniper)

## 팝업 4fb0bed782c7 · ko

전체 변형 ID: `4fb0bed782c7a37615d168742538cd27113114c7578f794bd0a0df03af07d95a:0`

[출처 URL](https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/0e08df02772d7fba2f3776cfd6efe71390e6d489dea22fd0ad2878fb2147efff) · [로컬 HTML](C:/Users/gonyh/Desktop/POE2-UNIVERSAL-CORPUS/POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/raw/poe2db_hover/0e08df02772d7fba2f3776cfd6efe71390e6d489dea22fd0ad2878fb2147efff.html)

검증: SHA-256이 정규화 자료·manifest와 일치. 수집 manifest: 2026-09-08T09:48:41.972490+00:00

같은 이름의 팝업을 합치지 않았습니다. 영어 팝업은 별도 젬이 아닌 보존된 언어 표현이며 한국어 팝업의 수치와 동일하다고 가정하지 않습니다.

수치 원문 확보: 피해, 비용, 점유, 요구 레벨, 속성 요구, 속도, 쿨다운, 지속시간.

수치 원문 자료 부재: 비용 배율. 없는 값은 0으로 해석하지 않습니다.

관련 원문은 있으나 추출·해석 미지원: 없음.

추출 미지원: 특정 젬 레벨별 값·단위·조건의 기계적 해석. 아래 원문에 있는 조건과 범위를 함께 읽어야 합니다.

### 효과·적용 조건

- **기본 / Main** — 활성화 시 부활 능력이 있는 원거리 해골 저격수를 소환합니다. 명령을 내리면 가스 화살을 발사합니다.
  근거: `block[6]`, `secDescrText`
- **충격** — 위에서 화살을 비처럼 쏟아부어 떨어진 지점에 가연성 독성 가스 구름을 생성합니다. 구름에 기폭 장치 스킬이 명중하거나 점화 상태의 적이 접촉하면 화염 폭발이 일어납니다.
  근거: `block[16]`, `secDescrText`
- **충격** — 충격 반경 1.4미터
  근거: `block[17]`, `explicitMod`
- **중독 구름** — 명중하지 않지만, 명중한 것처럼 적들을 중독
  근거: `block[20]`, `explicitMod`
- **중독 구름** — 1초마다 반경 20% 증폭, 최대 80% 증폭
  근거: `block[21]`, `explicitMod`
- **중독 구름** — 구름 반경 1.4미터
  근거: `block[22]`, `explicitMod`
- **중독 구름** — 구름 지속시간 8초
  근거: `block[23]`, `explicitMod`
- **폭파** — 물리 피해의 100%를 화염 피해로 전환
  근거: `block[25]`, `explicitMod`
- **폭파** — 충격 반경 1.4미터
  근거: `block[26]`, `explicitMod`

### 피해·비용·점유·속도·쿨다운 등 원문 속성

- **기본 / Main** — 레벨: (1—20)
  근거: `block[3]`, `property`
- **기본 / Main** — 점유: (90—30) 정신력
  근거: `block[4]`, `property`
- **명령** — 소모: 마나 (8—85)
  근거: `block[10]`, `hybridProperty`
- **충격** — 재사용 대기시간: 6.00 초
  근거: `block[12]`, `hybridProperty`
- **충격** — 공격 속도: 기본 수치의 120%
  근거: `block[13]`, `hybridProperty`
- **충격** — 공격 피해: 기본 수치의 80%
  근거: `block[14]`, `hybridProperty`
- **충격** — 투사체 속도: 7.5 metres per Second
  근거: `block[15]`, `hybridProperty`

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

- **소환수 정보** — 소환수가 주는 피해 (0—20)% 증폭
  근거: `block[8]`, `qualityMod`

### Gemling 추가 Quality

- **충격** — 주는 화염 피해 (0—50)% 증폭
  근거: `block[18]`, `secondaryQualityMod`

### 팝업 태그

- **기본 / Main** — 소환수
  근거: `block[1]`, `itemName typeLine`
- **기본 / Main** — 유지형, 물리, 화염, 카오스
  근거: `block[2]`, `property`

### 미분류 원문 (추출·해석 미지원)

자료 부재: 이 popup snapshot에 해당 블록이 없습니다. 게임에서 해당 효과가 없다는 뜻은 아닙니다.

### 기타 사용 안내 원문

- **폭파** — 스킬은 스킬 창에서 관리할 수 있습니다.
  근거: `block[27]`, `default fst-italic`

### 이름·제목·배경 원문

- **기본 / Main** — 해골 저격수
  근거: `block[0]`, `itemName`
- **소환수 정보** — 소환수 정보
  근거: `block[7]`, `TextGem TitleBar`
- **명령** — 명령
  근거: `block[9]`, `TextGem TitleBar`
- **충격** — 충격
  근거: `block[11]`, `TextGem TitleBar`
- **중독 구름** — 중독 구름
  근거: `block[19]`, `TextGem TitleBar`
- **폭파** — 폭파
  근거: `block[24]`, `TextGem TitleBar`
