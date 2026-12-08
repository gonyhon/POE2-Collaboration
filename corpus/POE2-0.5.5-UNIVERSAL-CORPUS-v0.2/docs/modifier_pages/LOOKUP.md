# 저장 한국어 Modifiers 조회 사용법

**AUDITED_PARTIAL**. `--modifiers --korean-pages`는 검토된 `derived/modifier_pages/normalized.json`을 읽는다. 기존 `--modifiers`만 사용하면 종전 RePoE 자료를 조회한다. 한국어 검색의 성공 여부는 RePoE 조회나 ID 존재에 의존하지 않는다. 파일 재생성·웹 수집·운영 DB 병합을 수행하지 않는다.

프로젝트 루트에서 다음 PowerShell 명령을 복사해 실행할 수 있다.

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'

# 한국어 이름 / 효과 문구 — 명시 ID가 없어도 조회
& $python -X utf8 -B scripts/search_corpus.py '도전자의' --modifiers --korean-pages --limit 2
& $python -X utf8 -B scripts/search_corpus.py '몬스터의 효율' --modifiers --korean-pages --json --limit 2

# 명시 ID와 출처 행 ID
& $python -X utf8 -B scripts/search_corpus.py IncreasedEvasionRating2 --modifiers --korean-pages --limit 2
& $python -X utf8 -B scripts/search_corpus.py '7e2abe1f7aec4b2a:view:0:/normal/0' --modifiers --korean-pages --json

# 제작 아이템의 실제 저장 URL
& $python -X utf8 -B scripts/search_corpus.py 'https://poe2db.tw/kr/Lesser_Essence_of_the_Body' --modifiers --korean-pages --category essence --limit 2

# 세부 페이지와 원래 category의 AND 필터
& $python -X utf8 -B scripts/search_corpus.py '*' --modifiers --korean-pages --page Body_Armours_dex --category socketable --limit 1
& $python -X utf8 -B scripts/search_corpus.py '*' --modifiers --korean-pages --page Body_Armours_dex --category bonded --json --limit 1

# 페이지 URL/slug 자체로도 검색
& $python -X utf8 -B scripts/search_corpus.py 'https://poe2db.tw/kr/Body_Armours_dex' --modifiers --korean-pages --limit 1

# UTF-8 JSON 파일 출력 (새 출력 경로 지정)
& $python -X utf8 -B scripts/search_corpus.py CorruptionIncreasedMana1 --modifiers --korean-pages --category corrupted --json --output modifier-result.json

