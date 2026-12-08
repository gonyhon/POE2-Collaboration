# 한국어 전직 상세 검증 수정 및 별도 정규화

2026-09-18 · **AUDITED_PARTIAL**. 기존 검증기 수정·테스트 통과 후 저장 원문 정규화를 진행했다. 웹 요청·재수집·조회 연결·DB 병합·override 적용은 하지 않았다.

## 1. 기존 검증기 결함 수정

수정 전 원본 Colossal Capacity의 저장 조사 객체를 격리 복제해 검사했다. 정상 자료는 PASS였고, 표의 expression_id를 `Fabricated:table:0`으로 바꾸거나 HTML은 그대로 두고 효과 text를 `Fabricated effect 999%`로 바꾼 자료도 **잘못 PASS**했다. [수정 전 결과·검증기 해시](before_reproduction.json)에 기록했다. 실행은 지정 Python의 `-X utf8 -B -` 표준입력 스크립트로 verify_page를 호출했으며 exit 0이었다.

수정 후 표 expression_id와 연결 expression_id를 요청 URL·원본 표 위치에서 각각 계산하고 서로 대조한다. 효과는 검증 전용 HTMLParser로 다시 추출하며 공백을 합치거나 제거하지 않는다. HTML/text/offset 불일치를 구분한 FAIL 진단을 반환한다. 기존 검증 CLI에 `--pages` 격리 입력과 `--output` 별도 결과 경로를 추가했다. 기본 실행은 기존 조사 validation.json을 덮어쓰지 않는다.

기존 **8개 테스트**와 신규 **2개 테스트 메서드(정상 다중 팝업 1개 + CLI 변조 8사례)**가 통과했다. 변조 사례는 표 ID, 연결 ID, 효과 text, HTML, offset, 다른 효과의 text, 다른 효과 블록, 다른 페이지의 표 ID다. 모두 실제 CLI **FAIL/exit 1**이며 정상 자료는 PASS다. [개별 명령·본문·종료 코드](review_mutations.json).

초기 신규 테스트는 Called Shots를 다중 implicitMod 사례로 잘못 선정하여 fixture 사전조건에서 실패했다(exit 1). 실제로 Called Shots는 팝업은 여러 개지만 implicitMod는 1개다. 원문에서 두 단위 모두 복수인 Warcaller’s Bellow로 교체한 뒤 10개 테스트가 통과했다. 기대 개수에 맞게 원문이나 추출 결과를 바꾸지 않았다.

기존 재개 테스트는 네트워크를 차단하는 검사에 더해 save를 mock하여 보호된 collection/runs.json까지 쓰지 않도록 바꿨다. 원래 수집기를 실행하여 새 응답을 받거나 기존 조사 산출물을 재생성하지 않았다.

## 2. 실제 정규화 단위

|단위|원문에서 재집계한 수|
|---|---:|
|index source row / 서로 다른 상세 URL|209 / 209|
|한국어 제목 종류|208|
|전체 page|212|
|index_candidates / representative_extras|209 / 3|
|영어 후보(not_collected)|212|
|속성 표 expression|211|
|전체 popup|273|
|본 전직 popup / 추가 popup|211 / 62|
|implicitMod 효과 블록|1,123|
|추가 explicitMod·qualityMod 블록|691|
|data-hover 앵커|15,643|
|한국어·영어 언어 전환 앵커|424|
|SVG 및 자손 그림 요소|21,422|

hover·SVG 집계는 메뉴와 관련 그림 맥락을 포함한 **출처 요소 수**이며 노드나 게임 관계 수가 아니다. 효과 본문 추가 링크는 인덱스 후보로 승격하지 않았다. SVG 선의 방향을 선행 조건·포인트 비용·배분 규칙으로 해석하지 않았다.

implicitMod 1,123개는 본 전직 팝업 내부 348, 추가 팝업 내부 5, 팝업 밖 page_context 770개다. 추가 explicitMod/qualityMod 691개는 추가 팝업 내부 486, page_context 205개다. 페이지의 모든 효과를 본 전직 효과로 합치지 않았다.

## 3. 본 표현·추가 팝업 분리

본 표현은 명시 `ascendancyPassivePopup` 211개다. 나머지는 GemPopup 47, gemPopup 7, monsterNormalPopup 2, notablePopup 1, keywordPopups 3, NormalItemPopup 2개다. 대소문자와 popup class를 그대로 보존한다. 이 273개를 전직 노드 273개로 세지 않는다.

본 전직 팝업과 Attr 표는 현재 페이지별 하나씩 존재하는 문서 맥락으로 연결한다. 다른 GemPopup·keyword·item 팝업은 본 expression에 연결하지 않는다. 각 효과의 소유 팝업은 원문 위치 포함 관계로 확인한다. HTML id가 없는 popup_id는 null이며 로컬 record_id와 구분한다. 부여 스킬 이름·그림·링크로 젬 Corpus 안정 ID를 생성하지 않는다.

## 4. 공식 연결 상태

