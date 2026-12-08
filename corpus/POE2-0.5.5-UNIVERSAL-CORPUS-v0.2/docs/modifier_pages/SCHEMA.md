# 한국어 ModsView 전수 정규화 스키마 1.0

상태 **AUDITED_PARTIAL**. 대상은 `collections/poe2db_modifier_pages/manifest.json`의 저장 응답이다. 웹 요청·운영 DB·기존 조회 통합은 하지 않는다.

## 파일과 출처 단위

- `derived/modifier_pages/normalized.json`: 출처, 페이지/객체, 행, 관계, 색인, 미해결 상태 전체.
- `indexes.json`: page/category/explicit_mod_id/crafting_item 색인. 값은 출처 행 ID 배열이다. 빈 category와 행 없는 페이지도 키를 유지한다.
- `unresolved.json`: 원문 존재와 식별/해석 공백 목록. 행당 복수 진단이 가능하다.
- `INDEX.md`, `categories/*.md`: 원래 분류별 요약과 식별 상태별 첫 원문 사례. 파일 수는 게임 mod 수가 아니다.

`sources`는 manifest 레코드 전체를 유지한다. `source_id`는 요청 URL SHA-256 앞 16자의 로컬 키다. 요청/최종 URL, 수집 시각, HTTP 상태, 바이트, 해시, 언어 링크, 원래 수집 상태를 보존한다. `manifest_pointer`는 기존 manifest의 레코드 위치다.

`pages`는 URL별 ModsView 객체이다. `view_index`와 UTF-8 해독 문자열 기준 `character_start/end`(끝 제외)가 JSON 위치를 지정한다. 바이트 offset이 아니다. `object_key_order`는 최상위 필드 순서다. `context`는 `ids/baseitem/config/gen/opt` 및 비배열 추가 필드 전체다. 특히 `ids`는 객체 맥락 배열로 보존하며 mod 행 수에 넣지 않는다. `baseitem.attr`, `baseitem.tags`, `opt.tags` 등 중첩 값/자료형도 유지한다. 같은 상위 href인 subclass 페이지는 URL별로 분리한다.

다른 최상위 배열은 category로 원래 이름 그대로 보존한다. 새 배열의 의미는 `interpretation_unsupported`이며 빈 배열도 제거하지 않는다. `categories`는 원래 순서 및 출처 행 ID 순서를 갖는다. 비배열 미지 필드는 context에 남기고 해석 미지원으로 표시한다.

`rows[].source_row_id` = 페이지 키 + RFC6901 pointer다. 게임 ID가 아니다. `source.json_pointer`는 해당 ModsView 객체 기준 category/행 위치다. `raw_value`는 모든 원래 필드·값·중첩 순서·자료형을 보존한다. `Name`, `ID`, 숫자형 ID처럼 보이는 값 등을 임의 mod ID로 승격하지 않는다. 명시 Code와 `Data/Mods` 또는 `Data\Mods` query만 별도 `identification.evidence`로 읽는다. 두 근거가 다른 ID이면 `conflicting_identifiers`, 단일 ID이면 `explicit_id`, 없으면 `field_absent`다. 비객체 행도 보존하고 `unsupported_row_type`으로 남긴다.

Name의 역할은 파일럿 정책을 유지한다. normal 표시 이름, 제작 아이템 HTML, 자기 명시 ID로 뒷받침된 표기, 기타 미분류를 구분한다. `Name` 링크는 원래 HTML·href·해독 문자열 위치와 함께 남긴다. Level/reqlvl/DropChance/WeightList 등의 원문 보존은 의미 해석 완료가 아니다. 가중치→확률, 착용/아이템 레벨 확정, 문장별 stat 대응, 숫자 역산은 수행하지 않는다. 새 필드는 raw_value에서 보존되고 `interpretation_unsupported` 진단에 남는다.

## 관계와 색인

