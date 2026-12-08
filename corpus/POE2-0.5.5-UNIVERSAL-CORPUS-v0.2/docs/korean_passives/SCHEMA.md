# 한국어 패시브 최소 정리 스키마

`records.json`의 단위는 수집 JSON `/nodes/<key>` 출처 행이다. `source`는 요청/최종 URL·UTC·HTTP·바이트·SHA-256·로컬 경로·수집분을 보존한다. `official_source`는 별도 공식 고정 커밋 근거다. 기존 baseline 0.5를 보충 값으로 사용하지 않는다.

- `source_row_id`: `ko-tree:<snapshot>:<source key>` 로컬 식별자. 게임 내부 ID가 아니다.
- `pointer`, `source_key`, `raw`: JSON 위치, 원문 객체 key, 모든 node 필드/자료형/빈 값/순서를 보존한 값. 전체 최상위 원문은 collection 응답 파일에서 읽는다.
- `name`: 원문 값. 한국어가 없는 이름을 자동 번역하지 않는다. `korean_name_observed`, `placeholder_observed`는 문자 관측이며 번역 품질 인증이 아니다.
- `effects`: 원래 stats 배열의 `index`, `pointer`, `raw`, `display`. 표시 값은 `[내부키|표시 문구]`의 표시 부분과 HTML 문자 참조만 기계적으로 펼친다. 원문은 함께 보존한다. 증가/증폭·단위·조건·문구 순서를 해석하거나 합산하지 않는다.
- `stats_state`: `absent` 필드 없음 / `null` 명시 null / `empty_array` 빈 배열 / `display_strings` 문자열 배열 / `unsupported_structure` 해석 미지원. 빈 배열은 게임 효과 없음/수치 0이라는 뜻이 아니다.
- `source_scope`: root key는 `root`, `ascendancyName` 필드가 있는 행은 `ascendancy`, 나머지는 `general`. PoE2DB 원문 구조 분류이며 공식 전직 선언·배분 가능성 판정이 아니다. 일반 행에도 unlockConstraint 등 조건이 있을 수 있다.
- `effect_attribution`: `same_source_node_stats`는 동일 원문 객체의 stats라는 뜻. 공식 문장별 대응이 아니다. 효과를 추출하지 않은 경우 `no_display_effects_extracted`.
- `official_candidates`: 고정 공식 원본의 **nodes와 skillOverrides를 별도로** 탐색한다. 양쪽의 명시 `id` 및 `skill` 문자열 일치만 근거로 사용한다. key·이름·순번만으로 연결하지 않는다. 양쪽 공간에 후보가 있으면 모두 남긴다. 각 후보의 공식 pointer/record_id, 실제 비교 필드·값, 효과/버전 미확정과 인게임 미검증 상태를 보존한다.
- `official_match_status`: `id_and_skill_match`, `id_only_match`, `skill_only_match`는 식별 문자열 근거만 의미한다. `multiple_candidates`는 둘 이상 후보(충돌 포함), `no_official_match`는 식별자는 있으나 후보 없음, `identifier_absent`는 명시 근거 없음. 원문에 `PassiveSkillsHash`라는 별도 필드가 있다고 가정하지 않으며 실제 필드명 `skill`을 사용한다.

JSON 조회는 최상위 출처와 각 출처 행의 원문·대응 근거를 함께 반환한다. Markdown은 전체 효과를 표시하고 원문 JSON 경로를 제공한다. `found`/`not_found`는 저장 자료 검색 상태이며 게임 존재 여부가 아니다. 표시 제한은 결과 행에만 적용하고 각 선택 행의 효과나 후보를 자르지 않는다.

현재 자료는 같은 공식 node key 집합을 담지만 전직 선언·표시 값 등에 차이가 있다. 공식 commit_labeled_0.5.5와 PoE2DB version_unconfirmed를 동일 버전으로 인증하지 않는다. 별도 skillOverrides 영역은 수집 JSON에 없으며 노드에 대체 레이어를 적용하지 않는다. 원문 소속·연결·조건 등 이번에 해석하지 않는 필드는 `raw`에 유지한다.
