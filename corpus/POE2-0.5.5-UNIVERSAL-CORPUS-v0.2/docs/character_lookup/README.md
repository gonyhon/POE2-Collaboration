# 클래스·전직·패시브 저장 자료 조회

## 공식 패시브 표시 문구 검색·종류 구분

기존 검색을 유지하고 `--character-search stats`로 공식 nodes·skillOverrides의 **stats 표시 문자열만** 검색한다. 한국어 상세나 이름/ID 검색을 함께 섞지 않는다. 기존 이름·ID 정확 일치 우선순위는 기본 `identity` 모드에 그대로 유지된다.

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/search_corpus.py 'Damage' --character --character-search stats --character-scope general --limit 5 --json
& $python -X utf8 -B scripts/search_corpus.py 'Damage' --character --character-search stats --character-scope override --limit 2
& $python -X utf8 -B scripts/search_corpus.py '*' --character --character-search stats --character-scope general --character-flag isKeystone --json
& $python -X utf8 -B scripts/search_corpus.py '*' --character --character-search stats --character-ascendancy Warrior3 --character-class Warrior --limit 5
# 종류·stats 부재/빈 배열 상태만 확인할 때는 기존 식별자 검색에 scope all을 추가
& $python -X utf8 -B scripts/search_corpus.py '/nodes/root' --character --character-scope all --json
```

- `--character-search identity`(기본) / `stats`. stats는 검색어 앞뒤 공백 제거와 Unicode casefold 후 부분 문자열을 비교한다. 원문을 수정하지 않고 각 문구를 exact/substring으로 표시한다. `*`는 문구가 있는 전체 레코드/문구다. 빈 검색어는 일반 문구와 일치하지 않는다. stats에서 정확 문구 일치가 있어도 다른 부분 일치를 버리지 않는다.
- `--character-scope all/general/ascendancy/root/override`: 미지정 시 기존 범위 유지. 명시하면 공식 nodes·skillOverrides만 대상으로 구조 분류와 종류·stats 상태를 추가 표시한다. general은 root가 아니며 ascendancyId 필드가 없는 nodes, ascendancy는 필드가 있는 nodes(선언 여부 별도), root는 기술적 root, override는 적용되지 않은 skillOverrides다.
- `--character-flag isNotable/isKeystone/isJewelSocket`: 해당 원문 값이 명시 boolean true인 레코드만 선택한다. 반복 옵션은 AND다. 겹친 플래그를 모두 표시하며 부재·null·false를 구분한다. false·부재를 일반 노드라는 종류로 자동 해석하지 않는다.
- 새 모드/필터를 사용하면 `passive_classification`이 추가된다. 새 옵션 없는 기존 출력은 유지한다. 일반 원문 raw의 종류 필드도 계속 보존한다.
- 기존 `--character-kind`·클래스·전직 필터와는 같은 레코드에서 AND다. `passives`의 기존 의미는 바꾸지 않는다. stats + classes/ascendancies 종류는 공통 대상이 없어 filtered_out이다. 클래스 필터는 게임상 배분 가능 영역을 뜻하지 않는다.
- 잘못된 새 모드/필터 값은 invalid_filter / 정상 CLI exit 0. Character 옵션을 다른 분야에 붙이는 등 잘못된 조합은 기존 argparse exit 2다. CLI limit은 기존대로 양수, extra-limit은 0 이상이다.

각 문구 근거에는 공식 record_id·식별 공간·`/stats/배열위치`·원문·일치 방식이 있다. 한 레코드의 모든 문구 근거를 유지하고 레코드만 중복 제거한다. 출처/커밋은 같은 결과의 official.source에 있다. stats는 내부 stat ID·계산 가능한 효과 모델이 아니다. 한국어 자료는 별도이며 문장 대응·귀속 미확정을 바꾸지 않는다.

stats 부재·null·빈 배열은 정상 무문구 상태다. 지원하지 않는 구조는 문자열로 변환하지 않고 진단한다. stats 모드에서는 범위/필터 안의 전체 공식 stats를 읽으므로 지원 구조 오류나 고정 원본과 stats 불일치가 검색어 불일치/표시 제한으로 숨겨지지 않는다. 손상된 공식 레코드는 정상 결과에서 제외한다. [상태·검증 상세](PASSIVE_SEARCH.md) · [대표 JSON](passive_search/example.json) · [대표 Markdown](passive_search/example.md).

전직 선언 상태는 실제 공식 중첩 선언이 있어야 declared이며 `declaration_pointers`에 위치를 제공한다. 미선언 ID의 빈 색인 항목은 선언이 아니다. 종류·구조·클래스/전직 필터는 고정 원본 근거로 판정하고 현재 입력은 그 뒤 검증한다. 원본상 필터 밖이면 기존대로 제외하지만, 필터 안의 손상은 현재 값을 이유로 숨기지 않는다. 원본 대상 자체를 확인할 수 없으면 필터 판정 불가 진단을 남긴다. 이 변경 전 예시 파일은 당시 증거로 보존하며 [최신 수정 증거](filter_integrity/after.json)를 별도로 제공한다.

**AUDITED_PARTIAL**. 기존 search_corpus.py의 `--character` 경로로 조회한다. 공식 `commit_labeled_0.5.5`와 PoE2DB `version_unconfirmed`를 별도 출력한다. baseline 0.5는 포함하지 않으며 `--baseline` 조합을 거부한다. 웹 요청·DB 쓰기·정규화 재생성·override 적용은 없다.

프로젝트 루트의 PowerShell에서:

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'

# 공식 클래스와 중첩 전직 목록
& $python -X utf8 -B scripts/search_corpus.py Warrior --character --character-kind classes
& $python -X utf8 -B scripts/search_corpus.py '*' --character --character-kind classes --json

# 전직과 확인된 소속/override 소유 관계
& $python -X utf8 -B scripts/search_corpus.py Titan --character --character-kind ascendancies
& $python -X utf8 -B scripts/search_corpus.py '*' --character --character-kind ascendancies --character-class Ranger
& $python -X utf8 -B scripts/search_corpus.py '*' --character --character-kind passives --character-ascendancy Warrior1 --limit 10

# 한국어 이름, 공식 내부 ID, 숫자 skill/hash, 공식 pointer
& $python -X utf8 -B scripts/search_corpus.py '엄청난 역량' --character
& $python -X utf8 -B scripts/search_corpus.py AscendancyWarrior1Notable6 --character --json
& $python -X utf8 -B scripts/search_corpus.py 38813 --character --json
& $python -X utf8 -B scripts/search_corpus.py '/skillOverrides/390' --character --character-ascendancy Witch3b

# 동명 두 항목과 클래스 맥락 페이지
& $python -X utf8 -B scripts/search_corpus.py '키타바의 각인' --character
& $python -X utf8 -B scripts/search_corpus.py 'https://poe2db.tw/kr/Abyssal_Lich' --character --json

# 부여 스킬과 추가 팝업은 별도 표시
& $python -X utf8 -B scripts/search_corpus.py 'Heat of the Forge' --character --character-extra-limit 2

# 한국어 상세 없는 공통 공식 원문 참조, 미선언 전직 ID, 미해결 override 참조
& $python -X utf8 -B scripts/search_corpus.py '/nodes/58058' --character
& $python -X utf8 -B scripts/search_corpus.py Marauder1 --character --limit 2
& $python -X utf8 -B scripts/search_corpus.py 55194 --character

# 추가 자료를 생략해도 전체/표시/생략 개수와 원문 경로가 남는다.
& $python -X utf8 -B scripts/search_corpus.py 'Called Shots' --character --character-extra-limit 0 --json
# 출력에 나온 source_row_id, expression_id, popup record_id, 효과/링크 ID도 그대로 검색 가능
& $python -X utf8 -B scripts/search_corpus.py '38389652e0982ab5:table:25561' --character --json
```

