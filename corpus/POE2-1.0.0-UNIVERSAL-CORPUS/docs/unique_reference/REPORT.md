# 고유 아이템 필드 복원·읽기 전용 조회 결과

**완료 범위:** 기존 HTML의 필드 경계 복원, 현재 snapshot 기반 CLI/JSON 조회, 색인·상세 문서와 미해결 목록 생성. **AUDITED_PARTIAL**을 유지한다. 외부 수집·운영 DB 병합·전체 완성 선언은 하지 않았다.

## 입력과 산출물의 실제 구성

- 입력 HTML: `raw/poe2db_kr/unique_items.html`. manifest 수집 시각 `2026-09-08T04:55:28.942837+00:00`, 내용 버전 `version_unconfirmed`.
- 출처 행 **493개**: Weapon 88 + Armour 219 + Other 138 + Cultivated 48.
- 조회 그룹 **445개**: 원문 페이지 URL 단위. 표현 변형 **493개**: 일반 목록 445 + Cultivated 48. 내부 게임 변형 ID를 확보했다는 뜻이 아니다.
- 상세 문서 **445개**와 전체 색인 생성. 문서 수를 게임 아이템 수로 간주하지 않는다.
- baseline 0.5의 395행은 수정하지 않았다. 영문명 검색 후보는 381개 그룹에 있고 64개 그룹에는 없다. 기본 출력에는 baseline 효과값을 넣지 않는다.

## 필드 복원 결과

원문 블록은 이름 493, 베이스 445, 요구사항 445, Implicit 270, 고유 옵션 2,256, Cultivated 추가 옵션 **187**, 타락 표기 8개다. 전수 텍스트 대조에서 필드·옵션·조건 누락 **0**, 출처 행 연결 누락 **0**, 미분류 텍스트 블록 **0**을 확인했다. 미분류 0은 의미론적 해석 완료를 뜻하지 않는다.

Cultivated 48행은 각각 일반 행과 **페이지 URL 및 hover URL 모두 일치**했다. 그러나 추가 옵션이 있으므로 일반 행에 합치거나 버리지 않았다. 앞선 조사에서 말한 URL 중복은 필드 내용까지 같다는 뜻이 아니다. Cultivated에 없는 베이스·요구사항도 다른 행에서 복사하지 않았다.

요구사항은 소수 속성값을 포함해 원문 숫자로 복원했다. `armour:15`의 민첩 40.5, `armour:63`의 민첩/지능 52.5를 5나 정수로 잘못 변환하지 않는다. 요구사항 445블록의 현재 지원 문법에서 해석 실패는 0이지만, 소수값의 인게임 반올림·실제 적용은 미검증이다. 속성 요구가 표기되지 않은 표현 225개는 요구치 0으로 채우지 않는다.

원문 옵션의 링크·조건·단위·순서를 그대로 유지하고 범위/수치 토큰을 별도로 보존했다. `(10 — 14) ~ (16 — 20)`을 하나의 고정값으로 축약하지 않는다. 증가·감소, 증폭·감폭, 기본·추가 효과를 기계적으로 동치 판정하거나 계산하지 않는다.

## 대표 원문 대조

| 사례 | 확인한 위험과 결과 |
|---|---|
| 브린핸드의 징표 / Brynhand's Mark | `uniqueName`과 `uniqueTypeLine` 분리, 요구 레벨 1, 추가 피해의 두 범위 보존. 한국어/영문 후보 조회 결과 일치 |
| Bramblejack | 방어구의 조건부 옵션을 문장째 보존. 기본 방어도 미확보 상태를 옵션 증가값으로 채우지 않음 |
| Astramentis | Implicit과 고유 옵션을 HTML 클래스에 따라 별도 보존 |
| Greed's Embrace | 같은 페이지·hover를 공유하는 일반/추가 표현 유지. 포위 조건을 포함한 Cultivated 옵션 별도 보존 |
| Grand Spectrum + `--baseline` | 현재 목록 표현과 과거 Ruby/Emerald/Sapphire 세 레코드를 분리. 이름이 같아도 베이스 변형을 합치지 않음 |

