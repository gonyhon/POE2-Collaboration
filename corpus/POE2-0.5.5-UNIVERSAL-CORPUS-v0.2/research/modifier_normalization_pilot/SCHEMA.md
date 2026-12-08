# Modifiers 대표 정규화 파일럿 스키마 1.0

전체 상태는 **AUDITED_PARTIAL**. [pilot.json](pilot.json)은 조회용 운영 데이터가 아닌 독립 파일럿이다. [선행 조사](../modifier_source_probe/REPORT.md)의 manifest에 있는 바이트만 읽는다.

## 출처와 선택 범위

`sources`는 기존 manifest 35건의 필드를 모두 유지하며 `source_id`와 프로젝트 기준 `local_path`를 추가한다. 원래 URL·최종 URL·collected_at·HTTP status·bytes·SHA-256·version_status를 변경하지 않는다. `source_id`는 URL SHA-256 앞 16자로 만든 로컬 참조 키이며 게임 ID가 아니다.

다른 레코드의 `source.source_id`에서 해당 출처를 찾는다. `json_pointer`는 JSON 파일에서는 RFC 6901 pointer, Rings에서는 `view_index`로 지정한 ModsView 객체 내부 pointer다. HTML의 `character_start/end`는 UTF-8로 해독한 문자열의 시작 포함·끝 제외 위치이며 바이트 offset이 아니다. 원문 파일은 따로 복제하지 않고 보호된 선행 조사 경로를 참조한다.

`selection`에 범위를 명시한다. Rings 두 페이지의 모든 ModsView category·행, 대표 아이템 3개의 양 언어 상세 중 모든 newItemPopup/Type 행/Class-Modifier 표, augments 2레코드, 선행 evidence의 번역 5객체·토큰 1객체 및 참조 handler가 대상이다. 313개 augments 및 10,759개 번역 객체 전체의 정규화 완료를 뜻하지 않는다. 탐색 목록·시장 가격·레시피 표 등은 이번 정규화 대상으로 해석하지 않는다.

## 레코드

| 키 | 보존 단위와 필드 |
|---|---|
| `pages` | Rings 언어별 ModsView. `view_context`는 비배열 필드 전체, `categories`는 빈 배열을 포함한 category와 row_id 목록. JSON 시작/끝 위치도 보존 |
| `modifier_rows` | category별 행. 원래 모든 필드는 `raw_value`에 그대로 보존. ordinal은 출처 위치일 뿐 ID가 아님 |
| `identification` | Code와 Data\\Mods query 근거를 각각 `evidence`에 보존. 단일 명시 ID만 `mod_id`에 제공. Name의 의미는 `name_role`, 원문은 `name_raw`, 링크는 `name_links` |
| `item_pages` | URL, 실제 Type Metadata 행, 모든 대표 popup HTML/텍스트/순서, Class-Modifier 표의 헤더와 출처 행. popup의 표현 동일성은 미확정 |
| `popups[].blocks` | property/implicitMod/explicitMod/bondedMod의 원문 HTML·텍스트·class·위치·순서. `effect_channel`은 ordinary/bonded/other_source_block. 원문 전체 popup도 남겨 미추출 문구가 사라지지 않음 |
| `augment_items` | Metadata별 원래 객체 전체를 `raw_value`로 보존. category·target·limit·required_level·일반/Bonded 배열 모두 유지 |
| `translation_records` | 선택한 원본 번역 객체 전체. `ids`, 모든 English rule 및 추가 필드를 손실 없이 보존 |
| `token_records` | 실제 템플릿 key와 원래 files/generated_name/tokens. generated_name을 mod ID로 쓰지 않음 |
| `handler_records` | 참조된 handler ID·원문 정의·출처 pointer·확보 상태. 참조가 빈 배열이면 임의의 handler를 넣지 않음 |
| `unresolved` | 출처/행/관계별 진단. 한 행에 복수 문제가 가능하여 진단 합계를 고유 행 수로 해석하지 않음 |

Name 역할은 `display_name`, `crafting_item_markup`, `identifier_label_corroborated`, `possible_identifier_unconfirmed`, `unclassified_preserved` 등을 구분한다. normal 표시 이름을 ID로 읽지 않는다. corrupted Name이 자기 query의 ID와 일치하면 그 근거만 기록한다. 독립 Code/query가 없는 Name은 모양이나 다른 언어 이름이 같아도 명시 ID로 승격하지 않는다.

## 관계 타입

모든 관계는 `relation_id`, `type`, `status`와 effect_equivalence/version_equivalence=`unconfirmed`, in_game_validation=`unverified`를 갖는다. 출처 위치 또는 출처 행·page ID를 통해 원문과 시각까지 역추적한다.

| type | 의미·확정 범위 |
|---|---|
| `language_page_mapping` | 실제 언어 전환 href로 연결된 페이지. status=`site_language_link`. 문장/순번/popup의 대응을 보장하지 않음 |
| `language_expression_mapping` | 양쪽의 독립 명시 ID·category·제작 아이템 경로가 같으면 `id_string_match`. cardinality와 양쪽 행 배열 보존. 복수이면 `multiple_candidates`, 상대 Name만 맞으면 `link_unconfirmed` |
| `display_template_stats` | 원본 번역 객체의 ids와 rule 전체를 하나의 관계로 보존. string/condition/format/index_handlers를 실행하지 않음 |
| `display_tokens_stats` | 원본 템플릿과 token.stat·handler의 명시 연결. 숫자를 계산하지 않음 |
| `essence_item_class_mod` | 같은 ModsView 행의 제작 아이템 링크·명시 Code/query·class 맥락. 전체 raw_relation_fields 유지. status=`source_listed`는 사이트 기재만 의미 |
| `other_crafting_item_class_mod` | IsAlloy=true인 행을 Essence와 구분해 보존. 이름으로 Essence에 편입하지 않음 |
| `augment_item_category_stats` | Metadata·category·target·ordinary/bonded·stats/stat_text의 출처 기재 관계. 문장과 stat를 순번으로 1:1 연결하지 않음 |
| `item_page_metadata_mapping` | HTML Type과 export Metadata 키 문자열 일치. popup 동일성이나 효과·버전 일치 판정이 아님 |