# 기존 조회는 그대로 별도 사용
& $python -X utf8 -B scripts/search_corpus.py Strength1 --modifiers --baseline --json
```

## 검색·필터 규칙

- 한국어 이름/효과: HTML을 표시 텍스트로 읽은 문자열의 부분 일치. HTML 내부 링크·키워드 속성만 일치한다고 효과 검색에 넣지 않는다.
- source_row_id: 정확한 출처 행 검색 우선. 명시 mod ID/제작 아이템 URL/페이지 URL·slug·page_id는 문자열 일치로 검색한다. 영문 문자열은 대소문자를 구분하지 않는다.
- `*`: 모든 저장 출처 행을 대상으로 한다. 표시만 `--limit`으로 제한한다.
- `--page`: 실제 페이지 URL, slug 또는 page_id 정확한 값. 상위 baseitem href로 세부 페이지를 합치지 않는다.
- `--category`: 대소문자를 포함한 원래 category 키. 예: normal, essence, perfect_essence, corrupted, corruption_upgrade, socketable, bonded. 전체 값은 [분류 색인](../../derived/modifier_pages/INDEX.md)에 있다.
- 두 필터는 **같은 출처 행에서 AND**다. 빈 category 배열도 유효한 필터값이다.
- `--base-id/--item-class/--generation-type/--domain/--baseline`은 기존 RePoE 조회용이며 한국어 모드와 함께 쓰면 인수 오류다. 다른 분야 옵션과도 혼용하지 않는다.

## 결과와 상태

기본 단위는 출처 행이다. 같은 ID의 여러 페이지/여러 행을 합치지 않는다. JSON의 `raw_value`는 원래 이름 HTML, 효과 HTML, Level/reqlvl, 기타 필드 전체를 그대로 유지한다. `display`만 표시용 텍스트다. 명시 ID와 Code/query 근거는 `identification`으로 분리한다. Name·숫자 ID·순번을 mod ID로 대신 쓰지 않는다.

`page_context.context`는 전체 원래 맥락이다. Markdown에서는 class/attr/tags가 있는 baseitem/opt를 보여준다. 대량 페이지 행 ID 목록은 각 결과에 반복하지 않는다. `source_record`는 URL/최종 URL/시각/버전/해시/로컬 위치/수집 상태를 제공한다. 다른 페이지의 언어 링크 목록과 후보 링크 목록은 원래 manifest에 있으며 결과에 반복하지 않는다. `source`는 ModsView 위치와 JSON pointer다.

모든 결과에 `version_unconfirmed`, 효과 동일성 미확정, 인게임 미검증, 관련 식별/Name/category 해석 상태가 있다. ID 부재는 정상 조회 결과이며 mod ID null을 다른 값으로 채우지 않는다. RePoE 보충 영역은 이번에 만들지 않았다. 레벨 의미·제작 확률·문장별 stat 대응·추정 번역을 생성하지 않는다.

`explicit_id_groups`는 같은 명시 ID의 출처 행 참조와 `multiple_candidates` 등 기존 후보 상태를 유지한다. 이는 개별 행을 합친 결과가 아니며 다른 출처와 효과 동일성을 확정하지 않는다.

Essence·Alloy 관계는 원래 타입을 유지한다. 기타 `item_link_category_expression`은 단순 동시 기재 링크이며 “이 아이템이 해당 mod를 부여한다”로 승격하지 않는다. `socketable`의 일반 효과와 `bonded`의 Bonded 효과는 별도 출처 행이다. 관계 원문·근거·class·미확정 상태도 JSON과 Markdown에 모두 제공한다.

|search_status|사용자 표시 / 의미|
|---|---|
|linked|정상 연결된 검색 결과|
|linked_with_errors|정상 결과와 실제 연결 오류가 함께 있음|
|not_found|일치하는 저장 자료 없음|
|filtered_out|검색어는 일치하지만 현재 필터에 해당하는 결과 없음|
|invalid_filter|저장 목록에 없는 page/category 값|
|link_validation_failed|자료는 발견했지만 원문 위치/행/페이지/관계 연결 검증 실패, 또는 자료 파일 읽기/구조 실패|

`matched_before_filters`는 검색 일치 행, `matched_in_scope`는 필터 안 일치 행, `total/returned/omitted`는 **정상 연결 결과**의 전체/표시/생략 수다. 연결 오류는 별도 `diagnostics`에 들어가며 `diagnostics_omitted=0`이다. 생략된 정상 관계가 없는 것으로 해석하면 안 된다.

필터 밖임을 식별할 수 있는 행의 오류는 해당 조회에서 제외한다. 페이지/category 연결 자체가 깨져 필터 범위를 판별할 수 없으면 `scope_unconfirmed` 진단을 보존한다. 오류 행을 정상 결과로 반환하지 않는다. `--limit`은 필터가 아니며 오류 진단을 줄이지 않는다.

JSON의 검색 상태는 기존 CLI 정책과 맞춰 정상적으로 직렬화되면 프로세스 종료 코드 0이다. 따라서 결과 없음/필터 오류/연결 오류 판별은 **search_status와 diagnostics**를 읽어야 한다. 잘못된 옵션 조합·양수가 아닌 limit 등 CLI 인수 오류는 종료 코드 2다.

## 실제 출력 예시와 검사 기록

- ID 없는 행: [Markdown](lookup/idless_id.md) / [JSON](lookup/idless_id.json)
- 한국어 이름: [Markdown](lookup/korean_name.md) / [JSON](lookup/korean_name.json)
- 명시 ID: [Markdown](lookup/explicit_id.md) / [JSON](lookup/explicit_id.json)
- 같은 Corruption ID의 여러 출처: [Markdown](lookup/corruption.md) / [JSON](lookup/corruption.json)
- 제작 아이템: [Markdown](lookup/item_url.md) / [JSON](lookup/item_url.json)
- Alloy: [Markdown](lookup/alloy.md) / [JSON](lookup/alloy.json)
- 일반/Bonded: [일반](lookup/body_ordinary.md) / [Bonded](lookup/body_bonded.md)
- [실제 실행 명령·stdout/stderr·종료 코드](lookup/execution.json), [검사 결과](lookup/validation.json).

이번 완료는 저장 한국어 Modifiers 조회다. 영어 전수 확보, 한국어 번역 전수 확정, 내부 stat 문장 대응, 레벨 의미·계산 조건, 버전 인증·제작·인게임 적용 검증은 미완료다.
