# 1단계 연결 조회 출력 스키마

최상위 `official_source`, `korean_source`, `korean_snapshot`에 원문 경로·URL·수집 시각·해시·버전 근거를 담는다. `node`는 지정 레코드, `neighbors`는 같은 nodes key를 묶은 대상 설명, `relations`는 **발생 위치별 전체 근거**다. `counts`는 고유 대상 수와 원문 참조 발생 수를 구분한다.

## 공식 레코드와 한국어 후보

- `official.record_id`, `pointer`, `space=nodes`, `source_key`, `raw`: 고정 공식 원문 그대로다. `raw.id`, `raw.skill`, key를 각각 유지한다. `stats_state`는 absent/null/empty_array/display_strings/unsupported_structure를 구분한다.
- `korean.candidates`: 검토된 한국어 snapshot의 출처 행·pointer·이름·effects·귀속 상태·명시 ID/skill 근거를 재사용한다. 각 후보의 `matched_candidate`, `all_official_candidates`를 유지하며 nodes 이외 공간을 섞지 않는다. 조회 대상의 실제 공식 식별값도 대조한다. 이름 유사도로 새 연결을 만들지 않는다.
- `korean.status`: `identifier_candidate`, `multiple_candidates`, `no_identifier_candidate`. 후보가 둘 이상이거나 한 한국어 행이 여러 공식 대상으로 대응되면 복수 상태를 유지한다. 잘못된 식별 근거는 `korean.diagnostics` 및 전체 진단에 남기고 후보에서 제외한다.
- `context_exceptions`: 해당 노드의 기존 정규화 예외를 별도 보존한다. 예를 들어 root의 미해결 group은 인접 nodes 대상이 아니므로 이웃으로 만들지 않는다.

## 관계 근거

범위는 지정 nodes 레코드의 **out/in/edges 배열에 실제 기록된 참조**다. 전체 그래프를 무방향화하거나 다른 노드의 배열을 역산해 빈 in/out에 채우지 않는다.

- `kind=out/in`: 소유 배열의 `pointer`, 원래 값과 자료형의 `reference_value`, `from_key`, `to_key`. `out`이면 owner→target, `in`이면 target→owner라는 원문 표현만 기록한다. 반대쪽 원문 배열에 적힌 위치는 `reciprocal_pointers`; 없으면 `reciprocity=absent`, 원문 비대칭으로 남긴다.
- `kind=edges`: 소유 노드 `/nodes/key/edges/i`와 그 값인 전역 edge 인덱스를 구분한다. `edge_pointer`, `edge_raw`, `from_pointer`, `to_pointer` 및 끝점을 모두 제공한다. `owner_endpoint`는 from/to/both다. 자기 자신으로 돌아오는 edge도 한 발생 위치당 한 번 보존하며 동일 인덱스가 두 번이면 두 건이다.
- `occurrence_id`는 이번 조회 배열의 참조 번호다. `neighbors[].relation_occurrences`가 이를 참조한다. 안정 식별 근거는 원문 pointer다.
- `self_loop`, `duplicate_index_positions`, edge의 `out_pointer_observed`/`in_pointer_observed`로 원문 예외·중복·표현 차이를 볼 수 있다. 같은 대상에 out/in/edge가 모두 있어도 관계를 지우지 않는다.
- nodes 참조 실패는 `unresolved_reference`, edge 인덱스 실패는 `unresolved_edge_index`, 소유자가 해당 edge 끝점에 없으면 `edge_owner_not_endpoint`로 보존한다. 끝점이 맞지 않는 edge로 임의의 정상 이웃을 만들지 않는다.

## 상태와 표시 제한

`found`는 지정 원문 조회 성공, `found_with_observations`는 비대칭/미해결 등의 관측 진단이 동반된 조회다. 두 상태 모두 게임 적용 가능 판정이 아니다. `invalid_selector`는 정확한 nodes 공간 선택 형식 오류, `not_found`는 해당 공식 key 부재다.

`--limit`은 `neighbors` 설명만 제한한다. 모든 관계와 진단은 최상위에 유지하며 선택된 대상의 공식 stats·한국어 후보를 자르지 않는다. 다른 분야 필터를 조용히 무시하지 않고 옵션 오류로 거부한다. 원문 null/빈 값/미지원 자료형은 원문과 상태로 남기며 효과 0이나 다른 snapshot 문구로 바꾸지 않는다.