Code와 query가 충돌하면 mod_id=null·`conflicting_identifiers`이며 확정 ID 관계에 들어가지 않는다. 다른 언어의 같은 배열 순번을 연결 근거로 사용하지 않는다. Name 기반 후보는 별도 미확정 관계와 unresolved에 남긴다.

`target`은 원래 문자열/배열 자료형 그대로다. `limit`이 없으면 null과 field_absent를 표시하고 0으로 해석하지 않는다. `raw_numeric_values_status=field_absent`이며 원시 숫자 값 필드는 생성하지 않는다. 일반/Bonded 문구와 stats를 서로 복사하지 않는다.

## 상태 구분

- `http_access_failure`: manifest의 실제 비성공 응답. 이번에는 HTTP 403 7건. 해당 HTML을 옵션 자료로 해석하지 않음.
- `not_collected`: 링크는 있으나 저장 manifest에 응답이 없음. 필드 부재나 접근 실패와 다름.
- `field_absent`: 선택 원문에 해당 필드가 없음. 값 0 또는 게임상 불가능을 뜻하지 않음.
- `extraction_unsupported`: 원문은 있으나 의미 분류를 지원하지 않음. 이번에는 알려지지 않은 category의 Name 역할을 원문과 함께 유지.
- `link_unconfirmed`: ID 없음, 상대 명시 ID 없음, Name만 일치, 기타 대응 근거 부족. `multiple_candidates`와 충돌도 진단에 남김.
- `source_listed`/`id_string_match`/`metadata_string_match`: 각각 출처 기재 또는 식별 문자열 일치만 확인. 효과·버전·인게임 검증과 별개.

`source_code_export_identity=unconfirmed`: 저장 master 코드가 해당 export를 실제 생성했다는 결합 근거가 없다. 모든 신규 자료는 기존 manifest의 `version_unconfirmed`를 유지한다.

## 안전 추출과 재현

HTMLParser로 script 요소를 읽고, 제한된 JS 어휘 분석으로 코드 위치의 `new ModsView(...)`만 찾는다. 줄 주석(`//`)·블록 주석(`/* */`)을 건너뛰고 작은따옴표·큰따옴표 문자열은 불투명 토큰으로 처리한다. 역슬래시 이스케이프 및 줄 연속을 구분하여 문자열 안의 가짜 호출을 읽지 않는다. 주석은 토큰 사이에 허용하지만 문자열을 제거하여 양쪽 토큰을 잘못 이어 붙이지 않는다. 정상 복수 호출은 모두 추출한다.

ModsView 문자열이 들어 있는 검사 대상 script에서 템플릿 리터럴, 문자열 밖 이스케이프 식별자, 정규식/나눗셈 판별이 필요한 `/`, 레거시 HTML 주석, 닫히지 않은 문자열·블록 주석은 `ParsingUnsupported`(ValueError 하위 타입, “파싱 미지원” 메시지)로 거부한다. 정규식이나 템플릿 내부의 호출처럼 보이는 내용을 추측하지 않는다. 이는 JS 전체 문법 검사나 실행 가능성 인증이 아닌 제한된 호출 위치 추출 정책이다.

호출의 단일 JSON 인수는 기존 엄격 JSONDecoder로 해독한다. eval/exec/JS 런타임은 사용하지 않는다. 중복 JSON key, NaN, 함수 호출·연산·추가 인수 등 JSON 외 문법은 계속 거부한다. 인수 내부 주석도 JSON 문법으로 허용하지 않는다. 호출 부재는 ValueError이며 파싱 실패·미지원·호출 부재를 정상 빈 목록으로 바꾸지 않는다. row 원문과 context를 재조립하면 원래 ModsView 객체 전체와 같아야 한다.

Name 기반 상대 행은 `identification.status=field_absent`인 경우만 독립 ID 없는 후보로 저장한다. 상대에 다른 명시 ID가 있으면 후보에서 제외하고 `unresolved.reason=explicit_id_mismatch`에 양쪽 행·ID·Code/query 근거·원문 위치를 남긴다. 상대 행 내부의 Code/query 충돌은 `row_identifier_conflict`로 따로 기록한다. 기존 정상 명시 ID 대응과 복수 후보 판정은 유지한다. 이 진단들도 효과·버전 동일성을 확정하지 않는다.

정상 `id_string_match`가 있어도 추가 동명 행 검사는 수행한다. 비교 범위는 반대 언어·같은 category·같은 제작 아이템 경로이며, 이름은 명시 ID 또는 해당 ID 그룹에서 관측한 Name 문자열이다. 불일치 진단은 이름 충돌 관측이지 두 행이 같은 게임 mod여야 한다는 주장이 아니다. 서로 다른 category나 제작 아이템 경로는 비교하지 않는다. 원문 순번은 위치 기록으로만 사용한다.

재실행: `python.exe -X utf8 -B scripts/normalize_modifier_pilot.py`. 출력 경로는 기본 `research/modifier_normalization_pilot/`; 테스트는 `scripts/test_modifier_pilot.py`다. 정확한 Python 경로·실행 결과는 [execution.json](execution.json)에 있다.
