# 저장 한국어 전직 상세 정규화 스키마

**AUDITED_PARTIAL**. 이 자료는 저장 원문을 분리한 읽기 전용 후속 구현용 자료다. `version_unconfirmed`인 PoE2DB와 공식 `commit_labeled_0.5.5` 후보를 연결하며 효과·버전·게임 동작 동일성을 인증하지 않는다. 기존 baseline `0.5`를 보충하거나 병합하지 않는다.

## 출처와 범위

`scopes.index_candidates`는 인덱스 209행에서 나온 페이지 209개, `representative_extras`는 Titan·Abyssal Lich·Rupture the Flesh 3페이지다. `english_candidates`는 실제 언어 메뉴 href의 212개 `not_collected` 레코드다. 기존 Titan/Colossal Capacity 영어 원문은 `previous_local_source`에만 존재한다. 효과 본문 추가 링크는 인덱스 후보가 아니다.

source_rows는 카드 순서·한국어 제목·상세/hover URL·클래스/전직 링크·원문 HTML과 위치를 유지한다. 각 page는 원래 manifest 레코드 전체, 역할, 상태를 유지한다. 자료가 없는 필드는 null/빈 배열/명시 상태로 구분하며 0이나 게임상 기능 부재로 바꾸지 않는다.

## 레코드 단위

|영역|의미|
|---|---|
|source_rows|인덱스 제목 카드 출처 행. 이름/URL로 임의 병합하지 않음|
|pages|저장 응답 페이지. 세 수집 범위를 분리|
|expressions|ID 또는 PassiveSkillsHash가 있는 Attr 표. 모든 행·순서·셀 HTML·링크를 보존|
|popups|newItemPopup 컨테이너. 본 전직과 추가 표현을 분리|
|effects|implicitMod 블록. 모든 위치와 순서를 보존|
|other_effect_blocks|explicitMod·qualityMod 블록. 일반/Quality를 클래스 값 그대로 분리|
|hover_links|data-hover가 있는 원문 앵커. 메뉴·관련 맥락도 포함하며 자동 게임 관계 아님|
|language_links|한국어/영어 실제 언어 전환 앵커|
|svg_elements|svg와 그 자손의 그림 요소·속성·원문. 선행/배분 규칙으로 해석 안 함|
|official_links|표의 식별 근거에 따른 공식 후보. nodes/skillOverrides 분리|
|followups|hash-only, 표 부재, 정상 대체 대표의 후속 범위를 구분|

레코드 ID는 `SHA256(요청 URL)의 앞 16자리:영역:문자 시작 위치`다. page는 `:page`, expression은 기존 `:table:위치`를 유지한다. 이는 **고정 저장 snapshot 안의 로컬 식별자**이며 게임 안정 ID나 향후 다른 HTML에서도 같은 의미라는 보장이 아니다. 전체 URL·응답 SHA-256·수집 시각·manifest 위치를 함께 제공하며 충돌/중복을 검증한다.

`raw`는 tag/attrs/HTML/text/character_start/character_end를 보존한다. 위치는 UTF-8 디코딩 후 Python 문자열의 문자 인덱스이며 byte offset이 아니다. byte 무결성은 manifest의 크기/SHA-256으로 별도 확인한다. page provenance를 각 레코드 source에 제공한다.

## 본 표현·추가 팝업의 연결

`ascendancyPassivePopup` 클래스는 본 전직 팝업 문서 역할이다. `GemPopup`와 `gemPopup`은 대소문자를 유지하며 monsterNormalPopup, notablePopup, keywordPopups, NormalItemPopup과 함께 추가 팝업으로 둔다. HTML id 속성이 없으면 popup_id=null이다. 로컬 record_id와 원래 popup_id를 혼동하지 않는다.

현재 페이지별 본 전직 팝업과 Attr 표가 각각 하나여서 `same_page_unique_ascendancy_class`로 문서 내 결합한다. 순번·표시 이름으로 추가 팝업을 선택하지 않는다. 추가 팝업의 expression_ids는 비어 있다. 이 결합은 게임 표현 동일성 판정이 아니다. 소유 팝업은 원문 범위 안에서 가장 작은 포함 컨테이너로 계산한다. 팝업 밖 효과·링크는 `page_context`로 남기며 본 전직 효과에 자동 추가하지 않는다. 클래스 맥락 Abyssal Lich는 본 전직 팝업/Attr가 없는 상태를 유지한다.