[실제 Markdown·JSON 예시](EXAMPLES.md)에 각 항목의 원문 파일·행·DOM 경로·URL·수집 시각·SHA-256을 제공한다. [복사 가능한 조회 명령](README.md)을 참조한다.

## 변경·생성 파일

- 수정: `scripts/search_corpus.py` — `--uniques` 옵션과 기존 출력/필터/명시적 baseline 연결.
- 신규: `scripts/unique_reference.py`, `scripts/validate_unique_reference.py`, `scripts/test_unique_reference.py`, `scripts/verify_unique_lookup.py`.
- 신규: `derived/unique_reference/`의 reference·미해결 목록·보호 해시·검증 결과.
- 신규: `human_corpus/unique_reference/`의 전체 색인과 445개 상세 문서.
- 신규: `docs/unique_reference/`의 사용법·보고·실제 예시·실행 로그. STATUS와 루트 안내에는 이 결과 링크를 반영했다.

## 검증 결과와 원본 보존

실제 Python: `C:\Users\gonyh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe`.

| 실행 | 결과 | 종료 코드 |
|---|---|---:|
| `scripts/unique_reference.py --build` | 새 자료·문서 생성, 보호 해시 일치 | 0 |
| `scripts/validate_unique_reference.py` | 전수 원문/행/필드/문서 대조 및 재추출 재현성 PASS | 0 |
| `scripts/validate_snapshot.py` | PASS | 0 |
| `scripts/validate_v0_2.py` | PASS_WITH_SOURCE_GAPS; 기존 optional 404 공백 유지 | 0 |
| `scripts/validate_gems.py` | PASS | 0 |
| `test_unique_reference.py` | 7개 PASS | 0 |
| `test_supported_by_lookup.py` | 8개 PASS | 0 |
| `test_gem_reference*.py` | 9개 PASS | 0 |
| `test_attribute_requirements.py` | 3개 PASS | 0 |
| `scripts/verify_unique_lookup.py` | 실제 CLI·검증 실행 23회 모두 성공 | 0 |

총 회귀 테스트 **27개 PASS**. 같은 이름/다른 URL, 미지원 블록, 범위 요구사항, 옵션 혼입·행 누락·조건 변경을 의도적으로 만든 격리 사례도 검사했다. 격리된 오류는 검증 실패로 감지된다. 원문에서 다시 생성한 결과가 저장 자료와 동일함을 두 차례 비교했다.

기존 raw·baseline·운영 DB·기존 derived·기존 사람용 자료·Supported By 수집 자료 등 **2,889개 보호 파일**의 전후 SHA-256이 같다. SQLite 임시 sidecar는 제외하고 DB 본체를 검증했다. 보호 해시를 초기화하거나 원본을 덮어쓰지 않았다.

전체 명령 인자·Python 경로·표준 출력·종료 코드는 [execution.json](execution.json), [고유 validator 결과](../../derived/unique_reference/validation.json), [작업 전 해시](../../derived/unique_reference/protected_before.json), [작업 후 해시](../../derived/unique_reference/protected_after.json)에 있다.

## 미완료와 다음 작업

- 기본 수치와 내부 ID: **493개 표현 모두 원문 목록에 전용 필드 표기 없음**. 해당 게임 속성이 없다는 뜻이 아니다.
- Cultivated 48개 표현의 베이스·요구사항: 해당 행에 표기 없음. 일반 표현은 별도로 조회 가능.
- 표현의 게임 변형 동일성·baseline 대응·버전 인증: 미확정. [미해결 목록](../../derived/unique_reference/unresolved.json)은 모든 493개 표현을 추적한다.
- 숫자·범위·조건의 의미론적 계산, 현재 고유의 실제 기본 수치와 인게임 적용: 미지원/미검증.
- 다음 수집 후보: 목록에 저장된 개별 페이지·hover URL에서 기본 피해/방어 수치, 베이스 링크, 내부 ID, 변형 탭, roll/Quality 조건과 버전 근거를 대표 사례로 확인한 뒤 필요한 상세 범위를 정한다. 이번 작업에서는 요청하지 않았다.

