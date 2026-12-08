# 저장 한국어 Modifiers 페이지 정규화 보고

2026-09-15 · **AUDITED_PARTIAL**

완료 범위는 **기존 저장 원문 전체의 별도 정규화·색인·분류 요약·오프라인 검증**이다. 웹 요청, 기존 search_corpus.py 통합, 운영 DB 병합은 하지 않았다. 기존 파일럿 산출물도 덮어쓰지 않았다.

## 확인한 입력과 산출물

STATUS, 기존 파일럿 SCHEMA/EXPANSION, 수집 REPORT/manifest, 최신 mixed_id_review의 validation/current_input_delta, 실제 저장 HTML과 공용 추출 코드를 읽었다. 기존 보고 수치를 기대값으로 고정하지 않고 manifest와 원문에서 다시 집계했다.

- 입력: `collections/poe2db_modifier_pages/manifest.json` 및 해당 저장 HTML 전체. 원문 SHA-256·바이트를 확인한 후 사용.
- [정규화 JSON](../../derived/modifier_pages/normalized.json), [색인 JSON](../../derived/modifier_pages/indexes.json), [미해결 목록](../../derived/modifier_pages/unresolved.json).
- [분류별 사람용 색인](../../derived/modifier_pages/INDEX.md), [대표 원문 대조](EXAMPLES.md), [기계 판독 대표 근거](examples.json), [스키마·상태 정책](SCHEMA.md).
- 코드: `normalize_modifier_pages.py`, `validate_modifier_pages.py`, `validate_modifier_diagnostics.py`, `test_modifier_pages.py`, `audit_modifier_pages.py` 신규. 기존 `test_modifier_pilot.py`에 독립 진단 검증 호출 추가. 생산 파일럿 파서는 변경하지 않았다.

## 실제 범위와 개수

|단위|개수|해석|
|---|---:|---|
|저장 페이지 / ModsView 객체|78 / 78|모두 처리·재조립 검증|
|서로 다른 category|42|원래 키 유지, 이 중 18종에 실제 행 있음|
|페이지별 category 배열|3,270|동일 category의 페이지별 출현은 별도|
|명시 빈 category 배열|2,734|빈 목록을 누락 또는 적용 불가로 해석하지 않음|
|출처 행|24,428|동일 mod의 페이지별 반복 행 유지|
|명시 ID 근거 있는 출처 행|5,804|Code/query 문자열 근거|
|명시 ID 없는 출처 행|18,624|Name으로 ID를 채우지 않음|
|서로 다른 명시 ID 문자열|1,239|게임상 고유 효과 수가 아님|
|복수 출처 행을 갖는 ID 그룹|737|원문 행 참조 유지, 표현 동일성 미확정|
|제작/장착 관련 Name 링크 URL 색인|426|URL 문자열 단위, 제작 의미는 관계 타입에 따라 미확정|
|Essence 행 관계|2,220|같은 행의 링크·ID·class 근거|
|Alloy 행 관계|231|IsAlloy=true로 분리|
|기타 아이템 링크–category–표현 관계|9,054|socketable/bonded/liquid 등, mod/stat 관계로 승격 안 함|
|관계 합계|11,505|출처 행 단위, 명시 ID 수와 별개|

`ids` 배열의 원소 60개는 context로 보존하며 출처 mod 행 수에서 제외한다. 최초 구조 점검에서 배열 전체를 합산한 24,488개에는 이 맥락 값이 포함되므로 최종 행 수와 혼동하지 않는다. baseitem/attr/tags/config/gen/opt 및 나머지 context도 원래 자료형·순서로 보존한다. 상위 baseitem href가 같은 세부 페이지는 합치지 않는다.

주요 category 행: normal 9,308, corrupted 610, corruption_upgrade 1,040, essence 1,935, perfect_essence 516, socketable 5,051, bonded 3,907. 나머지 분류도 [전체 색인](../../derived/modifier_pages/INDEX.md)에 포함한다.

새 정규화의 상태 진단은 **32,373건**이다. 명시 ID 부재 18,624건, 해석 미지원 13,749건(페이지/category 의미 2,730건 + Name 역할 11,019건)이다. 같은 행의 복수 진단과 빈 category의 미지원 상태가 포함되므로 고유 행 수나 오류 수가 아니다. 현재 입력의 행 내부 Code/query 충돌은 0건이며 격리 사례에서 충돌 보존을 확인했다. 한 제작 아이템의 여러 효과 ID는 오류로 만들지 않았다. 한국어 collection의 양언어 불일치 진단은 0건이다.

## 원문 대조와 식별 한계