## 텍스트·재조립 정책

HTMLParser가 해석한 문자 참조를 복원하고 모든 하위 텍스트 노드를 문서 순서대로 연결한다. **공백 strip/collapse, br의 임의 줄바꿈 삽입, 숫자·부호·단위 정규화는 하지 않는다.** 생산 Document와 검증 전용 AuditHTML은 별도 구현이지만 동일 규칙을 적용한다. 속성 표 label/value는 기존 정책대로 양끝 공백만 strip한다. 효과와 raw.text에는 strip을 적용하지 않는다.

page.html_parts는 겹치지 않는 바깥 표/팝업/효과 레코드 참조와 나머지 literal HTML 조각이다. 레코드 raw.html을 넣어 전체 HTML 바이트를 재조립하고 원문과 비교한다. 동시에 독립 DOM에서 각 레코드의 HTML/text/위치/순서/부모 포함 관계를 대조하므로 단순 원문 사본만 남겨 검증을 통과시키는 방식이 아니다.

## 공식 연결 상태

- `id_hash_match`: ID와 hash/skill 문자열이 하나의 공식 레코드와 모두 일치.
- `hash_only_match`, `id_only_match`: 해당 근거만 일치.
- `conflicting_identifiers`: ID와 hash가 서로 다른 공식 대상을 가리킴.
- `multiple_candidates`: 둘 이상의 대상 또는 식별값. 공간이 달라도 합치지 않음.
- `official_target_not_found`: 명시 근거가 있지만 공식 대응 없음.
- `identifier_table_absent`: 페이지의 식별 표 부재 또는 표 내 식별 근거 부재.
- `structure_unconfirmed`: 페이지 구조가 패시브 상세로 확인되지 않음. 연결 상태와 분리된 page 상태.

candidate는 area, 공식 pointer/record_id, 객체 key, skill, 내부 id/name, id_match, hash_match, key_string_also_matches를 별도로 제공한다. effect_equivalence/version_equivalence는 unconfirmed, in_game_verification은 unverified다. override_pairs는 고정 원본의 소유자·원본/대체 측을 별도로 유지하며 nodes를 덮어쓰지 않는다.

Devotion to the King 38813의 공식 id=null/name=""은 hash_only_match다. 동명 키타바의 각인 두 행은 16276/60913으로 분리한다. Rupture the Flesh는 skillOverrides/390과 overridePair 23352→390이며 정상 id_hash_match를 `representative_scope` 후속 항목으로 분류한다. 기존 조사 unresolved.json은 변경하지 않았다.

## 파일과 검증

- normalized.json: 전체 분리 레코드·문서 재조립 조각·상태.
- index.json: URL/source row/명시 ID/hash/한국어 제목/popup type/공식 pointer별 참조 배열. 동일 이름을 하나로 합치지 않음.
- official_links.json: 공식 연결 별도 사본.
- unresolved.json: 미해결·정상 대표 후속·영어 미수집·전역 공백.
- INDEX.md: 사람용 개요·원문 제목 색인.

기존 검증기의 expression_id와 효과 text 검사도 먼저 수정했다. 표 ID와 연결 ID를 원문 URL/위치에서 각각 다시 산출한다. 효과 진단은 `effect_offset_mismatch`, `effect_html_mismatch`, `effect_text_mismatch`로 구분한다. 실패는 빈 결과나 자료 없음으로 변환하지 않으며 CLI는 FAIL/non-zero다.

신규 검증기는 별도 HTMLParser와 공식 고정 원본으로 출처·표/팝업/효과·포함 관계·공식 후보·진단·색인을 다시 계산한다. 생산 정규화 결과를 기대값 생성에 호출하지 않는다. 원문 수치는 하드코딩한 합격 조건이 아니며 매번 원문에서 집계한다.