현재 기능은 **저장 원문 기반 필드·조건·출처 조회**이며, 과거와의 차이를 패치 변경·신규·삭제로 판정하는 기능이 아니다.

## 2026-09-12 추가 live 상세 조회 연결 완료

**AUDITED_PARTIAL 유지.** 위 내용은 기존 snapshot 필드 복원 당시의 기록이다. 이번에는 검토된 별도 collection을 읽는 `--details`를 연결했으며 기존 snapshot·0.5 baseline·DB·collection은 변경하지 않았다.

### 변경 파일과 동작

- `scripts/search_corpus.py`: `--uniques --details` 옵션 검증 및 전달.
- `scripts/unique_reference.py`: 기본 결과 유지, 추가 live 영역 연결 및 상세 출처 식별자/영문 후보 검색.
- 신규 `scripts/unique_details_lookup.py`: 정확한 URL·그룹 ID·출처 행 집합 검증, 표현 역할별 JSON·Markdown 표시. 이름으로 상세 페이지를 연결하지 않는다.
- 신규 `scripts/test_unique_details_lookup.py`, `scripts/unique_details_lookup_audit.py`, `scripts/verify_unique_details_lookup.py`: 회귀·격리·전수 연결·실제 CLI·보호 해시 검사.
- 기존 README·STATUS 갱신. 이 문서 아래 `details_lookup/`에 대표 Markdown/JSON, 명령 로그·검증·보호 해시를 저장했다.

### 실제 연결 범위와 예시