- Amulets `/essence/0`: 하위 육신의 에센스 링크, 명시 Code `IncreasedLife2`, 생명력 표시 범위 20—29, Level 문자열 `6`, reqlvl 숫자 `4`를 각각 보존했다. 두 레벨 필드의 의미를 확정하지 않았다.
- Foci `/corrupted/2`: `CorruptionIncreasedMana1`은 Name 자체가 아닌 `hover`의 Data\Mods query로 뒷받침한다. 표시 범위 20—25와 category를 유지한다.
- Rings `/normal/84`: Name `춤꾼의`와 query ID `IncreasedEvasionRating2`를 구분한다. 문자열 가중치 `1000`과 숫자 0 등의 자료형을 유지한다.
- Body_Armours_dex의 socketable/bonded는 같은 아이템 링크가 있어도 원문 category와 각 표현을 따로 보존한다. 일반 효과를 Bonded 효과로 복사하지 않았다.
- ID가 없는 정상 행도 출처 행/페이지/category 색인에 남는다. `ID` 필드, Name, 순번을 명시 mod ID로 대체하지 않았다.

대표 위치와 원문 전체 필드는 [EXAMPLES.md](EXAMPLES.md)에 있다. 예시는 전수 재조립 검사에 포함된 행이며 수치 의미·효과·버전 인증을 뜻하지 않는다.

## 기존 진단 검증 보완

기존 KR/US 조사 원문에서 별도 로직으로 예상 비교 집합을 구성했다. `Code/query`, 양쪽 행 ID·위치, category, 제작 아이템 경로를 대조한다. 생산 진단 목록의 존재나 개수만 맞는 검사는 통과 조건이 아니다.

방향 있는 ID 그룹→반대 언어 행을 1건으로 센다. 역방향은 별개이며 같은 방향·그룹·상대 행의 중복은 거부한다. 결과는 원문에서 산출된 **40건**과 일치한다. 정상 관계는 과거 파일럿과 동일하다. 같은 이름의 다른 명시 ID 진단은 두 행이 같은 게임 mod여야 한다는 의미가 아니다.

FabricatedA/B, 잘못된 행, 원문 pointer, Code 근거, query 근거, category 밖 비교, 제작 아이템 경로 밖 비교, 진단 누락·중복을 각각 넣은 격리 입력이 ValueError로 실패했다. 현재 입력을 임시 경로에 재생성한 결과 보호된 과거 pilot.json/unresolved.json에 비해 기존 검토에서 확인한 진단 40개와 해당 집계만 추가되며, 기존 관계/행/기타 내용은 유지된다. [필드 차이·진단 근거](pilot_comparison.json). 과거 파일럿 파일 자체는 변경하지 않았다.

## 실행·검증

