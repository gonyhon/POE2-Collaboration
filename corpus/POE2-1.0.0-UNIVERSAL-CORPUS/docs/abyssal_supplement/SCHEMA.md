# Abyssal Lich 보강 스키마와 해석 한계

기존 [한국어 전직 상세 스키마](../ascendancy_details/SCHEMA.md)를 사용한다. 기존 212페이지 정규화와 collection은 수정하지 않고 `derived/abyssal_supplement` 및 `collections/poe2db_abyssal_supplement`에 별도로 저장한다. AUDITED_PARTIAL, PoE2DB version_unconfirmed를 유지한다.

- `candidates.json.all_links`: 저장 Abyssal Lich HTML의 실제 PassiveSkills 앵커 전체. href, 해석 URL, 제목, 문자 위치, 원문 HTML, 기존 수집 여부를 보존한다. `rows`와 `urls`는 이번에 미수집으로 확인된 출처 행/URL이다.
- 보강 source_row_id는 부모 HTML SHA-256 접두부·`abyssal-link`·문자 위치다. 카드 번호나 게임 노드 ID가 아니다. `card_order`는 기존 스키마에 맞춘 앵커 순서이며 공식 소속 근거가 아니다.
- manifest는 후보별 상태·attempts·요청/최종 URL·UTC 수집 시각·HTTP 상태·Content-Type·바이트·SHA-256·원본 경로를 보존한다. `redirected`, `same_final_url_candidates`는 URL 이동/중복 대상 관측이지 게임 동일성 판정이 아니다. 성공 파일 재사용은 원래 시각과 해시를 유지한다.
- 정규화 `collection_id=abyssal_supplement`, `collection_outcomes`, 페이지 source의 collection_id로 기존 snapshot과 구분한다. provenance의 manifest/local/normalized 경로 및 시각은 보강 자료를 가리킨다. 실패/오류 응답은 원문과 manifest에 남기고 정상 상세에 섞지 않는다.
- 페이지 `expression_popup_binding`은 표 1개·본 전직 팝업 1개인 문서 관계만 `same_page_unique_ascendancy_class`, 나머지는 `page_candidates_unconfirmed`다. 이름·순번으로 좁히지 않는다. 복수 표현의 `main_popup_ids`·팝업/효과 `expression_ids`는 페이지 후보 목록이며 개별 효과 귀속 확정이 아니다.
- popup `role`은 기존 CSS 분류다. ascendancyPassivePopup 외 passivePopup도 별도 원문 영역에 남는다. `interpretation_status=document_css_role_only`는 그 역할을 게임상 추가 효과/전직 소속으로 확정하지 않는다는 뜻이다.
- 조회에서는 미확정 페이지의 `main_effects`에 개별 효과를 배정하지 않는다. `unbound_main_effects`에 페이지 본 팝업 효과 후보를 별도로 제공한다. 추가 팝업·추가 효과·page_context와 섞지 않으며 각 표시 제한의 전체/표시/생략/full_source를 보존한다.
- 공식 nodes와 skillOverrides는 별도 공간이다. id_hash_match는 저장 ID/skill 숫자 문자열 일치만 뜻한다. 공식에 없는 ID/hash는 official_target_not_found이며 공식 레코드를 만들어 복구하지 않는다. 효과·버전 동일성과 인게임 검증은 미확정이다.
- 보강의 정확한 ID/hash/표 ID 검색은 해당 표의 후보만 사용한다. 대응 없는 표의 ID 검색은 페이지 원문으로 반환하며 다른 동명 표의 공식 후보로 바꾸지 않는다. 이름·URL·팝업/효과 ID의 페이지 후보 범위에는 다른 표현이 함께 나타날 수 있으며 이를 개별 효과 연결로 확정하지 않는다.

원본 HTML 전체는 기존 html_parts와 raw 레코드로 재조립할 수 있다. 새로운 비해석 내용은 원문에 보존하며 실제 제작 수치·부여 관계·배분 규칙으로 자동 해석하지 않는다. URL 수·표 수·효과 블록 수는 게임 노드 수가 아니다.