- `essence_item_class_mod`: essence/perfect_essence 행의 Name 링크·명시 Code/query·같은 페이지 baseitem 맥락.
- `alloy_item_class_mod`: 위 category에서 **IsAlloy가 JSON true인 행**. 이름 유사성으로 Alloy를 판단하지 않는다.
- `item_link_category_expression`: 다른 category 행에 실제 있는 Name 링크와 표현의 동시 기재. 룬/소울코어의 일반 `socketable`과 `bonded`, `liquid` 등을 원래 category로 분리한다. 이는 mod ID·내부 stat 연결이나 실제 제작/장착 가능성 보장이 아니다.

관계는 출처 행마다 한 건이다. 같은 행의 이미지/문자 링크가 같은 URL인 경우 item_urls에서만 중복 제거한다. 원래 링크 배열은 item_link_evidence에 그대로 남긴다. 서로 다른 페이지/행의 같은 ID·제작 아이템 관계는 제거하지 않는다. 모든 관계에 원문 위치, class 맥락, 명시 근거, version_unconfirmed, 효과 동일성 미확정, 인게임 미검증을 유지한다.

`source_listed`는 출처 행의 기재만 의미한다. Essence/Alloy에 단일 명시 ID 또는 단일 아이템 URL 근거가 없으면 `link_unconfirmed`다. 한 제작 아이템의 여러 효과 ID는 정상적으로 보존하는 다중 기재 사실이며 오류/손상으로 진단하지 않는다.

ID 색인은 충돌 행의 양쪽 명시 ID 근거도 참조할 수 있다. 따라서 색인 포함이 확정 연결은 아니다. `id_groups`의 `multiple_source_rows/multiple_candidates`는 같은 ID 문자열의 여러 출처 행 집합이며 게임 효과 동일성을 보장하지 않는다. 이 단계에서는 RePoE 관계를 추가하지 않는다. 영어는 `not_collected`; 저장 언어 전환 링크를 문장 대응으로 확장하지 않는다.

## 상태와 한계

|상태|의미|
|---|---|
|explicit_empty_array|해당 출처에 실제 빈 배열. 게임상 불가능 아님|
|field_absent|명시 ID 근거가 해당 행에 없음. 행/효과 부재 아님|
|conflicting_identifiers|같은 행의 Code/query ID 충돌|
|multiple_candidates|같은 명시 ID 문자열의 여러 출처 행, 표현 동일성 미확정|
|interpretation_unsupported|원문 보존, category/필드/Name 의미 해석 미지원|
|parsing_failed / parsing_unsupported|호출 부재·엄격 JSON 실패 / 제한된 JS 구문 미지원. 정상 빈 목록 아님|
|not_collected|영어·추가 hover 등 미수집|
|version_unconfirmed|수집 시각과 별개로 데이터 버전 미인증|

JS 실행 없이 기존 제한 lexer와 엄격 JSON 해독기를 재사용한다. 문자열/주석의 가짜 호출은 제외하며 템플릿 등 안전 판별이 어려운 구문은 거부한다. 자세한 지원/거부 정책은 기존 파일럿 SCHEMA.md를 따른다.

## 독립 진단 검사

`validate_modifier_diagnostics.py`는 기존 KR/US 조사 원문을 별도로 읽어 Code/query ID·이름·category·제작 경로·위치를 구성한다. 생산 코드의 진단 목록을 예상값으로 사용하지 않는다. 같은 category/제작 경로의 명시 ID 그룹과 반대 언어의 동명 행만 비교한다. 기준 그룹의 두 언어에서 관측한 Name 및 명시 ID 문자열이 이름 후보 범위다.

집계 단위는 **방향 있는 ID 그룹 → 반대 언어 행**이다. 역방향은 별개이며 같은 방향·그룹·상대 행의 중복은 거부한다. 같은 ID 그룹의 여러 기준 행은 근거 배열 하나로 유지한다. 양쪽 ID·행 참조·Code/query 근거·원문 위치·category·제작 경로를 원문 기대 집합과 대조한다. 이름 불일치 진단은 두 행이 동일 게임 mod여야 한다는 주장이 아니다. 한국어 전용 새 collection에는 이 양언어 진단을 생성하지 않는다.
