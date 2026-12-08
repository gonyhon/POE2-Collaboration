# 별도 고유 상세 collection 스키마와 재실행

상태는 `AUDITED_PARTIAL`, 모든 응답은 `version_unconfirmed`다. 기존 조회·운영 DB에 통합하지 않는다.

## 실행

프로젝트 루트 PowerShell에서 다음 Python을 사용한다.

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 scripts/test_unique_details.py
& $python -X utf8 scripts/collect_unique_details.py --collect
& $python -X utf8 scripts/normalize_unique_details.py
```

기본은 요청 사이 1초 지연, 40초 timeout, HTTP 500/502/503/504만 최대 1회 재시도다. 403/404/429 등은 재시도하지 않는다. 실패가 연속 3개면 중단한다. `--limit 10`은 새 후보 요청 10개에서 중단한다. 같은 명령으로 재개하면 해시가 맞는 성공 자료를 재사용하고 기존 실패도 기본적으로 건너뛴다. 원인 검토 후 `--retry-failed`로 실패 후보를 명시 재시도할 수 있다. 접근 통제를 우회하는 기능은 없다. manifest를 요청마다 원자적으로 교체한다.

## 산출물

- `candidates.json`: 승인된 기존 445 URL, 493 source row, hover 및 일반/Cultivated 출처 표현.
- `html/`: 응답 바이트. 실패 응답도 보존. 재시도는 다른 파일에 저장.
- `manifest.json`: requested/final URL, 실제 UTC 수집 시각, 상태, 바이트 수, SHA-256, 모든 시도. `reused_from`은 대표 원본 경로이며 시각을 새로 쓰지 않는다.
- `normalized.json.pages`: 성공 HTTP HTML의 팝업·필드·원문·HTML 행·링크·표·개별 예시. 파싱 실패는 성공으로 바꾸지 않는다.
- `candidate_outcomes`: 후보별 수집/추출 결과와 전체 이전 출처 행 연결. `page_source_only`는 이전 행의 URL 연결 근거다. 게임 내부 ID 또는 현재 표현 동일성 확정이 아니다.
- `unresolved.json`: 후보별 공백/실패/연결 미확정과 원문 위치.
- `field_coverage.json`: 445 후보 페이지를 분모로 한 원문 필드 확보율. 게임 정보 완성률이 아니다.
- `validation.json`, `execution_results.json`, `protected_before/after.json`: 실제 실행·원문 대조·재실행 동일성·보호 해시.

## 의미와 한계

`source_representation_id`는 요청 URL 해시와 팝업 순서로 만든 **출처 위치 ID**다. 게임 내부 ID로 사용하지 않는다. 팝업마다 원문 전체, 순서가 있는 필드, 조상 컨테이너를 보존한다. `related_notable_popup` 및 `crafting_example`은 고유 표현에 합치지 않는다.

수치는 `base_display`, `unique_display`, `embedded_item_example`로 출처 역할을 분리한다. `source_marked_augmented_display`는 colourAugmented라는 사이트 표시에 근거한다. 품질·모든 옵션을 반영한 최종 수치 인증은 아니다. 표시 기본/최종 여부를 판별할 수 없으면 `context_unconfirmed`다. 수치 토큰은 검색 보조이며 단위·범위·조건을 버린 독립 게임 값으로 사용하지 않는다. 요구 레벨과 예시 ilvl은 분리한다.

Implicit, explicitMod, mutatedMod는 별도 필드이고 조건은 해당 블록 원문에 붙어 있다. 미분류 블록과 팝업 전체 텍스트도 남긴다. `table_rows`는 범위가 확정되지 않은 원문 표이므로 그 ID/링크를 모든 팝업에 상속하지 않는다. BaseType 링크와 `Metadata/Items/...` 베이스 키는 고유 내부 ID가 아니다.

한국어 페이지의 무표제 영문 텍스트는 PoE2DB 표기 후보로 보존한다. 공식 영문 사용 확인은 기존 조사 메모의 Brynhand's Mark/Bramblejack 두 이름뿐이며 현행 레코드 확정 연결과 별개다. 영어·베이스 페이지를 이번 후보 집합 밖으로 전수 확장하지 않는다. 재사용한 영문 6개·베이스 8개 페이지는 보충 근거다.
