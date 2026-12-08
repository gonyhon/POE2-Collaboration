# 공식 패시브 효과 검색·종류 구분

최신 상태: **공식 패시브 표시 문구 검색·종류 구분 단계 마감 / AUDITED_PARTIAL**. 최신 독립 재검토 출처와 한계는 다음 절에 기록한다. 아래 최초 구현·수정·검증 및 대기/보류 상태는 당시 이력으로 보존한다.

## 표시 문구 검색·종류 구분 단계 마감과 독립 재검토

2026-09-18 **사용자 전달 독립 재검토 결과**: 전직 선언 상태 오표시 및 필터 검증 순서 결함 해소, 이번 수정과 직접 관련된 회귀에서 새 필수 결함 없음. 현재 코드로 신규 3개+기존 24개, 총 **27개 테스트 및 독립 재현 통과가 보고됨**에 따라 **공식 패시브 표시 문구 검색·종류 구분 단계 마감**을 기록한다.

증거 원래 경로는 `C:/Users/gonyh/AppData/Local/Temp/filter_review_a47xvni0`이다. 접근 가능한 하위 디렉터리 포함 **28파일**을 [프로젝트 별도 증거 경로](../../research/character_lookup_review/filter_review_a47xvni0/)에 원본 바이트 그대로 복사했다. [파일별 원래 경로·보존 경로·양쪽 바이트 수·양쪽 SHA-256·대조 결과·복사 UTC](filter_review_provenance.json)를 제공한다. 모든 파일의 바이트와 해시가 일치하며 복사·대조 명령은 `python.exe -X utf8 -B -`, exit 0이었다. 파일 내부의 경로·기록은 수정하지 않았다.

이번에 직접 확인한 범위는 저장 증거 열람과 복사 대조다. `tests.json`의 7개 모듈 합계 27테스트·모든 exit 0, `independent_results.json`의 선언 대조·변조·복원·원문 부재 조사, `independent_cli.json` 및 `additional.json`의 CLI 출력을 읽었다. `preservation.json`에는 검토 당시 5,202파일 추가/삭제/변경 없음이 기록돼 있다. 이 기록의 재실행 주체는 독립 검토이며 이번 마감 작업에서 스크립트나 테스트를 재실행한 결과가 아니다. 두 결함 해소·새 필수 결함 없음이라는 종합 판정의 출처는 사용자 전달 독립 재검토다.

**역사적 증거 한계:** 과거 `normal_before.json` 경로 오류([실패 기록](filter_integrity/baseline_path_failure.json))와 [재실행 기록](filter_integrity/execution.json), [기대값 사본 근거](filter_integrity/normal_baseline_provenance.json)를 그대로 보존한다. 당시 실패와 재실행 사이의 제품 코드 해시 기록이 없으므로, 그 구간의 코드 불변 여부까지 독립 입증하지 못했다. 아래 당시의 ‘제품 코드를 바꾸지 않았다’는 문장은 작업 당시 보고이며 독립 입증된 사실로 승격하지 않는다. **현재 코드의 독립 재실행 통과는 확인된 별도 기록이며 이 역사적 한계를 소급 해소하지 않는다.**

이번 변경은 STATUS.md, Character 조회 REPORT.md, 본 문서와 새 증거/provenance에 한정한다. 기능·원본·collection·정규화·DB·과거 증거 및 보호 기준을 변경하지 않고 새 수집·정규화 재생성·테스트 재실행·전체 감사를 하지 않았다. 이 마감은 저장 공식 표시 문구 검색·원문 종류 구분 범위이며, 한국어 효과/버전 동일성·게임 동작 정확성·전체 Corpus 완성을 뜻하지 않는다. **AUDITED_PARTIAL 유지**.

상태: **공식 패시브 효과 검색·종류 구분 구현 완료·독립 검토 대기 / AUDITED_PARTIAL**. 사용자 선택에 따라 앞선 조사에서 권장 후보였던 인접 관계가 아닌 효과 검색을 구현했다. 자체 검증은 독립 검토나 게임 정확성 인증이 아니다.

