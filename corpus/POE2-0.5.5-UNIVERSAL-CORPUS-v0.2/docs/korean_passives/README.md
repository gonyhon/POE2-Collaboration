# 저장 한국어 패시브 기초 자료

상태: **AUDITED_PARTIAL · 한국어 기본 트리 자료 확보·최소 조회 단계 마감**. [사용자 전달 독립 판정과 증거 보존](REPORT.md#독립-검토-전달과-단계-마감).

PoE2DB 한국어 기본 트리 일괄 JSON을 2026-09-18에 별도로 저장했다. [확보 범위·출처·검증 보고](REPORT.md), [필드와 한계](SCHEMA.md).

## 바로 검색하기

프로젝트 루트에서 실행한다. `python.exe`는 사용 환경의 Python 실행 경로로 바꿀 수 있다. 이번 검증의 실제 실행 파일은 REPORT에 기록했다.

```powershell
python.exe -X utf8 -B scripts/search_corpus.py "화염 관통" --korean-passives
python.exe -X utf8 -B scripts/search_corpus.py "화염 저항 8%" --korean-passives --json
python.exe -X utf8 -B scripts/search_corpus.py "47753" --korean-passives --json
python.exe -X utf8 -B scripts/search_corpus.py "ko-tree:20260918:47753" --korean-passives
python.exe -X utf8 -B scripts/search_corpus.py "능력치" --korean-passives --limit 3
python.exe -X utf8 -B scripts/search_corpus.py "활" --korean-passives --passive-snapshot 20260918 --output korean-bow.md
```

이 옵션은 기존 `--character`와 분리된 최소 조회다. 공식 이름·ID·효과 검색은 기존 `--character`를 계속 사용한다. 한국어 페이지의 문구를 공식 영어 문장별 번역으로 확정하지 않는다. 분야·분류 필터, baseline, 공식 override 적용은 이 옵션에 연결하지 않는다.

이름·효과 원문/표시 문구·내부 id·skill·출처 행 ID·pointer를 대소문자 무시 부분 문자열로 검색한다. 정확 일치와 부분 일치의 근거를 결과에 표시한다. 기존 공식 정확 ID 검색 정책은 변경하지 않았다. `--limit`은 표시 제한이며 전체·표시·생략 수를 제공한다. 전체 행과 각 행의 전체 효과는 아래 JSON에서 읽을 수 있다.

## 파일로 읽기

- [일반 패시브 이름 색인](20260918/general.md): 4,483 출처 행. 사용 가능 노드 수가 아니다.
- [전직 자료 색인](20260918/ascendancy.md): 같은 원문에 포함된 669행을 보존.
- [root 색인](20260918/root.md): 기술적 레코드 1행.
- [전체 검색 자료 JSON](../../derived/korean_passives/20260918/records.json): 원문 node 전체, 이름·효과·식별 근거·출처.
- [미확보·빈 값·미대응 목록](../../derived/korean_passives/20260918/unresolved.json).
- [실제 효과 검색 Markdown](evidence/effect.md), [동일 검색 JSON](evidence/effect.json).

`화염 저항 8%` 검색은 서로 다른 두 행 47753과 31746을 반환한다. 둘 다 이름은 ‘화염 관통’이지만 내부 ID는 각각 `fire48`, `ignite_mitigation3`이다. 이름과 효과가 같아도 합치지 않는다. `능력치` 이름만 같은 297행도 유지한다. 효과 문구 부분 일치까지 포함한 `능력치` 검색 결과는 325행이며, 동명 행 297개와는 다른 집계다.

## 이후 패치 자료 추가

새 수집은 `collections/poe2db_korean_passives/<새 snapshot>/`에 저장한다. 새 트리의 실제 HTML→스크립트→JSON 요청 경로를 먼저 확인하고 아래 수집기에 전달한다. URL 버전 부분을 추측해 바꾸거나 이전 snapshot을 덮어쓰지 않는다.

```powershell
python.exe -X utf8 -B scripts/korean_passive_materials.py "https://poe2db.tw/data/passive-skill-tree/4.5/data_kr.json?5" --reason "한국어 트리 HTML lang와 공개 JS getUrl의 경로" --snapshot 20260918
python.exe -X utf8 -B scripts/korean_passive_reference.py --snapshot 20260918
python.exe -X utf8 -B scripts/verify_korean_passive_materials.py
```

첫 명령을 같은 snapshot에서 재실행하면 성공 원문을 재사용한다. 새 패치는 **새 snapshot 이름**을 사용한다. 정리 스크립트는 해당 수집분만 재생성한다. 검증 스크립트는 이번 20260918 자료의 집중 확인이며 이후 스키마 변경은 별도 검토한다.
