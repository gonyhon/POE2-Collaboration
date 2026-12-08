# 한손 철퇴 snapshot 읽기층 스키마

- collection: collections/poe2db_mace_bases/20260919/manifest.json. 요청/최종 URL, UTC, HTTP, 바이트/SHA-256, local_path, origin, source_row_ids, structure를 기록. reused는 원래 경로·시각·해시와 original_record/manifest를 유지한다. 새 파일은 html/에 저장. 재시도·우회 없음. base_detail_observed는 title+NormalPopup+Type Metadata 표를 본 상태이며 게임 정합성 인증 아님. access_failed/http_failed/request_failed/structure_unconfirmed/parsing_failed는 따로 남긴다.
- derived/mace_bases/20260919/records.json: list_source, repoe_source, pages, counts. 조회 단위는 URL별 page 묶음. 동일 URL 카드와 표현은 내부에서 분리한다. raw HTML/텍스트·원문 속성을 유지한다.
- list_cards: 조사 candidates의 source_row_id·원래 순서, 결과 links(name/href/url/hover), fields, raw_html/location. 원본 한손철퇴아이템 grid의 직접 자식 전체. 목록→상세는 exact_source_url_page_candidate이며 표현 연결은 미확정.
- detail_expressions: newItemPopup 전체, NormalPopup=base_expression, UniquePopup=related_unique, notablePopup=related_passive, 나머지 unclassified_related. record_id는 URL hash 접두부:popup:순번으로 로컬 ID다. 이름·탭 맥락·전체 원문·필드를 유지하며 페이지 Type를 자동 배정하지 않는다.
- fields: display_properties(분류·표시 수치), wear_requirements(원문 requirements), fixed_effects(implicitMod/explicitMod), granted_skills(원문 grantsSkill), unclassified_blocks. 원문 라벨·범위·단위·조건이 포함된 문자열/HTML로 보존하며 수치 계산 모델로 바꾸지 않는다. 미표기 배열은 requirements_state=not_recorded이며 0/불가가 아니다. 전체 popup/card text도 표시하여 미분류 문구를 숨기지 않는다.
- context_tables: 모든 table·행·cell·HTML·위치. 명시 Type 표, 상속 dotted key 표, mod/기타 표를 분리한다. `Req. level`의 점은 상속 key로 읽지 않는다. mod 표의 수치와 레벨은 착용 요구로 복사하지 않는다.
- metadata_evidence: Type 정확 문자열, 표/행/위치/탭 근거, level=page_candidate. repoe_candidates는 그 Metadata의 원시 객체(properties/requirements/drop_level 등 전부)와 pointer. unmatched는 남긴다. 페이지 내 탭 위치는 보존하지만 효과/게임 표현 동일성으로 승격하지 않는다.
- location: 원문 바이트를 UTF-8로 해독한 문자열의 character_start/end(끝 제외), CRLF 유지. 바이트 offset 아님.
- 검색: found/not_found, total/shown/omitted는 페이지 묶음 수. match_evidence에는 이름/정확 로컬ID/Metadata 근거를 둔다. 선택된 묶음의 필드·효과·관련 표현·상태는 잘라내지 않는다.

unresolved.json은 페이지 상태·Metadata 미대응과 전체 표현 귀속/계산 조건/버전 공백을 별도로 기록한다. 서로 같은44라는 카드/표현/Metadata 수를 일대일 대응으로 해석하지 않는다. 공식 게임 적용, baseline0.5 보충, 다른 장비 분류는 범위 밖이다.

## 표 경계 보완

rows.cells는 th/td 모두 포함한다. rows.cell_sources는 셀 tag·text·raw_html·attributes·location을 보존한다. 명시 종료 태그는 범위에 포함하며, 생략 종료는 다음 셀/행/표 종료 토큰 시작에서 끝난다. 행도 같은 원문 종료 규칙을 따른다. 좌표는 재직렬화 DOM이 아닌 원문 문자열 기준이다. 표 ID와 행 순번은 유지했다. 상세 검증은 DOM 행/셀과 원문 경계를 별도로 대조한다.