실제 Python은 `C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`다. 프로젝트 루트에서 실행한다.

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/normalize_modifier_pages.py
& $python -X utf8 -B scripts/validate_modifier_pages.py
& $python -X utf8 -B scripts/validate_modifier_diagnostics.py
& $python -X utf8 -B scripts/test_modifier_pilot.py
& $python -X utf8 -B scripts/test_modifier_pilot_review.py
& $python -X utf8 -B scripts/test_modifier_pages.py
```

모두 **종료 코드 0**. 기존 파일럿 10개 + 기존 검토 7개 + 신규 7개 = **24개 테스트 PASS**. 새 검증기 상태/집계 검사를 보완한 뒤 관련 validator와 신규 7개를 다시 실행하여 PASS를 확인했다. 관련 없는 전체 감사·젬/고유/운영 DB 검사는 반복하지 않았다.

- 78개 원문 객체 재조립: 필드/중첩 값/순서/자료형/빈 배열까지 일치.
- 24,428개 출처 행 및 11,505개 관계의 참조·명시 근거·페이지/class 연결 검증.
- page/category/ID/아이템 URL 색인과 ID 후보 그룹, 진단 및 단위별 집계 검증.
- ID 부재/내부 충돌, 미지 category/필드, 빈 배열, bool/int/float/null 보존 격리 검사.
- 공통 parser의 주석/문자열 가짜 호출, 정상 복수 호출, 지원하지 않는 JS 거부 및 엄격 JSON 회귀 유지.
- 임시 경로 재생성 시 신규 JSON·색인·미해결 목록·분류 문서 **바이트 단위 동일**. 타임스탬프를 새로 삽입하지 않는다.
- 실제 명령 배열·Python 경로·stdout/stderr·종료 코드는 [execution.json](execution.json). 파일럿 재생성의 실제 임시 경로도 이 기록에 있다.

## 원본 보존과 남은 공백

원래 보호 기준 **4,115개** 및 이번 작업 전에 추가로 확인한 **4,003개** 파일의 해시 불일치 **0개**. 두 집합은 겹치므로 합산하지 않는다. 기존 기준 파일 SHA-256 자체도 동일하다. [작업 전 증거](preservation_before.json) / [작업 후 비교](preservation_after.json). 기존 raw·조사 원문/evidence/manifest·collection·파일럿 산출물·DB·조회 산출물을 수정하지 않았다.

신규 자료의 버전은 **version_unconfirmed**다. 수집 manifest의 시각을 그대로 참조하며 기존 snapshot이나 0.5.5로 인증하지 않는다. 영어 페이지 전수 미수집, CDN hover 미수집, 한국어 문장별 stat 연결, RePoE 효과/버전 동일성, 미지 분류/Name 의미, required_level 의미, 인게임 제작·장착·효과 검증은 남아 있다. 가중치 확률 계산·원시 수치 역산·추정 번역을 추가하지 않았다.

다음 단계는 별도 검토 후 읽기 전용 조회 연결 범위를 정하는 것이다. **기존 search_corpus.py 조회 통합과 운영 DB 병합은 이번에 하지 않았다. AUDITED_PARTIAL 유지.**

## 2026-09-17 저장 한국어 Modifiers CLI 연결

위 9월 15일 정규화 결과를 재생성하지 않고 **읽기 전용 조회**에 연결했다. `--modifiers --korean-pages`가 명시 선택 옵션이다. 기존 `--modifiers` RePoE 경로는 유지하며 한국어 조회의 성공 조건으로 사용하지 않는다. [복사 가능한 명령·옵션·상태 정책](LOOKUP.md).

### 변경 파일과 데이터 범위

- `scripts/search_corpus.py`: 명시 모드 및 page/category 옵션·검증·분기만 추가.
- `scripts/modifier_pages_lookup.py`: 출처 행 검색, AND 필터, 연결 검증, Markdown/JSON 표시 신규.
- `scripts/test_modifier_pages_lookup.py`, `scripts/audit_modifier_pages_lookup.py`: 집중 회귀 및 실제 CLI 본문/명령 기록 신규.
- `docs/modifier_pages/LOOKUP.md`, `lookup/`의 대표 출력·실행/보존 증거 신규. 기존 이 보고서와 STATUS 갱신.
- 저장 입력에서 다시 계산한 조회 범위: **78페이지·42category·24,428출처 행·1,239명시 ID 문자열**. 모든 source_row_id로 해당 원래 행을 조회하여 raw_value/source/식별 정보 전체가 동일함을 확인했다.

이름·효과는 표시 텍스트로 검색하고, 명시 ID/출처 행 ID/페이지 URL·slug/제작 아이템 URL도 검색한다. ID가 없는 행도 정상 결과다. page/category는 같은 출처 행에서 모두 만족해야 한다. 같은 상위 href의 세부 Body Armour 페이지를 합치지 않는다. `explicit_id_groups`의 복수 후보 상태와 출처 행 참조도 표시하되 행을 합치지 않는다.

### 실제 출력 대조

아래 수치는 저장 자료와 실제 CLI 응답에서 계산했으며 기대값으로 하드코딩하지 않았다. 사례는 모두 `--limit 1`이다.

|조회|전체 / 표시 / 생략|확인 내용|
|---|---|---|
|`7e2abe1f7aec4b2a:view:0:/normal/0`|1 / 1 / 0|도전자의, 몬스터의 효율 (10—15)% 증가, 명시 ID 없음|
|한국어 이름 `도전자의`|10 / 1 / 9|출처 행별 유지|
|효과 `몬스터의 효율 (10—15)% 증가`|8 / 1 / 7|범위·기호·단위 보존|
|`IncreasedEvasionRating2`|1 / 1 / 0|Name 춤꾼의와 query ID 구분|
|하위 육신의 에센스 URL + essence|33 / 1 / 32|같은 제작 아이템의 여러 class/효과를 합치지 않음|
|`CorruptionIncreasedMana1` + corrupted|3 / 1 / 2|같은 명시 ID의 서로 다른 출처 행, 후보 상태 보존|
|Body_Armours_dex URL/slug|472 / 1 / 471|세부 페이지 유지|
|Body_Armours_dex + socketable|120 / 1 / 119|일반 효과|
|Body_Armours_dex + bonded|98 / 1 / 97|Bonded 효과 별도|

Alloy 실제 행 `/perfect_essence/8`도 별도 타입으로 확인했다. [대표 Markdown/JSON 링크](LOOKUP.md#실제-출력-예시와-검사-기록). JSON은 원문 HTML 필드 전체와 표시 텍스트를 분리하며 Markdown은 같은 원문 JSON과 출처·상태를 함께 제공한다. `<br>`은 줄바꿈, 인라인 span은 원래 숫자 연결 순서를 유지한다. Markdown 특수문자/HTML 구조 문자는 이스케이프한다. Level/reqlvl의 부재와 숫자 0, 빈 이름을 구분하고 다른 출처로 채우지 않는다.

### 필터·오류 정책과 집중 검증

`linked`, `linked_with_errors`, `not_found`, `filtered_out`, `invalid_filter`, `link_validation_failed`를 구분한다. 검색어 일치 행을 먼저 구하고, 동일 출처 행의 필터 통과 여부를 확인한 뒤 연결을 검사한다. 알려진 필터 밖 오류는 제외한다. 필터 범위를 식별할 수 없는 손상은 `scope_unconfirmed`로 표시한다. `--limit`은 정상 결과 표시만 제한하며 진단 생략은 0이다. 오류 자료를 정상 연결로 반환하지 않는다.

격리 입력에서 정상/제외/손상/없는 검색어/잘못된 page·category/교차 필터/정상+손상+limit 1을 이름·행 ID 및 Markdown·JSON으로 확인했다. 행 본문 누락, 페이지 참조 누락, 출처 수집 시각/URL 누락, 중복 ID, 잘못된 관계 타입도 실패 상태로 남는다. 해당 검사는 실제 `search_corpus.main()`을 메모리 입력으로 격리 호출하며 보호 파일은 손상하지 않는다. 저장 입력의 대표 CLI는 별도 Python 프로세스로 실행했다.

최종 **신규 8개 + 기존 분야 집중 5개 = 13개 테스트 PASS**, 관련 명령 종료 코드 **0**. 지원하지 않는 옵션 조합의 argparse 종료 코드 **2**는 기대한 거부 결과로 검사했다. 의미상 결과 없음·잘못된 필터·연결 실패도 JSON 출력 자체가 성공하면 기존 방식대로 코드 0이므로 **본문의 search_status와 diagnostics를 함께 검사**했다.

실행 Python: `C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`.

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/test_modifier_pages_lookup.py
& $python -X utf8 -B scripts/test_modifier_reference.py ModifierTests.test_filters_limit_and_absence ModifierTests.test_link_failures_not_hidden_by_limit
& $python -X utf8 -B scripts/test_gem_reference.py ReferenceTests.test_conditions_inline_and_quality
& $python -X utf8 -B scripts/test_supported_by_lookup.py LookupTests.test_spark_variants_and_languages
& $python -X utf8 -B scripts/test_unique_details_lookup.py DetailsTests.test_grand_all_expressions_and_baseline
```