445개 페이지 그룹과 493개 출처 행 모두 연결됐으며 누락·오연결은 0개다. 고유 표시 팝업 498개를 유지했다. 맥락 미확정 팝업 18개와 관련 주요 노드 2개는 `related_source_popups`로 분리했다. 페이지·팝업 수는 고유 게임 아이템 수가 아니다.

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 scripts/search_corpus.py 'Brynhand' --uniques --details
& $python -X utf8 scripts/search_corpus.py 'Grand Spectrum' --uniques --details --baseline --json
& $python -X utf8 scripts/search_corpus.py 'Seeing Stars' --uniques --details
```

Brynhand 출력은 기존 목록의 기본 수치 미표기 상태를 유지하면서 추가 live에 물리 피해 `(16-20) to (26-30)`, 초당 공격 횟수 `1.16`을 표시한다. 저장 영문 페이지의 실제 BaseType 링크를 따라 확보된 Wooden Club은 별도 베이스 영역이며, 그 수치를 다른 고유 표현에 복사하지 않는다. 영문 링크 역시 탐색 근거일 뿐 표현 동일성 확정이 아니다.

Grand Spectrum은 한국어 상세의 3개 팝업을 전부 표시하고 영어 3개는 별도 관련 언어 원문이다. baseline의 세 레코드는 `baseline_0_5`로 분리한다. Melting Maelstrom은 팝업의 회복 원문과 품질·ilvl 79·9.80초가 포함된 영문 개별 예시를 분리한다. Greed's Embrace의 Cultivated 행과 Atziri's Acuity 등의 변이 옵션 비교표는 별도 필드다. Seeing Stars의 주요 노드는 고유 표시 팝업에 합산하지 않는다.

[대표 6개 HTML 대조](details_lookup/source_comparison.json)는 저장 SHA-256 및 원문 팝업 텍스트가 모두 일치했다. 실제 Markdown과 JSON은 [사용법의 예시 링크](README.md#추가-live-상세-조회---details)를 참조한다.

### 검증 결과

- 회귀·격리 테스트 **34개 PASS**: 새 상세 7, 기존 고유 7, 젬 설명/Quality/변형 9, 속성 요구 3, Supported By 8.
- 실제 실행 **27회**: 정상 호출은 모두 종료 코드 **0**. `--uniques` 없이 `--details`를 준 의도적 오류는 예상대로 종료 코드 **2**.
- 대표 6개 Markdown 및 `--json --baseline`, 한국어·영문 후보·그룹 ID·출처 행 ID·상세 팝업 ID 검색, Spark 기본·관계 JSON 조회 통과.
- `validate_snapshot.py`, `validate_gems.py` PASS / 종료 코드 0. `validate_v0_2.py`는 기존 자료 공백을 유지한 PASS_WITH_SOURCE_GAPS / 종료 코드 0.
- 기존 고유 validator의 `check`와 원문 재추출 비교도 PASS. 기존 validator 진입점은 과거 보호 해시와 `derived/.../validation.json`을 갱신하므로 실행하지 않고 순수 검사를 사용했다.
- 보호 파일 **3,854개** SHA-256 전후 동일. raw·baseline·DB 본체·기존 정규화·조회 산출물·전체 collection·대표 조사 자료를 포함하며 SQLite 임시 sidecar는 제외한다.

전체 Python 경로·명령·stdout/stderr·종료 코드는 [execution.json](details_lookup/execution.json), 최종 결과는 [validation.json](details_lookup/validation.json), 전체 연결은 [coverage.json](details_lookup/coverage.json)에 있다.

### 남은 한계

모든 상세는 `version_unconfirmed`다. 고유 내부 ID, 게임 표현 동일성, 계산·품질 적용 조건, 공식 영문명 대조는 미확정 상태로 CLI/JSON에 남긴다. 표기 없음은 0이 아니다. 연결 가능한 저장 베이스 상세가 없으면 그 공백을 표시한다. 기존 snapshot의 빈 필드를 새 live나 baseline으로 보충하지 않았다. 새 수집·DB 병합·인게임 검증은 이번 완료 범위에 포함하지 않는다.

## 2026-09-12 상세 추가 검색 수정

**AUDITED_PARTIAL 유지.** 주 상세만 검색하던 경로를 실제 출력 범위 전체로 확장하고, 검색 중 연결 검증 실패를 별도 진단으로 보존했다. raw·baseline·DB·collection은 변경하지 않았다.

### 재현 및 수정

수정 전 실제 CLI에서 한국어 `dd49a4ec0f787cb2:popup:0`은 1개 그룹을 반환했지만 영문 `59e103422ed3a37e:popup:0`과 Wooden Club `b8de1fe22294a88c:popup:0`은 0개였다. [수정 전 결과](details_search_fix/before.json)를 보존했다. 원인은 additional_matches가 주 상세만 훑고 connect 실패 시 continue 하던 경로였다. 따라서 기존 이름 검색과 달리 손상된 그룹의 팝업 검색은 일반 검색 없음으로 소실될 수 있었다.

수정 후 세 ID 모두 Brynhand 관련 그룹을 정상 반환한다. 실제 출력되는 관련 언어·베이스·관련 원문 팝업을 같은 탐색 경로로 검색한다. ID는 정확히 비교한다. 정상 반환 직전에 기존 connect 검증을 그대로 수행하며, 실패 자료는 정상 상세에 포함하지 않는다.

`details_search`에 검색 상태와 제한 없는 진단을 추가했다. `not_found`, `link_validation_failed`, `linked`, 정상/오류가 함께 있는 `linked_with_errors`를 JSON과 한국어 Markdown에서 구분한다. `details_search_evidence`는 일치 팝업·원문 위치·페이지 탐색 근거를 표시한다. 진단은 결과 `--limit`으로 잘리지 않는다.

현재 실제 출력 범위는 서로 다른 팝업 ID **533개 / 팝업-그룹 연결 533개**이며 전부 검색된다. 실제 저장 자료에는 이 범위에서 공유 그룹 연결이 없으므로, Wooden Club 베이스를 Astramentis에도 연결한 격리 입력으로 공유 경우를 검증했다. 같은 링크를 중복 주입해도 두 그룹이 한 번씩 반환되며 임의의 단일 그룹으로 확정하지 않는다. 이 관계는 검색 관련성일 뿐 게임 동일성이 아니다.

출처 행 링크를 비운 격리 입력에서는 Brynhand 이름 및 세 팝업 ID 모두 `link_validation_failed`를 반환했다. Markdown에도 “저장 자료는 발견했지만 연결 검증 실패”가 표시됐다. 정상 결과는 비어 있으며 진단만 제공한다. 정상 그룹이 함께 매칭되고 `--limit 1`인 경우에도 오류 진단이 남는다. 존재하지 않는 ID는 `not_found`이며 연결 오류가 아니다.

### 실제 명령과 검증

프로젝트 루트에서 실행한 Python은 `C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`다.

```powershell
& $python -X utf8 scripts/search_corpus.py 'dd49a4ec0f787cb2:popup:0' --uniques --details --json
& $python -X utf8 scripts/search_corpus.py '59e103422ed3a37e:popup:0' --uniques --details --json
& $python -X utf8 scripts/search_corpus.py 'b8de1fe22294a88c:popup:0' --uniques --details --json
& $python -X utf8 scripts/test_unique_details_search.py
& $python -X utf8 -m unittest discover -s scripts -p test_unique_details_lookup.py -v
& $python -X utf8 -m unittest discover -s scripts -p test_unique_reference.py -v
```

- 새 검색 테스트 5개 + 기존 상세 7개 + 기존 고유 7개 = **19개 PASS**, 종료 코드 0.
- 정상/손상 격리 입력의 실제 CLI **20회**에서 Markdown/JSON 상태와 결과를 확인했고 종료 코드 모두 0. 연결 실패는 비치명적 검색 진단으로 출력하며 정상 연결로 표시하지 않는다.
- 기본 조회의 기존 JSON, `--baseline` 분리, Grand Spectrum 복수 표현, Melting Maelstrom 품질·개별 예시, Cultivated·변이 비교표·출처 분리 회귀 통과.
- 보호 파일 **3,854개 SHA-256 전후 동일**. [검증 결과](details_search_fix/validation.json), [전체 검색 범위](details_search_fix/coverage.json), [실제 CLI 명령·출력·종료 코드](details_search_fix/cli.json).

변경 파일: `scripts/unique_details_lookup.py`, `scripts/unique_reference.py`, 신규 `scripts/test_unique_details_search.py`, 기존 README·이 보고서 및 `details_search_fix/` 검토 기록. 추가 수집·DB 병합·게임 동일성 확정은 하지 않았다.

## 2026-09-12 분류 필터 제외 오판 수정

**AUDITED_PARTIAL 유지.** Brynhand의 무기 자료가 `--dataset armour`로 제외됐을 때 연결 실패로 표시되던 오류를 수정했다.

수정 전 아래 실제 CLI는 이름·한국어 팝업 ID 모두 `link_validation_failed`였다. [수정 전 명령·결과](details_filter_fix/before.json)를 보존했다.

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/search_corpus.py Brynhand --uniques --details --dataset armour --json
& $python -X utf8 -B scripts/search_corpus.py 'dd49a4ec0f787cb2:popup:0' --uniques --details --dataset armour --json
```