- `id_hash_match` 210개: **nodes 209 + skillOverrides 1**.
- `hash_only_match` 1개: Devotion to the King의 hash 38813. 공식 id=null, name=""을 보존한다.
- `id_only_match`, `conflicting_identifiers`, `multiple_candidates`, `official_target_not_found`: 현재 관측 0개. 충돌·복수 후보 분기는 격리 입력으로 검사했다.
- Abyssal Lich 1페이지: `structure_unconfirmed` 및 `identifier_table_absent`. 공식 연결 객체를 가짜로 생성하지 않는다.

Rupture the Flesh는 `/skillOverrides/390`과 소유 `/classes/1/ascendancies/3/overridePairs/23352`의 23352→390 근거를 유지한다. 신규 unresolved.json에서 `representative_scope`로 분류하여 정상 연결을 실패와 구분했다. 기존 조사 unresolved.json은 수정하지 않았다.

동명 키타바의 각인은 별도 URL·ID·hash(16276/60913)와 공식 nodes로 유지했다. 식별 문자열 일치는 효과/버전 동일성·인게임 적용 인증이 아니다. PoE2DB는 version_unconfirmed, 공식 자료는 commit_labeled_0.5.5, 기존 baseline은 0.5로 구분한다.

## 5. 검증과 재현

기존 검증기와 신규 검증기를 모두 실행했다. 신규 검증기는 생산 Document와 별도인 AuditHTML로 표·팝업·효과·HTML/text/순서/offset·소유 관계를 재산출한다. 공식 후보는 고정 공식 바이트를 SHA-256/Git blob 검증 후 읽고 별도 ID/hash 검사로 계산한다. 원문 수치를 기대값으로 고정하지 않았다.

정규화의 literal 조각과 레코드 raw.html을 조합하여 **212페이지 전체 원문 바이트를 재조립**했다. 효과 텍스트를 독립 재추출해 대조했다. 동일성은 HTML·문자·식별 근거 보존에 관한 것이며 게임 의미 인증이 아니다.

신규 집중 검사는 **4개 테스트 메서드**에 15개 변조 행렬, 저장 HTML 해시 손상, ID/hash 충돌·공간 복수 후보, 실제 CLI 실패를 포함한다. 동명 오결합·추가 팝업을 본 표현에 연결·본/추가 혼합·표 ID·효과 text·hash-only 승격·source row/page/offset·정상 대표 실패 오분류·근거 없는 진단/공식 연결·표/팝업/효과 누락을 검사한다. [변조 진단](normalization_mutations.json) · [실제 실패 CLI](normalization_failure_cli.json).

재실행은 임시 경로에 생성 후 normalized/index/official_links/unresolved JSON과 INDEX.md의 바이트 해시를 비교한다. [최종 감사·동일성·보존 결과](audit.json) · [신규 검증 결과](validation.json) · [기존 검증 결과](legacy_validation.json).

실제 Python 경로는 `C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`다. 프로젝트 루트에서:

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/normalize_ascendancy_details.py
& $python -X utf8 -B scripts/audit_ascendancy_normalized.py
```

감사는 기존 8개 테스트 → 신규 검증기 수정 테스트 → 기존 validator → 신규 validator → 정규화 집중 테스트 → 임시 재생성 → 신규 validator 순서로 실행한다. 실제 개별 명령·stdout/stderr·종료 코드는 [execution.json](execution.json)에 있다. 정상 명령은 exit 0, 의도적 손상 CLI는 FAIL/exit 1이다.

## 6. 변경·보존

- 기존 코드 수정: verify_ascendancy_details.py, test_ascendancy_details.py.
- 신규 코드: ascendancy_html_audit.py, test_ascendancy_review.py, normalize_ascendancy_details.py, validate_ascendancy_normalized.py, test_ascendancy_normalized.py, audit_ascendancy_normalized.py.
- 신규 산출물: derived/ascendancy_details의 JSON 4개와 INDEX.md; docs/ascendancy_details의 스키마·보고·감사 기록.
- 문서 갱신: STATUS.md. 기존 조사 산출물은 보존하며 수정 설명은 본 보고서에 기록한다.

작업 전 raw·DB·collection·기존 derived·research **3,085파일**을 별도 보호 목록에 기록했다. 과거 보호 기준도 기존 validator에서 그대로 대조한다. 보호 집합은 겹치므로 합산하지 않는다. 기존 해시 기준을 덮어쓰지 않는다. 정상 검증 출력도 별도 docs 경로에 저장한다.

## 7. 남은 공백과 다음 단계

영어 후보 212개는 not_collected이며 기존 영어 2페이지는 previous_local_source 참조만 유지한다. CDN hover 추가 수집 없음. 내부 stat 문장 대응, 효과/버전 동일성, grantedSkill 안정 ID, 인게임 검증, SVG 배분 의미와 대체 레이어 적용은 미완료다.

**읽기 전용 조회 연결 단계로 진행할 수 있는 자료 기반은 확보했다.** 다음 구현은 source row/page/expression/popup 범위를 명시하고, 본 팝업과 추가 맥락을 분리하며, hash-only·structure_unconfirmed·영어 미수집 상태를 출력해야 한다. 이번에는 search_corpus.py를 변경하지 않았다. 전체 상태는 **AUDITED_PARTIAL**이다.
