# Character System 저장 자료 조회 연결 보고

## 공식 패시브 표시 문구 검색·종류 구분 단계 마감

2026-09-18 사용자 전달 독립 재검토에 따라 선언 상태·필터 검증 순서의 두 결함이 해소됐고, 직접 관련 회귀에서 새 필수 결함 없이 현재 코드의 신규 3개+기존 24개 테스트와 독립 재현이 통과한 것으로 보고되어 해당 조회 단계를 마감한다. 지정 증거 28파일에 접근해 원본 그대로 복사·해시 대조했다. [판정 출처·직접 열람 범위·증거 manifest·역사적 한계](PASSIVE_SEARCH.md#표시-문구-검색종류-구분-단계-마감과-독립-재검토)를 참조한다.

과거 normal_before.json 경로 오류와 재실행 사이 제품 코드 해시가 없어 당시 코드 불변까지 독립 입증하지 못한 한계를 유지한다. 이번에 테스트를 다시 실행하지 않았다. 버전/게임 동작 인증이나 전체 Corpus 완료로 확대하지 않으며 **AUDITED_PARTIAL 유지**. 아래 구현·수정 당시의 대기 기록은 이력으로 보존한다.

## 공식 패시브 효과 검색·종류 구분 추가

**공식 패시브 효과 검색·종류 구분 구현 완료·독립 검토 대기 / AUDITED_PARTIAL**. `--character-search stats`로 공식 nodes/skillOverrides 표시 문구를 선택 검색하며 구조 분류·원문 플래그 필터를 추가했다. 기존 식별자 검색과 한국어 상세의 출처/귀속 상태는 유지한다. [옵션·스키마·독립 기대값·검증·보존 결과](PASSIVE_SEARCH.md)를 참조한다. 자체 PASS는 독립 검토나 게임 정확성 인증이 아니다.

## 저장 자료 조회 단계 마감과 독립 재검토 출처

2026-09-18 사용자 전달 결과에 따라 동일 Store 입력 변경 미반영 결함은 해소됐으며, 이번 독립 재검토 범위에서 새 필수 결함이 없음을 기록한다. **클래스·전직·패시브 저장 자료 조회 단계 마감**이다. 전직 자료 전수 확보, PoE2DB 버전 인증, 효과/게임 동작 인증 완료로 확대하지 않으며 **AUDITED_PARTIAL**을 유지한다.

독립 증거 원본 경로는 `C:/Users/gonyh/AppData/Local/Temp/store_refresh_review_zfv7rms1`이다. 접근 가능한 34파일을 [research/character_lookup_review/store_refresh_review_zfv7rms1](../../research/character_lookup_review/store_refresh_review_zfv7rms1/)에 원본 바이트 그대로 복사했다. [복사 시각·원본/보존 경로·바이트 수·SHA-256](../abyssal_supplement/review_provenance.json)을 제공한다. `execution.json`의 PASS와 동일 Store CLI 16회 exit 0, `normal_cli.json`의 정상 출력 동일, `preservation.json`의 4,948파일 변경 없음 기록을 직접 읽었다. 검토 스크립트를 이번에 다시 실행해 얻은 결과라고 주장하지 않는다. 해당 범위의 독립 검토 결론은 사용자 전달 내용과 구분해 표기했다.

Abyssal Lich 미수집 상세 보강은 위 마감 이후의 별도 구현·검토 범위다. [보강 보고서](../abyssal_supplement/REPORT.md)를 참조한다. 아래 ‘독립 재검토 대기’ 기록은 이전 작업 당시 상태를 보존한 이력이다.

## 동일 Store 입력 변경 미반영 수정

2026-09-18 상태: **수정 완료·독립 재검토 대기 / AUDITED_PARTIAL**. Character 조회 단계의 최종 마감은 재검토 후 판단한다. 이번 범위는 현재 입력과 파생 색인의 일관성 및 직접 관련 회귀다.

### 실제 원인과 수정 방식

이전 구현은 조회 시작 시 검증 캐시만 지웠다. Store 생성 시 만들어 둔 `parts`, `pageparts`는 이후 `ko['effects']`의 목록 삭제/교체를 반영하지 않았다. 따라서 검증과 반환이 삭제 전 레코드로 수행됐고, `matched_local_records`에도 삭제된 레코드가 남았다. 이전 테스트 중 내부 `pageparts`를 직접 바꾸던 검사는 이 입력 경로를 검증하지 못했다.

기존 생성자의 색인 구성 코드를 `rebuild_indexes()`로 분리하고 매 `search()` 시작 시 현재 `off`·`ko`로 재실행한다. 효과 색인만 갱신하면 검색어·페이지/출처 행·공식 연결·소속 근거가 이전 입력과 섞일 수 있으므로 `records/area/pointer`, 검색어/정확 ID 색인, 소속/override, `pages/parts/pageparts/links`, `rowmap`, `page_targets/subject_pages`와 조회 단위 캐시를 함께 재구성한다. 새 Store를 만드는 것으로 동일 Store 테스트를 대체하지 않는다. 입력 정규화 파일을 다시 읽거나 재생성하지 않는다.

### 수정 전후 동일 Store 재현

`s.search(ID, extra=0)` 정상 조회 후 **실제 `s.ko['effects']` 목록**에서 대상 레코드를 제거하고 같은 `s`로 ID와 한국어 이름을 다시 검색했다. 마지막에는 원래 입력 목록을 복원했다. 내부 색인을 직접 바꾸지 않았다.

| 같은 Store의 단계 | 수정 전 | 수정 후 |
|---|---|---|
| 정상 효과 ID 조회 | linked, 진단 0, 로컬 레코드 1 | 동일 |
| 효과 삭제 후 ID 재조회 | linked, 진단 0, 삭제된 로컬 레코드 1 | linked_with_errors, 진단 1, 로컬 레코드 0 |
| 삭제 후 `엄청난 역량` 재조회 | linked, 진단 0 | linked_with_errors, 진단 1 |
| 원래 입력 복원 후 ID 조회 | linked | linked, 원래 정상 결과와 동일 |

대상 ID는 `38389652e0982ab5:effects:24878`이다. [수정 전](store_refresh/before.json) · [수정 후](store_refresh/after.json)에 단계별 전체 반환을 보존했다. 손상 시 `poe2db_availability=link_validation_failed`, `poe2db=[]`이며 유효한 공식 원문은 유지한다. 누락 위치 `[24878,24927)`, implicitMod, 본 팝업 `38389652e0982ab5:popup:24069`의 원문 근거도 유지한다.

### 실행·출력 검증

프로젝트 루트의 실제 실행 명령이다. before는 생산 코드 수정 전 한 번만 실행하고 덮어쓰지 않았다.

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/test_character_store_refresh.py before
& $python -X utf8 -B scripts/test_character_store_refresh.py after
& $python -X utf8 -B scripts/test_character_store_refresh.py
& $python -X utf8 -B scripts/audit_character_store_refresh.py
```

신규 동일 Store 검사는 효과 삭제, 효과+페이지 참조 동시 삭제, 개수 유지 중복·치환, 각 손상 뒤 복원을 검사한다. ID/이름 검색과 필터 안 `limit=0/1`, `extra=0`에서 진단을 유지하며 필터 밖은 filtered_out·진단 없음이다. 원문에도 없는 효과 ID는 not_found로 구분한다. JSON·Markdown `query()`를 같은 Store에 연결해 확인하며 별도 프로세스의 CLI 성공을 동일 Store 검증 근거로 대신 사용하지 않는다.

한국어 팝업 이름 변경/복원으로 검색어 색인도 현재 입력을 반영하는지 검사한다. [정상 결과 6개 기준](store_refresh/normal_before.json)과 신규 정상 조회 전체를 대조한다. 기존 Character 집중 테스트와 효과 완전성 테스트도 실행하며 기존 테스트의 내부 `pageparts` 변경은 실제 `ko` 입력 변경으로 교체했다. 새 실행 출력은 `CHARACTER_TEST_OUTPUT`으로 이번 증거 경로에 저장해 과거 기록을 보존한다.

최종 실행 결과는 다음과 같다.

- 신규 동일 Store 회귀 **3개 PASS / exit 0**: [명령·결과](store_refresh/focused_execution.json). before/after 재현 기록 명령도 exit 0.
- 기존 Character **6개**, 효과 완전성 **5개 PASS / 각각 exit 0**: [실제 명령·표준 출력·테스트 로그](store_refresh/execution.json). 감사 실행 `audit_character_store_refresh.py`도 PASS / exit 0.
- 기존 격리 CLI **12회** 모두 exit 0 및 상태/본문 검사 PASS: [실행·출력 파일](store_refresh/effect_cli/cli_execution.json). 정상 직접 CLI Markdown/JSON **2회**도 exit 0이며 [수정 전 출력과 동일](store_refresh/normal_cli_comparison.json)하다. 이 별도 프로세스 검사는 동일 Store 회귀 3개와 구분한다.
- 보호 대상 **4,895파일 변경 0개 / PASS**. 기존 보호 기준과 과거 증거도 유지했다. 정상 CLI exit 0 정책은 변경하지 않았다.

### 변경 파일·보존·한계

기존 변경 파일은 `scripts/character_lookup.py`, `scripts/test_character_effect_integrity.py`, `STATUS.md`, 이 보고서다. 새 파일은 `scripts/test_character_store_refresh.py`, `scripts/audit_character_store_refresh.py`, `docs/character_lookup/store_refresh/`의 실행/재현/해시 증거다.

[작업 전 보호 목록](store_refresh/protected_before.json)은 기존 보호 기준 및 과거 조회 증거를 포함한 4,895파일이다. [작업 후 비교](store_refresh/preservation.json)로 확인하며 기존 기준을 덮어쓰지 않는다. raw·collection·정규화·DB는 수정하지 않는다. 무관한 분야·전체 수집/정규화 감사·Abyssal Lich 추가 수집·웹 요청은 이번 범위 밖이다.

매 조회마다 색인을 재구성하므로 반복 조회에는 추가 비용이 있다. 조회 사이의 메모리 입력 변경을 지원하며, 실행 중 다른 스레드가 입력을 동시에 변경하는 동시성이나 디스크 파일 자동 재로드까지 보장하는 변경은 아니다. 추가 팝업 검색 근거 표시 개선도 별도 선택 사항으로 남긴다.

## 2026-09-18 효과 완전성 검증 결함 수정

이번 추가 작업은 효과 누락 검증과 직접 관련된 조회 회귀에 한정했다. `AUDITED_PARTIAL`과 기존 조회 exit 0 정책을 유지한다. 추가 팝업 검색 근거의 표시 개선은 구현하지 않았다.

### 수정 전후 격리 재현

정규화 입력의 메모리 사본에서 `38389652e0982ab5:effects:24878`만 삭제하고 HTML·공식 레코드·팝업 HTML은 유지했다. 수정 전 `엄청난 역량`과 삭제된 정확한 효과 ID 모두 `linked`, diagnostics 0개였다. [수정 전 전체 결과](effect_integrity/before.json)를 코드 수정 전에 저장했다.

수정 후 같은 두 검색은 `linked_with_errors`이며 공식 원문을 유지한다. `poe2db=[]`, `poe2db_availability=link_validation_failed`로 손상된 한국어 상세를 제외한다. 삭제한 레코드는 `matched_local_records`에도 복원하지 않는다. [수정 후 전체 결과](effect_integrity/after.json)의 진단에는 다음 원문 근거가 있다.

- `missing_effect`: `38389652e0982ab5:effects:24878`, 문자 범위 `[24878, 24927)`, `implicitMod`.
- 소유 팝업 `38389652e0982ab5:popup:24069`, `main_ascendancy_popup`, 표현 `38389652e0982ab5:table:25561`.
- `page_effect_reference_mismatch`와 `popup_effect_reference_mismatch`: 기대되는 참조와 실제 레코드 목록을 각각 제공한다.

### 검증 근거와 구현

`character_lookup.py`는 저장 HTML을 독립 HTMLParser로 읽어 implicitMod와 explicitMod/qualityMod의 전체 위치·로컬 ID·종류·순서·가장 안쪽 소유 팝업·본/추가/page_context 구분·표현 참조를 다시 계산한다. 실제 저장 레코드와 페이지의 `record_ids`를 비교하므로 레코드와 참조를 함께 삭제해도 탐지한다. `missing_effect`, `duplicate_effect`, `unexpected_effect`, `effect_identity_or_ownership_mismatch`를 구분해 개수가 같은 치환도 거부한다.

현재 정규화 스키마에는 팝업 자체의 효과 ID 배열이 없다. 따라서 각 효과의 `popup_record_id` 역참조를 모아 팝업별 기대 ID 목록과 대조한다. 없는 팝업 필드를 추정해서 만들지 않는다. 원문에 효과가 없는 표현은 빈 기대 집합으로 정상 처리한다.

정확한 효과 ID가 저장 레코드·참조에서 모두 사라졌어도, 원문에서 해당 ID에 대응하는 위치와 종류가 실제 확인될 때 페이지 검색 후보로 찾는다. 이것은 누락 진단용 검색 근거이며 정상 레코드 재생성이 아니다. 본/추가/page_context 효과를 서로 옮기거나 합치지 않는다.

원문 파싱과 검증 결과 캐시는 **한 search 호출 안에서만** 공유한다. 효과 ID 검색과 상세 검증이 같은 페이지를 파싱하는 횟수는 1회이며, 다음 조회에서는 이전 PASS를 재사용하지 않는다. 필터 밖 오류를 진단하지 않고 필터 안 오류는 결과 limit·추가 자료 limit 전에 보존한다.

### 명령·집중 검증 기록

프로젝트 루트에서 다음 명령을 실행했다. `before`는 수정 전 1회 실행한 재현/보존 기록 단계이며 기존 기준을 덮어쓰지 않았다.

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/audit_character_effect_fix.py before
& $python -X utf8 -B scripts/audit_character_effect_fix.py after
```

`after`는 기존 `scripts/test_character_lookup.py`와 신규 `scripts/test_character_effect_integrity.py`를 실행한다. 실제 argv·종료 코드·테스트 본문은 [execution.json](effect_integrity/execution.json), 격리 CLI 실행 명령·결과 파일은 [cli_execution.json](effect_integrity/cli_execution.json)에 기록한다.

최종 결과: **기존 Character 집중 테스트 6개 PASS / exit 0**, **신규 효과 완전성 테스트 5개 PASS / exit 0**, **CLI 6사례 × Markdown/JSON = 12회 모두 exit 0 및 본문 검사 PASS**. `before` 기록 명령과 최종 `after` 감사 명령도 exit 0이다. 보호 파일 **4,876개 변경 0개 / PASS**이며 기존 해시 기준 파일 자체도 보존했다.

신규 검사는 단일/전체 본 효과 삭제, 레코드+참조 동시 삭제, 개수 유지 중복/치환, 추가 팝업/page_context 효과 삭제, 원래 효과 없는 HTML 표현, 같은 Store에서 이전 PASS 이후 손상, 필터 제외, 정상·손상 혼재와 `--limit 1`, `--character-extra-limit 0`을 포함한다. Colossal Capacity 본 효과는 원문에서 1개이므로 해당 표현의 단일 삭제와 전체 삭제 결과는 같다. 개수 유지 중복 검사는 효과가 복수인 다른 저장 페이지를 선택한다.

CLI 격리 검사는 별도 프로세스에서 메모리 입력만 변경하고 `runpy`로 실제 `scripts/search_corpus.py` 진입점을 실행한다. 정상 이름, 손상 이름/효과 ID, 참조까지 지운 ID, 혼재 `*`, 필터 제외를 각각 Markdown/JSON으로 실행한다. exit 0뿐 아니라 상태, 공식 원문 유지, 한국어 상세 제외, 누락 진단 본문을 검사한다. 혼재 결과에서는 **다른 정상 페이지의 상세는 유지**한다.

첫 신규 테스트 실행은 fixture 오류 2건으로 exit 1이었다. 효과가 하나인 Colossal Capacity에서 대체 중복 행을 찾는 fixture를 복수 효과 페이지로 바꾸고, 혼재 검색에서 모든 한국어 상세를 금지하던 잘못된 테스트 기대를 손상 페이지 제외로 수정했다. [첫 실행 기록](effect_integrity/initial_test_execution.json)을 보존했으며 생산 코드의 검증을 완화하지 않았다.

### 변경·보존 범위

변경한 기존 파일은 `scripts/character_lookup.py`와 이 보고서다. 신규 파일은 `scripts/test_character_effect_integrity.py`, `scripts/audit_character_effect_fix.py` 및 `docs/character_lookup/effect_integrity/`의 재현·실행·해시 증거다. 기존 raw·collection·manifest·정규화·DB·보호 기준을 수정하지 않는다. [작업 전 4,876파일 해시](effect_integrity/protected_before.json)와 [작업 후 비교](effect_integrity/preservation.json)를 별도로 남겨 기존 기준을 보존한다.

관련 없는 전수 정규화/수집 감사, 웹 요청, 재수집은 실행하지 않았다. 아래의 최초 조회 구현 집계와 이번 집중 검증 집계는 서로 다른 실행 범위다.

상태: **AUDITED_PARTIAL**. 완료 범위는 검토된 공식·한국어 저장 자료의 읽기 전용 CLI 조회다. 웹 요청, 재수집, 정규화 재생성, 운영 DB 병합, override 적용은 하지 않았다.

## 구현 범위

기존 `search_corpus.py`에 `--character`를 추가했다. `--character-kind`, `--character-class`, `--character-ascendancy`, `--character-extra-limit`과 기존 `--json`, `--limit`, `--output`을 사용한다. [사용법과 복사 가능한 명령](README.md)을 제공한다.

클래스의 중첩 전직, 노드의 ascendancyId, overridePairs 소유 관계를 별도 근거로 표시한다. 공식 이름·내부 ID·skill/hash·pointer와 한국어 출처 행·표현·팝업 ID·URL을 검색하며 식별 공간과 정확/부분 일치 근거를 남긴다. 동일 레코드의 반환 중복은 줄이되 검색 근거와 관계는 보존한다. 일반 nodes도 공통 원본 참조를 위해 조회하며 게임 내 전직 패시브 수로 합산하지 않는다.

공식 원문과 한국어 상세는 별도 영역이다. 한국어 본 팝업 효과와 추가 팝업·page_context를 합치지 않는다. 추가 영역의 전체·표시·생략 수와 원문 경로를 제공하며 정확한 로컬 ID 검색은 표시 제한과 별개로 해당 원문 레코드를 반환한다. grantedSkill은 원문 중첩 자료로 유지하며 이름으로 젬에 연결하지 않는다.

`id_hash_match`는 식별 문자열 일치다. 효과·버전 동일성이나 인게임 적용 확인을 의미하지 않는다. 공식 `commit_labeled_0.5.5`, PoE2DB `version_unconfirmed`, 기존 baseline `0.5`를 구분하며 이 조회에 baseline을 섞지 않는다. null·빈 문자열·필드 부재도 구분해 표시한다.

## 입력·검사 단위

| 단위 | 수 |
|---|---:|
| 공식 classes | 12 |
| 공식 중첩 ascendancies | 25 |
| 공식 nodes(root 포함) | 5,153 |
| 공식 skillOverrides | 80 |
| override pair 검색 ID | 74 |
| 한국어 저장 페이지 | 212 |
| 인덱스 출처 행 | 209 |
| 상세 표현/공식 연결 ID | 211 |
| 본 팝업 / 추가 팝업 | 211 / 62 |
| 한국어 로컬 레코드 ID 검색 검사 | 39,787 |
| 전체 식별자 검색 검사 합계 | 45,763 |

이는 출처·식별자 단위다. 현재 플레이 가능한 클래스/전직 수나 서로 다른 게임 패시브 수가 아니다. 전체 검사 단위별 결과는 [all_id_queries.json](all_id_queries.json), 최종 집계는 [validation.json](validation.json)에 있다.

## 대표 실제 출력

각 사례의 Markdown과 JSON을 실제 CLI로 생성하고 본문·반환 상태를 검사했다. 아래의 `linked`는 조회 연결 상태이며 하위 원문의 불확실성 상태를 대체하지 않는다.

| 검색 | 결과 | 직접 확인한 구분과 출력 |
|---|---|---|
| Warrior + classes | linked, 1 | [클래스와 중첩 전직](class.md) · [JSON](class.json) |
| Titan | linked, 2 | 전직 레코드와 시작 노드를 별도 반환: [출력](titan.md) |
| 엄청난 역량 | linked, 1 | Colossal Capacity 공식/한국어 원문: [출력](colossal.md) |
| 키타바의 각인 | linked, 2 | 16276·60913 유지: [출력](kitava.json) |
| /skillOverrides/390 | linked, 1 | Rupture the Flesh와 Abyssal Lich 23352→390 원문 관계, 미적용: [출력](rupture.json) |
| 38813 | linked, 1 | Devotion to the King의 hash_only_match와 공식 null/빈 이름 유지: [출력](devotion.json) |
| Abyssal Lich 페이지 URL | linked, 1 | structure_unconfirmed·identifier_table_absent 유지: [출력](abyssal_context.json) |
| Heat of the Forge | linked, 1 | grantedSkill·본 효과·추가 팝업 분리: [출력](heat.json) |
| /nodes/58058 | linked, 1 | 한국어 상세 없이 공식 원문 제공: [출력](official_only.json) |
| Colossal Capacity + Monk 필터 | filtered_out, 0 | [현재 필터에 해당하는 결과 없음](filtered.md) |
| Titan + Fabricated 클래스 | invalid_filter, 0 | [잘못된 필터](invalid.json) |
| 존재하지 않는 검색어 | not_found, 0 | [저장 자료 없음](missing.json) |

## 오류와 필터 정책

- `not_found`: 일치하는 저장 자료 없음. `filtered_out`: 검색 일치는 있으나 확인된 공식 관계 필터에서 제외됨. `invalid_filter`: 필터값이 공식 조회 범위에 없음.
- `linked`: 정상 연결된 결과. `linked_with_errors`: 정상 결과와 연결 오류 진단이 함께 있음. `link_validation_failed`: 정상 연결 결과 없이 연결 검증 실패가 있음. 상세 상태 정의는 [README](README.md)에 기록했다.
- 필터 밖 자료는 연결 검증·진단에서 제외한다. 필터 안의 오류는 `--limit` 이전에 수집하므로 표시 제한으로 숨기지 않는다. 손상된 상세를 정상 상세나 단순 자료 부재로 반환하지 않는다.
- 한국어 사이트 소속 이름·페이지 URL은 검색 근거이며 공식 소속 필터의 확정 근거가 아니다. nodes/skillOverrides의 식별자 충돌은 복수 후보로 유지한다.
- 데이터 조회 상태는 CLI 본문/JSON에 제공하며 실행 종료 코드는 0이다. CLI 옵션 사용 오류는 argparse 종료 코드 2로 구분한다.

## 실제 실행·검증

작업 디렉터리는 프로젝트 루트이며 Python 경로는 다음과 같다.

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/audit_character_lookup.py
& $python -X utf8 -B scripts/test_character_lookup.py
& $python -X utf8 -B scripts/search_corpus.py '키타바의 각인' --character --json
& $python -X utf8 -B scripts/search_corpus.py '/skillOverrides/390' --character --character-ascendancy Witch3b
```

감사 명령은 집중 테스트와 실제 CLI를 실행한다. 위 테스트 및 조회 명령의 실제 argv·종료 코드·출력 SHA-256은 [execution.json](execution.json)에 기록했다. 개별 예시마다 명령은 서로 다르며 전체 기록을 실행 근거로 사용한다.

- 최종 감사 **PASS / exit 0**. 집중 회귀 **6개 PASS / exit 0**. 잘못된 연결, 식별 공간 충돌/복수 후보, 필터 제외, 표시 제한 중 오류 보존, 본/추가 효과 혼입, 표현·출처 행 연결 손상 탐지를 확인했다.
- 전수 식별자 **45,763건**에서 반환 원문·로컬 레코드·관계와 진단 상태를 대조했다.
- 대표 **12사례 × Markdown/JSON = 24 CLI 실행**, 모두 exit 0이며 본문·반환 레코드·상태도 검사했다. invalid_filter/filtered_out/not_found의 0은 위 실행 정책에 따른 것이다.
- 기존 젬 설명·Supported By·고유 기본/상세·기존 Modifiers·한국어 Modifiers **6개 대표 JSON**은 작업 전후 출력 바이트 SHA-256이 동일하다. [변경 전](regression_before.json) · [변경 후](regression_after.json).
- 첫 감사는 Titan의 검색 근거 순서가 프로세스마다 달라지는 비교 실패로 **exit 1**이었다. 소유 레코드 순회 순서를 정렬해 결정적으로 출력하도록 수정했다. 원본 데이터 변경은 없으며 최종 재실행이 통과했다. [초기 실행 기록](initial_execution.json)을 보존했다.

## 보존·변경 파일

[작업 전 보호 목록](preservation_before.json)의 **4,842파일 변경 0개**. 기존 보호 기준을 덮어쓰지 않았으며 raw·collection·manifest·공식/한국어 정규화·DB·기존 조회 산출물을 보존했다. 승인된 변경 대상 STATUS.md와 search_corpus.py 및 새 조회 문서/코드는 이 보호 집합과 구분한다.

변경/생성 파일: `scripts/search_corpus.py`, `scripts/character_lookup.py`, `scripts/test_character_lookup.py`, `scripts/audit_character_lookup.py`, `docs/character_lookup/`의 사용법·보고서·예시·실행/보존 증거, `STATUS.md`.

## 남은 공백과 후속 작업

Abyssal Lich 저장 HTML의 PassiveSkills 링크 16개(서로 다른 URL 16개)를 저장 페이지 URL 집합과 다시 대조했다. **10개 URL은 미수집**이며 원문 링크·위치와 함께 [abyssal_followup.json](abyssal_followup.json)에 남겼다. 후보 URL을 이름에서 생성하거나 이번에 수집하지 않았다. 이 수치는 게임 패시브 수로 해석하지 않는다.

영어 후보 212개는 not_collected다. 한국어 전체 전직 수집 완료, live 버전 인증, 효과·버전 동일성, 게임 내 배분/장착/부여 스킬 동작, override 적용은 미완료다. 공식 미선언 전직 ID와 미해결 참조도 원문 상태를 유지한다. 이번 검증은 저장 자료 조회와 변경 경로에 집중했으며 관련 없는 전체 감사를 반복하지 않았다. **조회 구현 완료와 전직 자료 전수 확보 완료를 구분하고 AUDITED_PARTIAL을 유지한다.**