## 범위와 데이터 계약

기존 `search_corpus.py --character`에 `--character-search stats`, `--character-scope`, 반복 가능한 `--character-flag`를 추가했다. [사용법과 실행 예시](README.md#공식-패시브-표시-문구-검색종류-구분)를 참조한다. 기본 identity 모드와 새 옵션 없는 출력은 그대로 유지해 이름·ID·pointer의 기존 우선순위를 바꾸지 않는다.

입력은 기존 공식 정규화 및 고정 커밋 `bd87e6512c92b868542eddfb1ba4ea8b6dc2da36` 원본이다. 검색은 현재 Store의 공식 stats를 읽고 고정 원본과 불일치가 있으면 진단한다. 정규화 파일이나 원본을 재생성하지 않는다. stats는 표시 문자열이며 대괄호·마크업·수치·단위·순서를 유지한다. 문구 정제·자동 번역·효과 합산·내부 stat 대응은 하지 않는다.

`match_evidence`의 stats 근거: `record_id`, `space`(nodes/skillOverrides), `pointer`(해당 stats 배열 위치), `field=stats`, `array_index`, `value`(원문), `match=exact/substring/all`, `normalization`, `matched_owner`. 같은 레코드의 복수 문구와 중복 문구 위치를 모두 보존하고 동명 레코드/식별 공간은 합치지 않는다. 공식 URL·커밋 상태·수집 시각은 결과의 `official.source`를 그대로 제공한다.

`passive_classification`: `scope`, `scope_basis`, `flags`, `ascendancy`, `stats`, 해석 주의 문구. stats.state는 absent/null/empty_array/string_array/unsupported_structure다. flags의 absent/null/present(boolean true 또는 false)/unsupported_structure도 구분한다. 겹친 true를 하나로 축약하지 않는다. ascendancyId가 있으면 노드의 전직 구조 분류이며 declared/undeclared를 별도로 제공한다. root/override는 영역과 key로 구분하며 general은 게임 배분 가능성을 인증하지 않는다.

stats 모드의 검색 발견 단계는 scoped 데이터의 구조 오류나 stats 변조·삭제도 후보 진단으로 유지한다. 클래스/전직·구조/플래그 필터 뒤에 진단하고 표시 제한 전에 검증한다. 정상 무문구 상태는 실패가 아니다. 원문과 다른 stats 또는 지원하지 않는 stats는 정상 검색 결과로 반환하지 않는다. 정상 결과가 함께 있으면 linked_with_errors, 오류만 있으면 link_validation_failed다. 정상 무일치·필터 제외·잘못된 필터는 기존 상태 정의를 따른다.

현재 고정 원본의 nodes stats는 부재 1(root), 빈 배열 658, 나머지는 문자열 배열이며 skillOverrides 80개도 문자열 배열이다. null·비지원 구조는 격리 검사로 다룬다. 정상 원문 조회에서 부재나 빈 배열을 효과 0으로 해석하지 않는다.

## 독립 기대값·집중 검증

새 테스트는 저장 공식 원본 `research/character_source_probe/sources/cb2bea1941d74198815c.bin`을 직접 읽고, 생산 검색 함수를 호출하지 않는 별도 순회로 stats 문구/위치와 구조·원문 true 플래그·전직 소속의 기대 집합을 계산한다. [대조 결과](passive_search/independent_comparison.json)에 검색어별 기대 레코드 수를 기록한다. 이름 중복, 한 레코드의 복수 문구, nodes/skillOverrides, 일반/전직/root/대체, 플래그 교집합, 클래스+전직 조합, 대소문자·표시 제한·빈 결과·잘못된 필터를 검사한다.

동일 Store에서 실제 stats를 변경·삭제·비지원 자료형으로 바꾸고 복원하여, 현재 입력 반영·공식 원문 불일치 진단·정상 복귀를 검사한다. 내부 색인은 직접 변경하지 않는다. 격리된 공식 원본/정규화 쌍에서는 null·빈 배열·비지원 구조와 중첩 true·명시 false·부재를 검증한다. 기존 한국어 상세/귀속 미확정·효과 완전성·후보 변조·원문 근거 부재·동일 Store 테스트도 관련 범위에서 실행한다. 전수 ID 감사·전체 Corpus 감사는 하지 않는다.

최초 실행은 테스트가 Bow Mastery의 stats[0]을 가정했으나 실제로 빈 배열이어서 exit 1이었다. [최초 기록](passive_search/initial_execution.json)을 보존했고, 원본에서 문구가 있는 일반 레코드를 찾아 변경/복원 검사하도록 고쳤다. 생산 코드를 완화하지 않았다.

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/test_character_passive_search.py audit
```

실제 하위 테스트 명령·종료 코드·stdout/stderr는 [execution.json](passive_search/execution.json), 실제 대표 CLI 명령·종료 코드는 [cli_execution.json](passive_search/cli_execution.json)에 있다. Markdown/JSON 모두 배열 위치·원문·커밋 상태·반환 상태를 검사한다. 예시는 공식 Damage 문구의 override 범위이며 적용된 트리 효과가 아니다.

최종 결과: 신규 집중 **5개**, 원문 근거 부재 **2개**, 후보 변조 **3개**, Character 대표 **6개**, 효과 완전성 **5개**, 동일 Store **3개**, 총 **24개 PASS**, 모든 테스트 명령 및 실행기 **exit 0**. 기존 정상 출력 6개 동일성도 통과했다. 실제 대표 Markdown/JSON 2회 exit 0, 기존 효과 격리 CLI 12회, [새 옵션 CLI 3조합](passive_search/option_cli.json)(invalid_filter/filtered_out 각각 exit 0, Character 없이 전용 옵션 사용은 기대한 argparse exit 2), [도움말 확인](passive_search/help_execution.json)(exit 0)을 기록했다.

독립 기대값 비교는 7조합 모두 일치했다: `Grants 1 Passive Skill Point` 4레코드, override의 `Damage` 36, 문구를 가진 일반 isKeystone 33, 문구를 가진 일반 isJewelSocket 1, Warrior/Warrior3 전직 문구 보유 23, `bow damage`와 의도한 무일치 검색 각각 0이다. `bow damage`는 가공하지 않은 원문에 해당 연속 문자열이 없어 0이며 마크업을 제거한 자연어 검색을 구현했다는 뜻이 아니다. 같은 레코드의 복수 문구 위치까지 기대값과 대조했다. `*` 결과 수를 해당 종류의 전체 노드 수로 해석하지 않는다.

## 변경·보존·한계

기존 변경: `scripts/character_lookup.py`, `scripts/search_corpus.py`, `docs/character_lookup/README.md`, `REPORT.md`, `STATUS.md`. 신규: `scripts/character_passive_search.py`, `test_character_passive_search.py`, 본 문서 및 `passive_search/` 실행 증거. 새 정규화·색인 파일을 만들지 않고 현재 Store에서 처리한다.

[작업 전 보호 해시](passive_search/preservation_before.json)·[작업 후 비교](passive_search/preservation.json). 기존 원본·collection·정규화·DB·검토 증거·보호 기준을 보존한다. 한국어 추가 수집/번역·효과 해석/합산·인접 관계/경로·override 적용·게임 배분 규칙은 범위 밖이다. 한국어 자료가 표시돼도 공식 stats와 한국어 문구의 효과/버전 동일성을 확정하지 않는다.

보호 대상 **5,119파일 변경 0개**다. 이번 완료는 저장 공식 표시 문구 검색과 원문 종류/구조 분류이며 **독립 검토 대기 / AUDITED_PARTIAL**이다.

## 선언 상태·필터 검증 순서 수정

**선언 상태·필터 검증 순서 수정 완료·독립 재검토 대기 / AUDITED_PARTIAL**. 이번 자체 검증을 독립 검토 통과로 기록하지 않으며 효과 검색 단계 마감은 보류한다.

### 두 결함의 수정 전 재현

수정 전에 동일 Store의 실제 정규화 메모리 입력을 변경하고 기존 CLI 진입점을 Markdown/JSON으로 실행했다. [before.json](filter_integrity/before.json)에 인자·exit·각 전체 출력이 있다. `/nodes/41311`의 Templar1은 소속 근거가 undeclared인데 새 분류에서 declared였다. `/nodes/18684`의 isKeystone만 true→false로 바꾸고 stats는 그대로 두면 general+isKeystone의 identity(pointer 검색)·stats(원문 첫 문구 검색) 모두 filtered_out·진단 없음이었다. 각 변경 뒤 원래 입력으로 복원했다. 내부 색인은 직접 변경하지 않았다.

### 원인과 수정

첫 원인은 defaultdict에 조회 편의를 위해 만들어진 빈 전직 색인 key까지 선언으로 판정한 것이다. 고정 공식 classes의 중첩 ascendancies를 읽어 실제 선언 pointer 목록을 만들고 **비어 있지 않은 선언 목록**만 declared로 인정한다. `passive_classification.ascendancy.declaration_pointers`를 추가했다. 이름·ID key 존재만으로 선언하지 않는다.

두 번째 원인은 현재 입력의 플래그·scope·소속으로 먼저 제외한 뒤 `validate_official`을 호출한 순서다. 필터 근거를 고정 원본에서 별도로 읽는다. nodes/skillOverrides 영역·root key·ascendancyId 존재, 원문 true 플래그, 클래스 중첩·classStartIndex·ascendancyId·override 소유 관계가 대상이다. 클래스/전직 필터 값 해석도 이 근거를 사용한다. 같은 원인의 scope/기존 소속 필터 경로까지 수정했고 override를 적용하지는 않는다.

원본상 필터 안이면 현재 레코드의 원문 검증이 실행돼 변조를 진단하며 정상 결과에서 제외한다. 원본상 필터 밖인 정상 자료 및 해당 범위 밖 손상은 제외하는 기존 정책을 유지한다. false/부재→true로 현재 값을 바꿔도 원본상 필터 밖이면 통과시키지 않는다. 원본 레코드를 확인할 수 없으면 현재 값으로 포함/제외하지 않고 `filter_scope=unconfirmed` 진단을 남긴다. API limit=0/1에서 진단은 유지하고 CLI는 기존 양수 limit·정상 처리 exit 0 정책을 유지한다.

### 검증 근거와 실행

새 테스트가 생산 분류 함수를 기대값 생성에 사용하지 않고 고정 원본 classes를 별도로 순회해 선언 pointer 집합을 만든 뒤, 모든 ascendancyId 보유 nodes/skillOverrides의 분류를 대조한다. 실제 재계산 결과 미선언 **204레코드·12 ID**이며 상수 기대값으로 고정하지 않았다. [원문 대조 집합](filter_integrity/test_character_filter_integrity/declarations.json)에 위치·ID를 보존한다. 대표 `/nodes/41311`(미선언)과 `/nodes/23710`(선언)의 기존 소속 근거와 새 분류도 일치 여부를 검사한다.

[after.json](filter_integrity/after.json)에 실제 CLI 정상·변조·복원, 선언/미선언 Markdown·JSON 출력과 exit를 보존한다. 손상된 18684는 정상 결과에 없고 상태는 독립 정상 결과가 있으면 linked_with_errors, 없으면 link_validation_failed다. 표현/출처는 원문대로 유지하고 손상된 분류를 정상 결과에 넣지 않는다.

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/test_character_filter_integrity.py before
& $python -X utf8 -B scripts/test_character_filter_integrity.py audit
```

before는 이미 저장된 증거를 덮어쓰지 않는다. 현재 회귀는 audit 명령을 사용한다. 각 실제 명령·stdout/stderr·exit는 [execution.json](filter_integrity/execution.json)에 있다. 과거 24개 테스트의 코드는 그대로 실행하되 테스트 출력 디렉터리만 새 경로로 주입하고, 과거 증거를 갱신하지 않는다. 정규화 재생성·원문 전수 감사·전수 ID 검색·웹 요청은 하지 않는다.

신규 검사는 선언 전수 대조, true→false·scope 변조/복원, 원본상 false/부재→true의 제외, 반복 플래그 AND, stats/identity와 limit=0/1, 전직 소속 변조/복원, 원본 대상 부재 진단을 다룬다. 최초 실행은 현재 원본에 명시 false 사례가 있을 것으로 가정한 테스트가 StopIteration/exit 1이었다([기록](filter_integrity/initial_execution.json)). 원문의 부재 사례와 격리된 명시 false 원본을 나눠 검사하도록 수정했다. 생산 검증을 완화하지 않았다.

정상·손상 혼합 사례는 [mixed_results.json](filter_integrity/mixed_results.json)에 별도 보존했다. `python.exe -X utf8 -B -`에서 같은 Store의 18684 플래그를 변조한 뒤 stats `*`+general+isKeystone로 API limit=0/1 및 CLI Markdown/JSON을 검사했고 linked_with_errors·손상 레코드 제외·진단 보존을 확인했다(exit 0).

기존 24개 테스트 실행 중 마지막 정상 출력 비교는 출력 경로 격리로 기대값 `normal_before.json`을 새 경로에서 찾지 못해 exit 1이었다([경로 오류 기록](filter_integrity/baseline_path_failure.json)). 과거 원본 기대값을 [바이트 그대로 복사·해시 대조](filter_integrity/normal_baseline_provenance.json)한 뒤 `python.exe -X utf8 -B scripts/test_character_filter_integrity.py resume`으로 마지막 모듈만 재실행했다. 제품 코드는 이 경로 수정에서 바꾸지 않았다. 기대값 재생성/재설정이 아니며 이전 통과 모듈은 그대로 보존한다. 이후 새 변경의 전체 집중 검증에는 일반 `audit` 명령을 사용한다.

### 변경과 보존

기존 변경 파일: `scripts/character_lookup.py`, `scripts/character_passive_search.py`, `STATUS.md`, 본 보고서, `docs/character_lookup/README.md`. 새 파일: `scripts/test_character_filter_integrity.py`, `docs/character_lookup/filter_integrity/` 증거. 기존 CLI 옵션·정규화 스키마·원문·collection·DB를 변경하지 않았다. [작업 전 보호 해시](filter_integrity/preservation_before.json)·[작업 후 비교](filter_integrity/preservation.json)를 제공하며 기존 기준은 재설정하지 않는다.

최종 결과: 신규 **3개** 및 기존 **24개**, 총 **27개 테스트 최종 PASS**. 마지막 재실행 모듈과 resume 실행기는 **exit 0**이며 이전 실패 기록도 execution 및 별도 파일에 남아 있다. 기존 정상 출력 6개 비교도 PASS다. 수정 후 41311은 `undeclared`·선언 pointer 빈 배열, 실제 선언 23710은 `declared`·`/classes/1/ascendancies/2`로 표시된다. 18684 손상은 정확 pointer와 stats 문구 CLI 양쪽에서 `link_validation_failed`·진단 1건·잘못된 정상 반환 없음으로 바뀌었고 복원 후 정상으로 돌아왔다. 정상 결과가 남는 혼합 조회는 `linked_with_errors`다. 수정 전 CLI 14회, 수정 후 16회, 별도 혼합 CLI 2회는 모두 정상 처리 **exit 0**이며 본문도 검사했다. 보호 대상 **5,146파일 변경 0개**. 효과 검색 단계 마감은 보류하며 **선언 상태·필터 검증 순서 수정 완료·독립 재검토 대기 / AUDITED_PARTIAL**을 유지한다.
