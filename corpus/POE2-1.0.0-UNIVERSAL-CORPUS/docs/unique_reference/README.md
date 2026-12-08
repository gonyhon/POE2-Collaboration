# 현재 snapshot 고유 아이템 조회

**AUDITED_PARTIAL**. 저장된 PoE2DB 목록 HTML의 필드 경계를 복원했다. 추가 수집이나 운영 DB 변경 없이 새 자료를 읽는다.

## 실행

```powershell
Set-Location 'C:\Users\gonyh\Desktop\POE2-UNIVERSAL-CORPUS\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2'
$python = 'C:\Users\gonyh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'

& $python -X utf8 scripts/search_corpus.py '브린핸드의 징표' --uniques
& $python -X utf8 scripts/search_corpus.py "Brynhand's Mark" --uniques --json
& $python -X utf8 scripts/search_corpus.py "Greed's Embrace" --uniques
& $python -X utf8 scripts/search_corpus.py 'Grand Spectrum' --uniques --baseline --json
& $python -X utf8 scripts/search_corpus.py 'armour:15' --uniques
```

한국어 이름, 원문 페이지 slug/URL, 조회 그룹 ID, 출처 행 ID로 검색한다. 영문명은 저장된 0.5 이름과 slug가 일치하는 **검색 후보**로 표시하며, 해당 항목·효과·베이스·변형의 동일성을 확정하지 않는다. 영문명 후보가 없는 경우 slug로 영문명을 만들어 채우지 않는다. slug 자체는 식별자로 검색 가능하다.

- 기본 출력: 현재 목록 snapshot 원문 및 필드별 보존 상태.
- `--json`: 동일 정보를 JSON으로 출력.
- `--baseline`: 과거 0.5 원본을 별도 `baseline_0_5`에 추가. 현재 필드의 빈 값을 채우지 않는다. baseline `uniques:143` 같은 행 ID도 이 옵션으로 조회 가능하다.
- `--limit`: 표시할 조회 그룹 수. 전체/표시/생략 개수를 함께 표시한다.
- `--dataset`: 고유 조회에서는 `weapon`, `armour`, `other`, `cultivated` 분류 필터.
- `--output`: 새 UTF-8 결과 파일 경로. 보호 원본 파일을 출력 경로로 지정하지 않는다.

## 원문과 변형 해석

한 페이지를 조회 그룹으로 삼고 출처 행마다 표현을 보존한다. 같은 이름만으로 그룹화하지 않는다. **445개 상세 문서와 493개 표현 변형은 고유 게임 아이템 수나 인게임 변형 수가 아니다.**

Cultivated의 48행은 일반 목록과 페이지·hover가 일치하지만, 추가 옵션 187개를 별도로 포함한다. URL 중복을 옵션 중복으로 간주하지 않고 모든 행과 옵션을 보존했다. Cultivated에 베이스·요구 블록이 없으면 일반 표현의 값을 복사하지 않는다.

원문 순서대로 이름·베이스·요구·Implicit·고유 옵션·Cultivated 추가 옵션·타락 표기를 표시한다. 각 블록의 조건 문구, 범위 토큰, 링크와 DOM 위치를 유지한다. 요구사항의 단순 숫자는 읽되 소수값도 그대로 표시한다. 인게임 반올림 규칙은 미검증이다.

`not_stated`는 원문 표기 없음, `extraction_unsupported`는 추출·해석 미지원, `link_unconfirmed`는 연결 미확정이다. 어느 상태도 게임상 0이나 없음으로 해석하지 않는다. 원문 숫자 토큰/범위 보존과 옵션의 의미론적 수치 해석은 구분된다.

현재 기본 수치 `property`와 내부 ID는 목록에 없다. 추가 피해·방어도 증가 옵션을 기본 피해·기본 방어도로 대입하지 않는다. 버전은 `version_unconfirmed`이며 manifest의 0.5.5 target은 내용 버전 인증이 아니다. baseline 차이를 패치 변경·신규·삭제로 판정하지 않는다.

## 자료와 검증

- 전체 색인: [INDEX.md](../../human_corpus/unique_reference/INDEX.md)
- 정규화 자료: [reference.json](../../derived/unique_reference/reference.json)
- 미해결 목록: [unresolved.json](../../derived/unique_reference/unresolved.json)
- 실제 사례: [EXAMPLES.md](EXAMPLES.md)
- 완료 보고: [REPORT.md](REPORT.md)

```powershell
& $python -X utf8 scripts/unique_reference.py --build
& $python -X utf8 scripts/validate_unique_reference.py
& $python -X utf8 -m unittest discover -s scripts -p test_unique_reference.py -v
& $python -X utf8 scripts/verify_unique_lookup.py
```

빌드는 별도 `derived/unique_reference/`와 `human_corpus/unique_reference/`만 생성한다. 기존 보호 자료가 최초 빌드 때와 달라지면 중단한다. 검증 스크립트는 실제 CLI·기존 validator·젬 회귀 테스트를 실행하고 이 문서 디렉터리에 실행 로그와 예시를 생성한다.

## 추가 live 상세 조회 (`--details`)

기본 `--uniques` 출력은 그대로다. `--details`를 지정하면 검토된 `collections/poe2db_unique_details/normalized.json`을 읽고 추가 상세를 별도 표시한다. 재수집·DB 병합은 하지 않는다.