마지막 표 ID는 저장된 Colossal Capacity 표현의 로컬 ID다. 다른 출력의 ID도 그대로 query 자리에 넣는다. local record_id로 정확히 일치하면 해당 레코드를 `matched_local_records`로 별도 반환하므로 추가 자료 표시 제한 때문에 찾은 원문이 사라지지 않는다. source row는 `matched_source_rows`에 제공한다.

## 검색·필터 정책

- `--character-kind`: all / classes / ascendancies / passives. 잘못된 값은 invalid_filter.
- `--character-class`: 공식 클래스 이름, pointer, record_id 또는 출처 배열 위치. 배열 위치는 게임 안정 ID가 아니다.
- `--character-ascendancy`: 공식 전직 이름/ID/pointer/record_id. 원문 nodes의 미선언 ascendancyId도 유효한 필터 값이다.
- 두 필터는 같은 반환 레코드에서 AND로 적용한다. 클래스 중첩·ascendancyId·classStartIndex·override 소유 근거만 사용한다. override 소유 관계는 일반 노드의 게임상 독점 소속을 의미하지 않는다.
- 사이트 한국어 클래스명·전직 링크는 **검색 후보 근거**다. 이름/URL만으로 공식 소속 필터를 통과시키지 않는다. Abyssal Lich 클래스 맥락 페이지는 명시 ID/hash 표가 없어 공식 전직 필터로 연결하지 않는다.
- 정확한 이름/ID 일치가 있으면 그 일치 집합을 반환한다. 없으면 부분 문자열 검색을 한다. `*`는 전체 검색이다. 식별 공간·필드·값·exact/substring 및 일치한 소유 ID를 모두 표시한다.
- 같은 공식 record_id로 이어지는 여러 검색 근거는 한 결과로 묶되 match_evidence와 관계를 보존한다. nodes와 skillOverrides의 key/skill/id가 같아도 서로 다른 레코드다.