실제 CLI **15사례 × Markdown/JSON**, `--output` 저장, 도움말을 검사했다. [명령·본문·종료 코드](lookup/execution.json) / [초기 관련 분야 검사](lookup/initial_execution.json) / [집계 및 결과](lookup/validation.json).

검사 도중 audit 스크립트가 이스케이프된 Markdown의 수집 시각을 원래 문자열 그대로 찾는 assertion으로 한 차례 종료 코드 1을 냈다. 실제 CLI 반환은 정상이었으며 표시용 이스케이프와 비교하도록 검사를 수정했다. 이후 통과했고, 복수 ID 후보 상태 표시를 보강한 후 관련 신규 검사·출력을 다시 확인했다. 실패를 데이터 연결 실패로 처리하거나 보호 자료를 수정하지 않았다.

최소 기존 회귀로 Strength1 `--modifiers --baseline`, Spark 설명, Spark Supported By, Brynhand 기본, Brynhand 상세+baseline의 **5개 JSON 전체를 변경 전 출력과 비교하여 동일**함을 확인했다. Quality/조건, Spark 변형/언어, Grand Spectrum 표현/baseline, 기존 Modifiers 필터·limit·오류 검사는 각각 해당 기존 테스트만 실행했다. 관련 없는 전체 감사와 정규화 재생성은 하지 않았다.

### 보존과 완료 한계

이번 작업 전 보호한 raw·baseline·DB·derived·collection·research·human_corpus **4,049파일의 변경 0개**. 원래 4,115개 보호 기준 파일 자체도 덮어쓰지 않았다. 그 과거 목록에 포함된 `scripts/search_corpus.py`는 이번 요청에 따른 승인 범위의 코드 변경 1개로 전후 해시를 별도 기록했으며 나머지 예상 밖 변경은 0개다. 기준 집합을 다시 설정하거나 코드 변경을 숨기지 않았다. [전](lookup/preservation_before.json) / [후](lookup/preservation_after.json).

**저장 한국어 Modifiers 조회 가능** 단계다. version_unconfirmed·효과 동일성 미확정·ID 없는 행·복수 후보·미지원 Name/category 해석을 유지한다. 영어/hover 전수 확보, 한국어 번역 전수 확정, 문장별 내부 stat 대응, 레벨 의미/계산 조건, 버전 인증, 제작·인게임 적용 검증은 미완료다. RePoE 보충 관계를 이번에 생성하지 않았다. 웹 요청·운영 DB 변경·기존 정규화 재생성 없이 **AUDITED_PARTIAL 유지**.
