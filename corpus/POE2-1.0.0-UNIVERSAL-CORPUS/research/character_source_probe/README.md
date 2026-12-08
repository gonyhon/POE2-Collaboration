# Character System 대표 조사 자료

전체 상태: AUDITED_PARTIAL. 조회/전수 정규화/DB 통합 산출물이 아니다.

- [조사 보고서·필드별 근거·다음 최소 작업](REPORT.md)
- [수집 manifest](manifest.json): 원본 응답 위치·URL·시각·HTTP·SHA-256·버전 라벨 근거
- [기존 로컬 재고/DB 비교](local_inventory.json)
- [공식 export 집계·클래스 관계·간선 예외](official_analysis.json)
- [대표 HTML·209행 인덱스 재고·명시 ID/hash 대응](representative_evidence.json)
- [검증](validation.json) / [실제 명령](execution.json)

`sources/*.bin`은 요청 응답 바이트 원본이다. 공식 data.json은 manifest에서 URL의 commit SHA와 `/data.json`으로 찾는다. 파일 확장자가 bin이어도 JSON 응답을 변환한 것이 아니다. 원본은 SHA-256 및 Git blob SHA-1로 확인했다. 공식 export의 version label과 PoE2DB live의 version_unconfirmed는 분리한다.

기존 raw·DB·정규화/조회 산출물은 그대로다. 이 디렉터리의 전체 원문과 명시 근거를 다음 공통 Character System 정규화의 입력으로 사용할 수 있다. 전체 PoE2DB 전직 페이지/hover·이미지 자산은 수집하지 않았다.