```powershell
& $python -X utf8 scripts/search_corpus.py 'Brynhand' --uniques --details
& $python -X utf8 scripts/search_corpus.py 'Grand Spectrum' --uniques --details --baseline --json
& $python -X utf8 scripts/search_corpus.py 'Melting Maelstrom' --uniques --details --output flask.md
& $python -X utf8 scripts/search_corpus.py 'dd49a4ec0f787cb2:popup:0' --uniques --details --json
```

JSON은 기존 `results[].current_snapshot`과 `variants`를 유지하고 `results[].additional_live_details`를 추가한다. `--baseline`은 별도 최상위 `baseline_0_5`다. 상세의 `primary_page`는 정확한 URL·그룹 ID·전체 출처 행이 일치할 때만 연결한다. 팝업 ID·영문 하단 후보 검색은 페이지를 찾는 근거이며, 팝업 하나만 선택하거나 게임 동일성을 확정하지 않는다.

`unique_displays`, `base_displays`, `embedded_item_examples`, `cultivated_rows`, `mutation_comparison_rows`, `related_source_popups`를 분리한다. 모든 팝업을 생략 없이 표시한다. `--limit`은 조회 그룹 제한이며 표시 그룹 안의 팝업을 잘라내지 않는다. 맥락 미확정 팝업과 관련 주요 노드는 관련 원문에만 표시한다.

`related_language_pages`는 저장 HTML의 실제 링크로 접근 가능한 영문 보충 자료다. `base_source_pages`는 그 페이지의 직접 BaseType 링크로 연결되는 저장 베이스 자료다. 이 링크는 페이지 탐색 근거이며 언어·변형 동일성이나 모든 팝업에 대한 베이스 상속 근거가 아니다. 자료가 없는 베이스 수치는 0으로 채우지 않는다.

실제 출력 예시: [Brynhand](details_lookup/example_1.md), [Greed's Embrace](details_lookup/example_2.md), [Astramentis](details_lookup/example_3.md), [Grand Spectrum](details_lookup/example_4.md), [Melting Maelstrom](details_lookup/example_5.md), [Seeing Stars](details_lookup/example_6.md). 각 파일의 같은 이름 `.json`에는 baseline과 상태 필드를 포함한다.

검증 재실행: `& $python -X utf8 scripts/verify_unique_details_lookup.py`. 조회용 검사만 실행하며 collection의 수집·정규화 도구를 실행하지 않는다. **AUDITED_PARTIAL**: 버전·고유 내부 ID·표현 동일성·계산 조건·공식 영문명 대조는 미완료다.

### 상세 검색의 보충 ID와 오류 진단

`--details`는 주 상세뿐 아니라 실제 출력되는 관련 언어·베이스·관련 원문 팝업 ID를 정확히 검색한다. 예: `59e103422ed3a37e:popup:0`, `b8de1fe22294a88c:popup:0`. 동일 베이스 팝업이 여러 그룹과 관련되면 그룹별 검색 근거를 제시하고 그룹을 중복 반환하지 않는다. 검색 관련성은 게임 아이템·표현 동일성이 아니다.

JSON의 `details_search.status`는 `not_found`(일치 저장 자료 없음), `link_validation_failed`(저장 자료 발견·연결 검증 실패), `linked`(정상 연결), `linked_with_errors`(정상 결과와 실패가 함께 있음)를 구분한다. `details_search.diagnostics`는 `--limit`과 무관하게 전부 표시하며 `diagnostics_omitted`는 0이다. 정상 결과의 `details_search_evidence`에는 팝업 ID·출처·검색 경로가 있다. 연결 검증에 실패한 상세는 정상 결과에 넣지 않는다.

### 분류 필터와 연결 진단의 구분

상세 검색은 **검색어 일치 확인 → 분류 필터 → 연결 검증 → 정상 결과 표시 제한** 순서로 처리한다. 이름과 팝업 ID 모두 같은 정책을 사용한다.

| `details_search.status` | 의미 |
|---|---|
| `not_found` | 검색어와 일치하는 저장 자료 없음 |
| `filtered_out` | 일치 자료가 있으나 분류 필터로 모든 관련 그룹이 제외됨. “현재 필터에 해당하는 결과 없음” |
| `linked` | 필터를 통과하고 연결 검증에 성공한 결과 있음 |
| `link_validation_failed` | 저장 자료는 발견했지만 조회 범위의 연결 검증에 실패했고 정상 결과는 없음 |
| `linked_with_errors` | 정상 결과와 실제 연결 오류 진단이 함께 있음 |

`details_search.filter`에 선택 분류, 필터 전 일치 그룹 수, 제외 그룹의 분류와 `not_evaluated_outside_filter` 상태를 표시한다. **필터 밖 그룹은 정상·손상 여부와 관계없이 연결 검증하지 않으며 오류 진단에 포함하지 않는다.** 제외를 정상 연결이나 연결 실패로 판정하지 않는다. 조회 그룹 자체가 없어 분류도 확인할 수 없는 저장 팝업의 연결 오류는 계속 진단한다.

`--limit`은 분류 필터가 아니다. 필터를 통과한 모든 연결 오류 진단은 표시 제한과 무관하게 유지한다. 공유 팝업은 관련 그룹별 분류로 필터링하며 게임 동일성을 확정하지 않는다.
