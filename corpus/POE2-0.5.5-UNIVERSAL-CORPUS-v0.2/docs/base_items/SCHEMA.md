# Base Items 저장·읽기층 스키마

- `collections/poe2db_base_items/20260919/manifest.json`: 실제 요청 URL 단위 응답 기록. URL/최종URL/UTC/HTTP/바이트/SHA-256/local_path/origin/version_status. reused는 이전 원래 경로·시각·해시·manifest를 유지한다. html_observed는 제목이 있는 HTML이며 베이스 상세 완료 판정이 아니다. error_page/access_failed/request_failed/parsing_failed와 구분한다. 요청은 순차, 간격0.6초, 실패 재시도/접근 우회 없음. 기록된 후보는 재실행에서 재요청하지 않는다.
- candidates.json: 저장 Items 본문의 `아이템` 컨테이너 명시 링크 전체 registry 및 실제 목록 카드/URL. registry scope는 include/existing_domain/overview/scope_pending. disabled 원문 CSS는 별도 저장하며 현재 플레이 불가 확정이 아니다. 미수집 분류 count는 null, 0행으로 오해하지 않는다. 세부 방어구 페이지는 저장 ModsView 목록의 source_links를 함께 남긴다.
- 목록 카드는 row-cols-1 grid의 직접 자식 중 flex-grow-1 직계 whiteitem 이름 링크를 갖는 행이다. base_list_card는 아이템/BaseItem 탭, 그 밖의 Ref 탭은 related_reference_card. 두 종류를 원문과 함께 보존하며 기초 카드 수와 관련 카드 수를 분리한다. source_row_id는 목록 URL 해시+출처 순번이며 게임 ID가 아니다.
- `derived/base_items/20260919/index.json`: 이름/로컬ID/Metadata/분류/페이지 상태의 경량 색인. `pages/{URLhash}.json`: 페이지별 모든 출처 카드·표현·표·명시 Type·RePoE 후보. index.registry는 분류별 카드/URL/상태/재사용·신규·표현/미분류 집계를 제공한다. unresolved.json은 구조 실패·Metadata 미대응·미분류 목록과 공통 미확정 사유다.
- page.status=base_detail_observed는 NormalPopup 또는 RunicNormalPopup과 명시 Type Metadata 표를 확인한 경우다. structure_evidence에 실제 제목·개수를 저장한다. 없으면 structure_unconfirmed로 원문과 확보된 부분을 남긴다. URL이 같다고 출처 카드와 상세 표현의 동일성을 확정하지 않는다.
- detail_expressions: 모든 newItemPopup. NormalPopup·RunicNormalPopup/base_expression, UniquePopup/related_unique, CurrencyPopup/related_item, 기타/related_skill_or_passive. 원문 class·HTML도 함께 남겨 역할 해석의 근거를 읽을 수 있다. 표 Type는 page_candidate_only이며 탭 순서/이름 유사성으로 표현에 배정하지 않는다.
- fields: 표시 수치·wear_requirements·fixed_effects·granted_skills·unclassified_blocks. grantsSkill이 img인 경우 실제 문구/링크가 있는 부모 블록을 보존한다. 동일 원문은 고정 효과와 부여 스킬 영역에서 각각 해석 근거를 가질 수 있다. 조건·수치·단위·순서·빈 값 그대로, 의미 모델/자동 환산 없음.
- context_tables: identity_table/inheritance_parameters/modifier_or_other_context. th/td 모두 행 순서대로 cells와 cell_sources에 보존한다. 셀 원문·tag·위치 포함. 한손 철퇴 검토를 마친 종료 태그 생략 처리를 재사용한다. 원문 UTF-8 해독 문자열의 CRLF 유지 character_start/end(끝 제외), DOM 재직렬화 좌표 아님.
- metadata_evidence: Type 행의 실제 문자열·표ID·행·원문 위치·tab. RePoE exact key 문자열 후보만 원시 properties/requirements/drop_level 등 raw_value 전체와 pointer로 별도 저장한다. 미대응은 유지하며 이름으로 보완하지 않는다.
- Query: 이름 부분/대소문자 비구분, Metadata/로 시작하면 정확 명시 식별 근거, 로컬ID·URL 정확 검색. 결과 단위 URL 묶음, limit은 묶음 수만 제한. 카드/팝업/표 수는 게임 아이템 수가 아니다. JSON은 출처·상태를 완전 보존하며 Markdown도 선택된 결과의 필드를 자르지 않는다.

고정 커밋 패시브·baseline0.5와 혼합하지 않는다. 원문 존재와 게임 동작·버전 동일성 인증을 구분한다.

RunicNormalPopup은 실제 룬벼림·룬숙련 방어구에서 관측한 표시 구조다. 적용된 게임 계산식을 뜻하지 않는다. Ref 카드에만 연결된 CurrencyPopup+Type는 related_item_detail_observed로 베이스 확보 수와 분리한다.

생명력 플라스크9페이지는 NecropolisPopup 클래스였다. 본문 property의 생명력 플라스크 표기와 원래 LifeFlask 목록 출처를 함께 확인한 이 구조만 base_expression으로 읽는다. 해당 CSS 이름을 모든 아이템 종류에 일반화하지 않는다. source_notices는 default fst-italic 사용 안내/조건의 원문 블록이며 수치·고정 효과와 별도다.
