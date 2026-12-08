# 공식 Character System 공통 정규화 완료 보고

2026-09-17 · **AUDITED_PARTIAL**. 완료 범위는 고정 공식 원본의 공통 정규화다. 웹 요청·운영 DB 변경·기존 조회 연결·대체 적용은 하지 않았다.

## 입력과 독립 검토 보완

사용자가 전달한 최신 독립 검토의 클래스 수준 overridePairs 누락과 미해결 참조를 반영했다. 별도 최신 검토 파일은 로컬 검색에서 찾지 못했으며 전달된 구체 항목을 실제 원본에서 확인했다. 기존 조사 분석 JSON을 재생성하거나 PASS 값을 신뢰하는 방식으로 검증하지 않았다.

입력은 `research/character_source_probe/sources/cb2bea1941d74198815c.bin`이다. 저장 manifest와 고정 커밋 contents/commit API 응답의 바이트 해시를 확인하고 원본에서 직접 계산했다.

- SHA-256: `b52be9c4f17e4114064255ef1b8c58292e9db0e395d95af235a8d3fef0d44642`
- Git blob SHA-1: `04f67f6704c9076ddd4ae6ca67174224dfb72899`
- 5,140,821 bytes · commit `bd87e6512c92b868542eddfb1ba4ea8b6dc2da36`
- 공식 커밋 라벨: `commit_labeled_0.5.5`. PoE2DB 대표 자료는 `version_unconfirmed`, 기존 baseline은 `0.5`로 별도 유지한다.

## 원문에서 산출한 단위별 집계

|영역|출처 레코드 수|
|---|---:|
|classes|12|
|ascendancies|25|
|nodes|5,153(root 1 포함)|
|groups|1,623|
|edges|6,076|
|skillOverrides|80|
|jewelSlots|31|

nodes의 일반 노드는 4,483행, ascendancyId가 있는 전직 노드는 669행이며 root와 구분한다. 선언 전직 수나 게임에서 실제 사용할 수 있는 노드 수와 동일시하지 않는다. 관계는 **47,570개 원문 참조 발생 위치**다. 간선, out/in, 그룹 참조 등이 별도 관계이므로 고유 게임 연결 개수가 아니다.

overridePairs를 전체 구조에서 찾은 결과 컨테이너 33개: 비어 있지 않은 객체 4개, 빈 배열 29개. 총 **74쌍**이다.

|소유 위치|소유자|pair 수|
|---|---|---:|
|`/classes/1/overridePairs`|Witch|23|
|`/classes/8/overridePairs`|Huntress|18|
|`/classes/11/overridePairs`|Druid|20|
|`/classes/1/ascendancies/3/overridePairs`|Abyssal Lich|13|

원본 측은 72개가 nodes에서 해석되며 Druid의 **55194·19680**은 nodes/skillOverrides 모두에 없어 미해결이다. 대체 측 74개는 skillOverrides에서 해석된다. 현재 양쪽 영역의 복수 후보는 없지만 격리 입력으로 같은 key가 양쪽에 생기는 경우 multiple_candidates 상태를 검사했다.

미참조 skillOverrides **6개**는 `26297, 14927, 57022, 46793, 44242, 5375`다. 출처 레코드를 유지하며 사용 불가로 판정하지 않았다.

## 원본 예외와 검증 결과

- 미해결 참조 **219건**: 미선언 ascendancyId 참조 204행(12종 ID), jewelSlots 12건, Druid override 원본 측 2건, root group 1건.
- root→시작점의 in 비대칭 6건.
- `/edges/3440`의 35653→35653 self-loop 1건 및 해당 노드 edges의 인덱스 중복 1건.
- 미참조 대체 레코드 6건. 전체 예외 기록은 233개이며 수리나 삭제 없이 보존한다.

정규화에서 공식 JSON 전체를 재조립하여 필드·자료형·null·빈 배열·배열 순서·객체 순서를 대조했다. 별도 검증 로직이 원문에서 관계·예외 집합을 재산출한다. 재실행한 normalized.json, relations.json, unresolved.json, INDEX.md의 바이트가 모두 동일하다.

집중 테스트 **11개 PASS**: 정상 원본 예외, 노드 누락, 간선 누락, override 관계 누락, 잘못된 소유자/대상, 근거 없는 예외 추가, 예외 누락, grantedSkill 손상/빈 배열 타입 변경, 양쪽 식별 영역 복수 후보/미해석 최상위 보존, CLI 실패 출력과 종료 코드. 손상 입력은 거부하며 실제 CLI 격리 사례는 `FAIL`/exit 1이다. 정상 검증은 `PASS`/exit 0이다.

## 실제 실행

프로젝트 루트에서 다음 명령을 실행했다. Python 절대 경로와 전체 stdout/stderr는 [execution.json](execution.json)에 있다.

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/normalize_character.py
& $python -X utf8 -B scripts/validate_character.py
& $python -X utf8 -B scripts/test_character.py
& $python -X utf8 -B scripts/audit_character.py
```

정규화·검증·집중 테스트 및 감사는 exit 0. 감사는 임시 경로 정규화/검증과 바이트 동일성 검사도 수행한다. 결과는 [validation.json](validation.json)에 기록했다. 관련 없는 기존 전체 감사나 웹 수집은 반복하지 않았다.

기존 보호 기준 4,049개와 추가 보호 기준 220개를 그대로 읽고 전후 비교했으며 변경 0개다. 원본 조사 증거·manifest·기존 분석/검증 기록 23개도 별도 추가 보호 목록으로 검사하여 변경 0개다. 이 목록들은 포함 범위가 겹치므로 합산을 고유 파일 수로 제시하지 않는다. 기존 해시 기준을 덮어쓰지 않았다. 승인된 STATUS.md와 조사 REPORT.md 보완은 보호 원문 변경과 구분한다.

## 변경 파일과 후속 범위

- 신규 코드: `scripts/normalize_character.py`, `validate_character.py`, `test_character.py`, `audit_character.py`.
- 신규 산출물: `derived/character_system/`의 정규화·관계/역색인·미해결·개요.
- 신규 문서/검증: `docs/character_system/SCHEMA.md`, 본 보고서, execution/validation/source_preservation_before JSON.
- 기존 문서 변경: STATUS.md 및 `research/character_source_probe/REPORT.md` 보완 기록.

[스키마](SCHEMA.md) · [사람용 개요](../../derived/character_system/INDEX.md).

한국어 전수 수집·문장별 stat 대응·부여 스킬 Corpus 연결·기존 조회 연결·대체 레이어 적용·최단 경로/포인트 비용·게임 규칙 검증은 후속 작업이다. 이번 검증은 고정 원본 보존과 참조 해석의 정확성에 한정하며 원본 자체의 게임 동작을 인증하지 않는다. **AUDITED_PARTIAL 유지**.
