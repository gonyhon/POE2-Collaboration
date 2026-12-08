# 공식 Character System 공통 정규화 스키마

전체 상태는 **AUDITED_PARTIAL**. 입력은 저장된 공식 커밋 `bd87e6512c92b868542eddfb1ba4ea8b6dc2da36`의 data.json 하나이며 `commit_labeled_0.5.5`다. PoE2DB 대표 원문(`version_unconfirmed`)과 baseline(`0.5`)은 입력에 섞지 않는다.

## 파일과 무손실 보존

- `derived/character_system/normalized.json`: 출처, records, envelope, 관계, 역색인, 클래스 색인, 예외.
- `relations.json`: source/relations/reverse_index/class_index의 별도 사본. 검증기가 본 파일과 일치를 확인한다.
- `unresolved.json`: 예외·미해결 전체. 원본 예외를 수정하거나 삭제하지 않는다.
- `INDEX.md`: 일반 노드·전직 노드·대체 레코드와 클래스/전직 개요. 사용 가능 수를 나타내지 않는다.

`records`는 classes, ascendancies, nodes, groups, edges, skillOverrides, jewelSlots를 구분한다. 각 레코드의 `record_id = commit + ':' + JSON pointer`. `source_key`는 원래 객체 key 문자열 또는 배열 위치 정수다. 클래스 배열 위치는 출처 참조이며 안정적인 게임 ID가 아니다. `identifiers`는 존재하는 skill/id/name만 별도로 복사하며 null·빈 이름을 유지한다. key와 skill과 내부 id는 같은 필드가 아니다.

`raw`에 모든 중첩 필드·자료형·null·빈 배열·순서를 보존한다. classes.raw 안의 ascendancies와 별도 ascendancies 레코드는 의도된 출처 중복이며 검증기가 양쪽을 원본과 비교한다. envelope는 최상위 순서·컨테이너 종류·나머지 최상위 필드를 보존한다. 재조립은 raw와 envelope로 이루어지며 JSON 값뿐 아니라 타입과 순서도 비교한다. 원문 공백/줄바꿈까지 재현하는 직렬화는 아니며 원본 바이트는 기존 조사 경로에 그대로 있다.

`stats`는 표시 문자열 배열이다. 내부 stat ID 배열로 해석하지 않는다. grantedSkill 전체 중첩 자료를 raw에 보존하며 이름/이미지로 젬 연결을 만들지 않는다.

## 관계와 상태

각 관계에는 relation_id, kind, owner_pointer/owner_record_id, pointer 및 원본 참조값이 있다. class_ascendancy, classStartIndex, ascendancyId, group, group_member, edge_from/to, out/in/edges, jewel_slot, override를 구분한다. 방향·원본 인덱스·중복은 유지한다. 연결은 출처 참조 해석이며 게임 규칙 인증이 아니다.

- `resolved_reference`: 명시 참조가 지정 검색 영역에서 정확히 한 출처 레코드를 가리킨다.
- `unresolved_reference`: 해당 영역에 대상 없음. 장착/배분 불가를 의미하지 않는다.
- `multiple_candidates`: 둘 이상의 출처 후보. 임의 선택하지 않는다.

overridePairs는 전체 구조를 순회하여 발견한다. 소유 위치·컨테이너 종류·빈 배열도 보존한다. 각 pair에 원본 측/대체 측, pair 위치, 원래 객체 삽입 순서(order)를 저장한다. 양쪽을 nodes와 skillOverrides에서 각각 검색하고 검색 영역·후보 영역·후보 레코드를 명시한다. 같은 숫자가 양쪽에 존재하면 multiple_candidates로 남긴다. 대체를 nodes에 적용하지 않는다. 현재 원본은 객체 또는 빈 배열이며 그 밖의 overridePairs 구조는 명시적으로 거부한다.

reverse_index는 대상 record_id별 관계와 original/replacement/target 측을 참조한다. class_index의 starts는 classStartIndex, 전직 소속은 ascendancyId에 근거한다. 대체 레코드 중 ascendancyId가 없는 항목을 소속 색인에 임의 추가하지 않는다. 그 관계는 override owner로 별도 확인한다.

## 예외 및 검증 정책

예외는 kind/pointer/value/reason과 필요 시 relation_id/side/검색 영역/후보를 포함한다. 원본에서 다시 계산한 정확한 예외 집합과 일치해야 한다. 광범위한 종류별 허용이나 정상화 과정의 누락을 원본 예외로 간주하지 않는다. 원본 예외가 있다는 사실은 검증 FAIL 사유가 아니지만, 예외 누락·추가·위치/참조/이유 변경은 FAIL이다.

root group, root 시작 간선의 in 비대칭, self-loop, 중복 간선과 노드 간선 인덱스, jewelSlots, 미선언 전직, override 양측 참조 및 미참조 skillOverrides를 검사한다. 미참조는 사용 불가가 아니다. 관계 방향·중복은 원본 pointer 단위로 집계하고 예외는 발생 위치 단위다. 204개 미선언 전직 참조 행과 12종의 미선언 ID를 구분한다.

검증기는 생산 관계/예외 함수를 호출하지 않고 원본 pointer 구조에서 예상 집합을 별도로 계산한다. 재조립·전체 레코드·관계·역색인·소속 색인·예외·별도 파일 사본을 검사한다. JSON 입출력/pointer/입력 해시 검증 유틸리티는 공유한다. 최단 경로·포인트 비용·인게임 적용·한국어 대응·대체 적용 검증은 포함하지 않는다.