`additional_matches()`가 필터 밖 그룹을 검색 일치 확인 전에 건너뛰어, 전역 저장 팝업의 존재를 연결 오류로 오인하는 것이 원인이었다. 이제 검색어 일치 여부를 먼저 확인하고 분류 통과 여부를 별도로 기록한 뒤 통과 그룹에만 연결 검증을 수행한다. `--limit`은 그 뒤 정상 결과 표시 수에만 적용한다.

수정 후 두 명령은 `filtered_out` 및 “현재 필터에 해당하는 결과 없음”을 출력하며 오류 진단은 비어 있다. JSON의 `details_search.filter`는 필터 전 일치 그룹 수, 제외 그룹·분류, `not_evaluated_outside_filter`를 보존한다. 이름/팝업 ID 및 Markdown/JSON의 정책은 같다.

필터 밖 손상 그룹도 연결 검증·오류 진단에 포함하지 않는다. 분류가 확인되지 않는, 조회 그룹 없는 저장 팝업은 여전히 연결 오류 진단을 유지한다. 필터 안의 실제 오류는 `link_validation_failed` 또는 `linked_with_errors`이고 `--limit`으로 숨기지 않는다. 존재하지 않는 검색어는 `not_found`다. 상태별 정확한 의미는 [사용법](README.md#분류-필터와-연결-진단의-구분)에 명시했다.

### 집중 검증 범위

- 정상 자료 + weapon: `linked`; 정상 자료 + armour: `filtered_out`.
- 출처 행 손상 + weapon: `link_validation_failed`; 같은 손상 자료 + armour: `filtered_out`, 진단 없음.
- 존재하지 않는 이름/팝업 ID + armour: `not_found`.
- 공유 Wooden Club 팝업을 무기·방어구·기타 그룹에 연결한 격리 입력에서 분류별 그룹 선택·중복 제거를 확인했다. 이름 검색 비교를 위해 격리 입력에 명시적 검색 이름을 부여했다. 실제 베이스의 typeLine을 기존 이름 검색 대상으로 취급하는 변경은 하지 않았다.
- 정상 두 그룹과 손상 한 그룹의 혼합 입력 + `--limit 1`: 정상 결과 1개 표시, 전체 정상 결과 수 2개와 오류 진단 1개 유지. 방어구/무기 필터에서는 기타 손상 그룹을 제외하며, 기타 필터에서는 실제 연결 오류를 표시한다.

실제 CLI 16개 조합의 명령·출력·종료 코드는 [cli.json](details_filter_fix/cli.json), 공유 분류·표시 제한의 이름/ID × Markdown/JSON 20개 결과는 [isolated_shared.json](details_filter_fix/isolated_shared.json)에 있다.

변경 파일: `scripts/unique_details_lookup.py`, `scripts/unique_reference.py`, 신규 `scripts/test_unique_details_filter.py`, 기존 README·이 보고서 및 `details_filter_fix/` 기록. 기존 raw·baseline·DB·collection과 운영 조회 자료를 재생성하지 않았다.

### 최종 실행 결과

프로젝트 루트에서 `& $python -X utf8 -B scripts/test_unique_details_filter.py`: 집중 테스트 **3개 PASS / 종료 코드 0**. `scripts` 디렉터리에서 `& $python -X utf8 -B -m unittest test_unique_details_search.SearchTests.test_all_output_ids test_unique_details_search.SearchTests.test_broken_and_limit test_unique_details_search.SearchTests.test_shared_base_dedup test_unique_details_search.SearchTests.test_unknown_id test_unique_details_lookup test_unique_reference`: 검색 범위·오류·기본 조회·baseline·변형/수치/출처 회귀 **18개 PASS / 종료 코드 0**.

합계 **21개 테스트 통과**, 실제 CLI 16회 모두 종료 코드 0. 초기 공유 이름 fixture의 typeLine/검색 이름 혼동을 수정한 뒤 집중 테스트 전체를 재실행했다. 보호 파일 **3,854개 SHA-256 전후 동일**: [작업 전](details_filter_fix/protected_before.json), [작업 후](details_filter_fix/protected_after.json). AUDITED_PARTIAL을 유지한다.