공식 원문 조회는 classes 12·중첩 ascendancies 25·nodes 5,153·skillOverrides 80개 출처 레코드를 보존한다. 일반 nodes도 클래스 override 및 공통 원문 참조를 위해 ID로 조회할 수 있다. 이 숫자는 현재 플레이 가능 클래스/전직/노드 수가 아니다. 미선언 ID·null 이름·root·미해결 참조를 제거하지 않는다.

## 상태와 오류

|상태|뜻|
|---|---|
|linked|정상 연결된 검색 결과|
|linked_with_errors|독립적으로 유효한 공식 결과와 상세 연결 오류가 함께 존재|
|link_validation_failed|저장 자료는 발견했지만 유효한 반환 연결이 없음|
|not_found|일치하는 저장 자료 없음|
|filtered_out|검색 일치는 있으나 현재 필터에 해당하는 결과 없음|
|invalid_filter|필터 값이 저장 공식 식별 범위에 없음|

필터 밖 레코드는 연결 검증·진단 대상에서 제외한다. 필터 안에서는 `--limit` 적용 전에 모든 일치 레코드의 연결을 검사하므로 생략된 결과의 실제 오류도 diagnostics에 남긴다. 손상된 한국어 상세는 정상 상세에 넣지 않는다. 공식 원문만 독립적으로 유효하면 이를 반환하되 `poe2db_availability=link_validation_failed`와 진단을 표시한다. 저장 행/표 연결이 손상되어도 원문 검색 발견을 단순 not_found로 숨기지 않는다.

CLI의 정상 처리 exit 0과 데이터 조회 상태는 별개다. 결과 없음/필터 제외/연결 오류는 Markdown·JSON의 status/diagnostics로 구분한다. 잘못된 옵션 조합은 argparse exit 2다.

## 출력 구조와 표시 제한

`official`에는 raw 전체, 공식 URL·수집 시각·commit/버전, 중첩 전직, 소속/소유 근거, overridePairs 양측 상태, 원본 예외가 있다. grantedSkill도 raw 안에 전체 보존한다. 대체 적용 결과를 만들지 않는다.

