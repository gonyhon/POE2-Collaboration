# Abyssal Lich 한국어 상세 별도 보강 collection

기존 저장 클래스 페이지에서 실제 PassiveSkills href로 확인한 미수집 URL만 수집했다. 기존 212페이지 snapshot은 보존한다. 원문 응답은 responses/, 요청·시각·상태·SHA-256은 manifest.json, 재개 실행 이력은 runs.json에 있다. 버전은 version_unconfirmed다.

재실행은 프로젝트 루트에서 `python.exe -X utf8 -B scripts/abyssal_supplement.py collect`를 사용한다. 처리한 응답은 해시 확인 후 재사용하며 정상 수집 재실행은 신규 요청이 없다. 실패 응답을 자동 우회/재요청하지 않는다. 1.2초 간격의 순차 요청, 요청당 최대 2회(접근 거부 재시도 없음), 공통 접근/요청 오류 3회 연속 시 중단한다.

`prepare`는 후보 재계산·독립 검토 증거 복사, `normalize`는 이 collection만 기존 스키마로 별도 정규화한다. [보고서](../../docs/abyssal_supplement/REPORT.md) · [스키마](../../docs/abyssal_supplement/SCHEMA.md). AUDITED_PARTIAL.
