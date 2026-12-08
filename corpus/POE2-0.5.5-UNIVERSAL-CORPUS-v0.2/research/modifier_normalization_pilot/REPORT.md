# Modifiers 한국어·특수 계통 정규화 파일럿

**대표 자료 정규화 파일럿 완료 · AUDITED_PARTIAL.** 저장된 선행 조사 자료만 사용했다. 추가 웹 수집·기존 조회 통합·운영 DB 변경은 하지 않았다.

## 산출물

- [pilot.json](pilot.json): 출처·원문 행·타입별 관계·미확정 상태를 포함한 파일럿
- [SCHEMA.md](SCHEMA.md): 데이터 구조·상태·연결 기준·선택 범위
- [unresolved.json](unresolved.json): 접근 실패·필드 부재·해석 미지원·연결 미확정 목록
- [EXPANSION.md](EXPANSION.md): 전수 확장 전 필요한 처리와 남길 공백
- [정규화 스크립트](../../scripts/normalize_modifier_pilot.py), [검증 코드](../../scripts/test_modifier_pilot.py)
- [실제 명령·stdout·stderr](execution.json), [검증 집계](validation.json), 보호 파일 [작업 전](protected_before.json)·[작업 후](protected_after.json)

## 재검산한 범위

Rings 한국어 **394행**, 영어 **394행**, 총 **788개 출처 행**을 보존했다. 이는 고유 mod 788개 또는 번역된 mod 394개라는 뜻이 아니다. 양 언어 각각 category 배열 42개 중 값이 있는 배열은 9개, 빈 배열은 33개이며 빈 배열도 유지했다.

| category | 양 언어 합계 |
|---|---:|
| normal | 406 |
| corrupted | 24 |
| desecrated | 44 |
| breach_otherworldly | 32 |
| breach_minion | 72 |
| breach_caster | 98 |
| corruption_upgrade | 38 |
| essence | 58 |
| perfect_essence | 16 |

모든 row의 원래 필드와 비배열 context를 재조립하여 원본 JSON 전체와 같음을 확인했다. 명시 Code/query가 있는 출처 행은 **104개**, 해당 근거가 없는 행은 **684개**다. Name에 ID처럼 보이는 문자열이 있어도 후자에 남을 수 있다.

대표 상세는 아이템 3개의 양 언어 **6페이지·6팝업**이다. Type 행, 원래 property/일반/Bonded/설명 블록, Essence Class-Modifier 표의 **20개 본문 행과 2개 헤더**를 보존했다. 별도 export는 augments **2레코드**, 번역 **5객체·11개 English rule**, 토큰 템플릿 **1개**, 참조 handler **1개(negate)**를 선택했다. source 파일 전체가 곧 파일럿 대상 전체라는 뜻은 아니며 선택 범위는 JSON `selection`과 스키마에 명시했다.

## 대표 한국어 요약

**하위 육신의 에센스:** Rings의 `essence/0`에서 아이템 링크·Code=`IncreasedLife2`·class 맥락을 그대로 연결했다. 두 언어의 명시 Code와 제작 아이템 경로가 일치한다. 저장 상세 페이지의 Type Metadata도 URL로 연결한다. 반지 이외 상세 표의 효과 행에는 mod ID가 없으므로 표의 문구·조건은 보존하되 같은 효과라고 ID를 복사하지 않는다. 같은 목록에 있는 IsAlloy=true 6행은 Essence 관계에 섞지 않았다.

**CorruptionIncreasedMana1:** 한국어 corrupted 행의 Data\\Mods query와 Name을 각각 보존했다. 영어 Name만 같은 행은 독립 query/Code가 없으면 **미확정 후보**다. 선행 조사에서 관찰한 문자열 일치를 이번 파일럿의 확정 표현 관계로 승격하지 않았다. 버전·효과 동일성은 양쪽 모두 미확정이다.

**IncreasedEvasionRating2:** 한국어 normal 행의 실제 query에서 명시 ID를 읽었다. 해당 행의 표시 이름과 mod ID는 별도 필드다. 반면 normal 첫 행의 힘 문구는 Name/순번으로 Strength1을 채우지 않고 ID 근거 부재로 유지했다.

**철 룬:** `Metadata/Items/SoulCores/RuneEnhance`의 Armour, Martial Weapon, Wand or Staff를 유지했다. 각 category의 일반 효과와 Bonded 효과를 분리하여 **6개 관계**로 저장했다. target은 원래 문자열이며, 일반/Bonded stats·문구를 교환하거나 수치 배열을 새로 만들지 않았다. 한국어 HTML의 implicitMod와 bondedMod도 위치·순서·원문을 따로 보존했다.

**퀴폴라틀의 흐름의 영혼 핵:** `Metadata/Items/SoulCores/SoulCoreSpecial5`의 Helmet 관계에 target=`["Helmets"]`, limit=`"1"`, `skill_effect_duration_+%`와 `base_cooldown_speed_+%` 두 stat 및 두 원문 영어 문구를 유지했다. 문장 순서만으로 한국어 문장별 stat 대응을 확정하지 않았다.