`poe2db`에는 별도 source/provenance·표·공식 연결 상태와 본 팝업/본 효과가 있다. 추가 팝업·추가 효과·page_context는 각각 `--character-extra-limit`(기본 3)으로 제한하며 total/shown/omitted/full_source를 제공한다. 본 효과·연결 후보·미확정 상태는 이 제한으로 생략하지 않는다. `--limit`은 반환 레코드 수만 제한한다.

식별 문자열 일치인 id_hash_match를 효과/버전 동일성으로 확대하지 않는다. 38813은 hash_only_match, Rupture the Flesh는 skillOverrides/390 및 Abyssal Lich의 23352→390 소유 근거, 클래스 맥락 페이지는 structure_unconfirmed/identifier_table_absent다. 언어 전환 링크·영어 not_collected·후속 상태도 유지한다.

전체 상세 원문은 출력의 `provenance.local_path`, 전체 정규화는 `full_source` 경로에서 볼 수 있다. Markdown 특수문자는 텍스트에서 이스케이프하고 원본 값은 JSON 코드 블록으로 표시한다. 없는 값을 0으로 해석하지 않으며 null·빈 문자열·미기재를 구분한다.

[실제 실행·검증 보고](REPORT.md) · [Abyssal Lich 미수집 링크 근거](abyssal_followup.json)

## Abyssal Lich 별도 보강 자료 조회

`derived/abyssal_supplement/normalized.json`이 있으면 같은 `--character` 경로에서 함께 읽는다. 기존 212페이지 snapshot을 덮어쓰지 않으며 source.collection_id·수집 시각·manifest/원문 경로로 보강 자료를 구분한다. 과거 abyssal_followup.json의 미수집 기록은 당시 증거로 보존한다.

```powershell
& $python -X utf8 -B scripts/search_corpus.py '네크로맨서' --character --json
& $python -X utf8 -B scripts/search_corpus.py 'https://poe2db.tw/kr/Curse_Area' --character --character-extra-limit 1
& $python -X utf8 -B scripts/search_corpus.py '/skillOverrides/41162' --character --json
& $python -X utf8 -B scripts/search_corpus.py 'AscendancyWitch2Small3' --character --json
```

마지막 예시는 저장 표에는 ID가 있지만 공식 원본 대응은 없는 사례다. 다른 동명 Life 표의 공식 후보로 바꾸지 않고 페이지 원문과 미연결 사유를 제공한다. URL·이름 검색은 여러 표현 후보를 반환할 수 있다. 복수 표현의 본 효과를 개별 노드에 자동 배정하지 않으며 `unbound_main_effects`로 별도 표시한다. passivePopup 등도 별도 원문으로 보존한다. `--character-extra-limit 0`에서도 개수·생략 수·원문 경로와 불확실성은 유지된다.

[보강 수집·검증 보고](../abyssal_supplement/REPORT.md) · [보강 스키마](../abyssal_supplement/SCHEMA.md). 버전은 version_unconfirmed이며 override 적용·인게임 검증은 하지 않는다.

## 원문 1단계 연결 조회 추가

`--character --character-neighbors`는 정확한 `/nodes/key` 한 개의 원문 연결 대상과 공식/한국어 후보를 보여준다. 이름 검색으로 pointer를 선택하는 흐름, 옵션과 한계는 [인접 조회 사용법](../character_neighbors/README.md), [자체 검증 및 독립 검토 보고](../character_neighbors/REPORT.md)를 참조한다. 기존 이름·ID·stats 검색 동작은 유지한다. **독립 검토 완료·이번 범위 마감**, 전체 AUDITED_PARTIAL이다. 판정은 대표 4노드와 직접 관련 CLI에 한정하며 게임 배분·경로·포인트·override·한국어 효과 및 버전 동일성을 인증하지 않는다.
