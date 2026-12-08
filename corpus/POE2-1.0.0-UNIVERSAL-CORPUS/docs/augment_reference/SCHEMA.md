# 저장 augment 조회층 스키마

`derived/augment_reference/reference.json`: sources, records, counts. `unresolved.json`: 항목별 진단과 공통 공백. 원본 JSON key를 Metadata로 사용하며 출처 순서를 유지합니다. 게임 아이템 동일성이나 최신 버전을 확정하지 않습니다.

- records[].metadata: 원문 key. record_id: 원본 SHA-256 접두부와 JSON pointer. source: source_id와 RFC6901 pointer.
- raw_value: 전체 원본 객체 그대로. 미해석 필드도 삭제하지 않습니다. categories는 원문 객체 순서대로 배열화하고 각 raw_value와 pointer를 보존합니다.
- category/target: 원문 명칭·문자열 또는 배열 자료형 그대로. channels는 ordinary/bonded를 분리하며 stats/stat_text 및 각각의 원문 pointer·상태를 갖습니다. 문구와 stat 배열의 순번을 일대일 대응 근거로 삼지 않습니다.
- 상태: field_absent, null, empty_array, empty_object, empty_string, source_present. internal_stat_only는 stat가 있고 문구가 없는 경우입니다. raw_numeric_values_status=field_absent는 현재 원문에 숫자 배열이 없다는 뜻입니다. 문구에서 역산하지 않습니다.
- names: value/language/source/pointer 또는 source_row_id/evidence. EN은 base의 동일 Metadata 문자열, KO는 저장 상세 Type Metadata→정확 URL→class 행 링크입니다. baseline은 입력으로 쓰지 않습니다.
- korean.rows: 출처 행 단위, 원래 raw_value·page_context·category·effect_channel·source·관계와 Type 근거 전체. source_candidates는 식별 근거에 따른 별도 출처 연결이며 문장별 stat/효과/버전 동일성은 unconfirmed입니다. 복수 Metadata·링크는 multiple_candidates로 남깁니다. no_confirmed_identity_bridge는 연결 근거 미확보입니다.
- sources: URL/최종 URL/로컬 경로/수집 시각/해시/응답 상태/바이트/버전. recording_status=not_recorded는 기존 기록이 없는 값입니다. 새 값을 추정해 채우지 않습니다.
- 검색 JSON: found/not_found, search_mode, total/shown/omitted, results와 해당 sources. 표시 제한으로 아이템 내부 효과·조건을 자르지 않습니다. 같은 이름의 다른 Metadata는 별도 레코드입니다.

raw_value의 원문 필드·값·순서·자료형 보존은 검증기에서 원본 전체와 비교합니다. 한국어 링크는 기존 정규화 전체 행과 별도 예상 집합을 비교하고 대표 HTML의 ModsView 객체 및 Type 셀과 대조합니다. 번역 엔진·게임 규칙·제작 확률·Enchantments 범위는 이 스키마의 의미가 아닙니다.