**additional_strength:** 저장 번역 파일의 `/991`에 있는 English 템플릿 `{0} to [Strength|Strength]`, condition=`[{}]`, format=`["+#"]`, index_handlers=`[[]]`를 원문대로 저장했다. 참조가 비어 있으므로 handler를 붙이지 않았다. 별도로 선택된 물리 피해 번역 rule이 참조하는 negate 정의는 저장했지만 실행하지 않았다. 한국어 템플릿·번역 엔진·확률 계산은 만들지 않았다.

## 타입별 관계 집계

| 관계 | 개수·판정 |
|---|---|
| 언어 페이지 대응 | 4개, 실제 언어 전환 href |
| 언어 표현 대응 | 38개 명시 ID 문자열 일치 + 9개 Name 기반 미확정 후보 |
| Essence 아이템→class/mod | 68개 출처 기재 관계, 언어 중복 유지 |
| 별도 Alloy 아이템→class/mod | 6개 출처 기재 관계 |
| augment 아이템→category/target/stat | 7개: 철 룬 6 + 영혼 핵 1 |
| HTML 페이지→augment Metadata | 4개, Metadata 문자열 일치만 확인 |
| 번역 rule→stat 집합 | 11개, 템플릿·조건·format·handler 원문 보존 |
| 토큰 템플릿→stat | 1개 |

**출처 기재와 ID 문자열 일치는 효과·버전 동일성이나 인게임 적용 확정이 아니다.** 모든 관계에 이를 별도 필드로 남겼다. 실제 입력의 확정 문자열 대응은 1:1이지만, 동일 ID를 한쪽에 추가한 격리 입력에서는 복수 후보 관계로 남기는 것도 확인했다.

## 미해결 상태

총 **969개 진단**이며 고유 항목 수가 아니다. 같은 출처 행에 ID 부재와 Name 해석 미지원 등이 함께 있을 수 있다.

- HTTP 403 **7건**: 기존 manifest의 실패를 그대로 유지. 새 요청은 없었다.
- 연결 미확정 **713건**: 명시 ID 부재 684행, 명시 ID의 다른 언어 대응 부재 19그룹, Name만 일치 9관계, 생성 코드/export 결합 근거 부재 1건.
- 해석 미지원 **246건**: 이 파일럿에서 의미를 확정하지 않은 category의 Name. 원문 필드는 보존되어 있다.
- 필드 부재 **3건**: augment 원시 숫자 배열 2레코드, 선택 번역 객체의 한국어 규칙 부재 1건. 0이나 효과 없음으로 해석하지 않는다.

언어 링크는 페이지 대응만 보장하며 popup·행·문장 순번을 연결 근거로 사용하지 않았다. HTML/JSON의 수집 시각과 `version_unconfirmed`는 원 manifest 그대로다. master 생성 코드와 저장 export의 실제 생성 관계는 미확정이다.

## 실행·검증

프로젝트 루트에서 실제 실행한 명령:

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/normalize_modifier_pilot.py
& $python -X utf8 -B scripts/test_modifier_pilot.py
```

최종 두 명령 **종료 코드 0**, **10개 테스트 PASS**. 전수 행/필드 복원, 빈 category, category별 Name 의미, URL/query/Metadata, 출처 offset, target 문자열/배열, 일반/Bonded 분리, 복수 stat·limit, 번역 모든 rule/handler, JS 비평가, ID 충돌·복수 후보·ID 없음, HTTP 실패, 재실행 동일성을 검사했다.

초기 검증에서는 메모리의 빈 tuple과 저장 JSON의 빈 배열 비교 때문에 1개 테스트가 실패(종료 코드 1)했다. 출력 모델을 JSON 배열로 통일한 뒤 전체 10개를 재실행하여 통과했다. 원본 값이나 연결 판정을 바꾼 수정은 아니다.

**기존 보호 파일 4,115개 SHA-256 전후 동일.** raw·baseline·DB·derived·collections·human_corpus·선행 research뿐 아니라 기존 scripts/docs도 포함한다. 기존 SHA-256 대상 파일을 모두 다시 읽어 비교했다. 새 파일럿 폴더와 신규 스크립트만 생성했다. 기존 조회 코드·정규화·색인·운영 DB·선행 조사 산출물을 수정하지 않았다.

이번 완료 범위는 **대표 자료 정규화 파일럿**이다. 전수 수집·전수 한국어 연결·기존 조회 통합은 후속 작업이며 전체 상태는 AUDITED_PARTIAL을 유지한다.

## 독립 검토 후 두 결함 수정

**수정 범위는 호출 위치 판별과 다른 명시 ID가 있는 Name 후보 처리 두 건이다. AUDITED_PARTIAL 유지.**

수정 전 격리 입력에서 줄/블록 주석 및 문자열의 `new ModsView({"fake":1});`를 실제 객체로 추출했다. 주석 가짜 호출과 실제 호출이 섞이면 두 객체가 모두 반환됐다. 영어 CorruptionIncreasedMana1 Name 행에 `Code=DifferentExplicitId`를 추가해도 “독립 ID 근거 미확보” 후보 관계가 생성됐다. [수정 전 실제 추출 객체·관계](review_fixes/before_reproduction.json).

수정 후 주석·문자열만 있는 입력은 호출 부재 오류이며, 혼합 입력은 실제 객체만 반환한다. 이스케이프 따옴표·줄/블록 주석·정상 복수 호출을 구분한다. 템플릿 및 정규식/나눗셈처럼 지원하지 않는 구문은 명시적 파싱 미지원으로 거부한다. JS 실행 없이 기존 엄격 JSON 검증을 유지했다. 지원/거부 정책은 [스키마](SCHEMA.md#안전-추출과-재현)에 명시했다.

다른 명시 Code/query ID가 있는 상대 행은 Name 후보에서 제외한다. 대신 `explicit_id_mismatch` 진단에 양쪽 행과 ID·Code/query 근거·출처 위치를 기록한다. 행 내부 Code/query 충돌은 `row_identifier_conflict`, 독립 ID 없는 Name 후보는 기존 `name_only_candidate`로 구분한다. 정상 ID 대응 및 복수 후보 처리는 유지했다.

실제 실행 명령(Python은 아래 절대 경로):

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/test_modifier_pilot.py
& $python -X utf8 -B scripts/test_modifier_pilot_review.py
& $python -X utf8 -B scripts/normalize_modifier_pilot.py --output-dir <임시 디렉터리>
```

