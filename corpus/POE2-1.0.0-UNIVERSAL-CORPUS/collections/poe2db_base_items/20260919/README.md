# Base Items 한국어 저장 snapshot

[조사/구현 보고](../../../docs/base_items/REPORT.md) · [분류별 색인](../../../docs/base_items/INDEX.md) · [조회 사용법](../../../docs/base_items/README.md)

manifest.json은 요청 URL별 실제 응답/원본/시각/해시를 보존한다. 재사용은 기존 local_path를 참조하며 원래 시각/해시를 유지한다. 새 응답은 html/이다. candidates.json은 저장 Items의 분류 범위와 목록 카드·상세 URL을 보존한다.

html_observed는 HTTP200 및 정상 제목의 HTML 관측이다. 상세 구조/표현/식별 확보 상태는 derived/base_items/20260919/index.json의 페이지별 status와 docs/base_items/REPORT.md를 읽는다. 수집된 파일 수를 베이스 표현 수·게임 베이스 수로 해석하지 않는다. 전수 범위는 후보 URL 집합에 한정한다. 화폐·입장권·오브젝트 등의 scope_pending을 전체 게임에서 없다는 뜻으로 쓰지 않는다.

AUDITED_PARTIAL · PoE2DB/RePoE version_unconfirmed · baseline0.5 별도. 게임 적용/표현 동일성/계산 조건 인증 없음.