위 세 명령 모두 **종료 코드 0**. 기존 10개 + 집중 5개 = **15개 테스트 PASS**. 주석·문자열·이스케이프·혼합/복수 호출, 지원하지 않는 구문과 엄격 JSON, ID 없는 후보/다른 Code/다른 query/행 내부 충돌/정상 ID 대응을 객체·관계·진단 본문으로 검사했다. 복수 후보는 기존 격리 테스트도 통과했다. 관련 없는 전체 감사는 실행하지 않았다.

실제 임시 경로와 명령·stdout·stderr는 [execution.json](review_fixes/execution.json)에 기록했다. 임시 경로에서 생성한 **pilot.json·unresolved.json 모두 기존 파일과 객체 및 바이트 단위 동일**했다. 현재 저장 입력에서는 두 결함을 유발하는 구문·상충 후보가 없어 변경된 필드와 집계가 없다. 기존 파일럿 두 파일은 덮어쓰지 않았다.

기존 `protected_before.json`의 **4,115개 파일을 원래 SHA-256 그대로 검사하여 전후 모두 일치**했다. 기준 파일은 재설정하거나 덮어쓰지 않았다. raw·조사 원문·manifest·DB·기존 조회 산출물은 보존했다. [작업 전 확인](review_fixes/preservation_before.json) · [최종 검증·파일럿 해시](review_fixes/validation.json).

변경 파일: `scripts/normalize_modifier_pilot.py`, 신규 `scripts/test_modifier_pilot_review.py`, 이 보고서와 `SCHEMA.md`, 신규 `review_fixes/` 재현·검증 기록. 두 수정과 관련 검증을 마쳤으며 전수 수집·조회 통합으로 확장하지 않았다.

## 2026-09-14 혼합 ID 진단 수정 및 후보 원문 수집 후속 단계

정상 id_string_match가 존재할 때도 같은 category·제작 아이템 경로의 추가 동명 행을 검사하도록 수정했다. 다른 명시 ID와 행 내부 충돌은 정상 관계/ID 없는 Name 후보에 넣지 않고 양쪽 원문 근거를 가진 진단으로 남긴다. 이는 동명 행의 식별 문자열 불일치이며 같은 게임 mod여야 한다는 의미가 아니다.

정상 대응+불일치 공존, 순서 변경, 다른 category/아이템 경로 제외를 추가 검사했다. 기존 검사와 합쳐 17개 PASS, 종료 코드 0 후 수집 단계로 진행했다. 현재 입력을 임시 재생성하면 같은 Essence 아이템 이름/경로의 서로 다른 Code 때문에 불일치 진단 40개가 추가되며, 바뀌는 필드는 unresolved와 그 집계뿐이다. 원문 행·정상 관계는 동일하다. 기존 pilot.json/unresolved.json은 보존했다. [변경 진단](mixed_id_review/current_input_delta.json) · [실제 테스트/임시 실행](mixed_id_review/execution.json) · [재생성 비교](mixed_id_review/validation.json).

후속 승인 범위인 기존 78개 후보의 원문·manifest를 별도 collection에 확보했다. 신규 77개·Rings 재사용 1개, HTTP 200 및 내장 구조 확인 78개, 실패·응답 이상·미처리 0개다. 수집기 4개 테스트와 저장 해시·바이트 검증도 통과했다. 기존 보호 기준 4,115개와 파일럿 두 원본 해시는 동일하며 기준을 재설정하지 않았다. [수집 전체 보고](../../collections/poe2db_modifier_pages/REPORT.md).

전체 정규화·조회 통합·운영 DB 병합은 하지 않았고 AUDITED_PARTIAL을 유지한다.
