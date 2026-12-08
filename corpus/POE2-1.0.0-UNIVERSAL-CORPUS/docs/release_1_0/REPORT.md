# 1.0 공식 공지 변경층 보강 보고 — 2026-12-08

**구현·자체 검증 완료·독립 검토 대기. 전체 AUDITED_PARTIAL.** 기존 범용 코퍼스는 유지하고 1.0 근거가 있는 차이만 별도 층으로 정리했다. 이 결과는 출시 클라이언트 전체 자료나 게임 적용 인증이 아니다. 특정 직업/빌드에 한정하지 않는다.

## 요청·판정의 출처

휴로 채팅 `6afc7159-a03c-8191-a628-2bc5223a5039`에서 사용자 요청 `Sentinel_8074e91d5774819193b0cd27de0fb33f`를 전달했다. 원래 사용자 메시지를 이 작업에서 직접 열람한 것은 아니며, 작업 범위와 후속 “기존 것은 유지하고 변경·추가·삭제 정리” 지시는 인계 메시지로 제공됐다. 이번 결과는 로컬 구현·실행 및 저장 공식 응답 확인이다. 워크의 독립 검토 결과는 아직 이 보고에 포함되지 않는다.

작업 말미 휴로 변경 보고함에서 Work 댓글 `bf3fe8bc-1d11-5a96-9b50-1b098f783136`을 직접 읽었다. 이 댓글은 이전 오프라인 ZIP과 1.0 index-integration ZIP의 검사이며 Windows 최신 폴더를 읽지 않았다고 명시한다. 댓글이 연결한 보고서·증거 파일 본문은 이번에 읽지 않았다. 따라서 이번 로컬 보강판의 독립 통과로 사용하지 않는다. 이번 핵심 결과 댓글 `3307466b-ef96-5e51-9924-4b59b2729b44`는 별도로 1회 등록했고 [도구 확인 기록](../../research/release_1_0_followup/20261208/maincenter_report.json)을 남겼다. 휴로의 후속 수신·판정은 아직 확인하지 않았다.

## 시작 상태와 재현

직접 읽은 기존 JSON/SQLite는 공지1,738행+안내2건이었다. 한국어 요약45행, 자동 수치 후보493행이 있었으나 공지 본문을 로컬에서 읽거나 검색할 수 없었다. 1.0 원본 응답은 없었고 `raw/official`의 과거 패치 파일만으로는 이 공지의 근거를 재현할 수 없었다.

- 정확 ID `tactician:1`: 변경 전 JSON `total=0`, exit 0.
- 효과 문구 `Glory`: 변경 전 JSON `total=0`, exit 0.
- Tactician 이름: 해당 행을 찾지만 Markdown에는 “자동 색인, 세부 검토 필요”만 표시.
- Gemling 추가 Quality의 Ancestral Warrior Totem: 자동 metrics가 토템 생명력50%와 공격 속도6%를 같은 공격 속도 전후 후보로 담았다. 원문은 서로 다른 효과다.

[수정 전 실제 명령·출력](../../research/release_1_0_followup/20261208/before_queries/commands.json). 이전 JSON/DB/코드/문서14파일은 [before](../../research/release_1_0_followup/20261208/before)에 원본 그대로 보존했다. 과거 한국어 요약·metrics·상태·fingerprint도 각 행의 `legacy_index`에 변경 없이 남겼다. 0.5.5 자료나 기존 이름 대조표를 다시 작성하지 않았다.

## 공식 원문 확보

공식 [게시물683](https://pathofexile2.com/community/post/683)의 HTML은 앱 셸이었다. 실제 import/preload를 따라 공개 스크립트와 데이터 경로를 확인했고, 그 스크립트가 사용하는 [게시물 JSON GET](https://pathofexile2.com/internal-api/community/posts/683)을 저장했다. 계정·쿠키·접근 제한 우회를 사용하지 않았다. JS를 실행/eval해 내장 데이터를 취하지 않았다.

- 저장 응답7파일: 앱 HTML1, JS4, 콘텐츠 설정JSON1, 게시물JSON1. 모두 HTTP200. 이들은 게임 항목7개가 아니다.
- 게시물 원본: `research/release_1_0_followup/20261208/sources/d2252d10d0afb7ce.bin`.
- 수집 UTC `2026-12-08T04:29:06.760232+00:00` (한국 13:29:06).
- 원본446,569바이트, SHA-256 `2ae5498862f905e15ec86b90135bcc4bd6ac6e76c4eebe84eb7dc73f2c0d04cf`.
- 원문 title의 1.0.0 표기, locale `en_US`, createTime `2026-12-08T01:14:23+00:00`을 기록했다. 실제 게임 설치판을 검증하지 않았다.
- 최초 제한 환경의 DNS 실패 뒤 승인된 네트워크 실행에서 동일 공개 URL GET이 성공했다. 웹 열람 도구의 이 페이지 열기는 실패했고, 새 데이터 근거로 공개 미러를 사용하지 않았다. 경로·시각·최종 URL·해시는 [manifest](../../research/release_1_0_followup/20261208/sources/manifest.json)에 있다.

## 실제 보강 범위

| 단위 | 현재 수량·의미 |
|---|---|
| 공식 제목 | 66개. 모든 제목의 원문 객체·pointer 보존 |
| 공식 목록 출처 행 | 1,738개. 중첩 목록·12월8일 정정12개 포함. 게임 개체 수 아님 |
| 기존 안내 | 2건. 원문 문단 위치 연결 |
| 목록 밖 별도 맥락 | 15블록(14문단·1정정 spoiler). 빈 문단·이미지·소제목도 보존 |
| 새 JSON/SQLite 조회 행 | 1,740개. 기존 공지 행 ID·부모 관계 유지 |
| 명시 개명 문장의 제한적 구조화 | 39행. 같은 이름 반복1행 포함. 게임 내부 ID 통합 아님 |
| 이전 이름 대조 | 공지614행 → 643후보. 기존 CSV 그대로 연결; 동일 효과/판본 근거 아님 |
| 한국어 요약 | 47행. 이전45행을 보존하고 대표2행 추가·기존 정정1행 설명 보완. 전수 번역 아님 |
| 자동 수치 후보 | 이전493행의 원본을 legacy_index에 보존. 정상 수치 모델로 표시하지 않음 |
| 직접 표시한 원문 상충 | 3묶음. 아래 사례 참조 |

새 raw 응답은 전부 보존한다. 생성 JSON은 자기 문장, 부모 조건, 하위 문구, source pointer, 수집 시각·판본을 분리한다. 기존 게임 항목을 병합·삭제하거나 패치에 없는 수치를 바꾸지 않았다. 이름 변경은 출처 이름 관계로 추적하며 기존 ID는 유지한다. `removed_or_restricted` 필터는 기존 검색 분류 후보일 뿐 실제 아이템 삭제·사용 불가의 확정값이 아니다.

1.0 JSON·SQLite·CSV·기존 HTML을 보강했다. Python/Node CLI에 정확 공지ID/pointer, 원문 문구, 확보된 한국어 별칭, 기존 Metadata 이름 대응 후보 검색을 제공한다. 검색어 일치·필터 제외·잘못된 필터·자료 없음, 전체/표시/생략 수를 구분한다. 선택한 부모의 중첩 조건은 `--limit`으로 잘라내지 않는다. 기존 `--historical` 고급 조회와 기존 DB는 유지한다.

## 직접 확인한 차이·상충 사례

| 사례 | 저장 공지에서 확인한 내용 | 해석 한계 |
|---|---|---|
| Tactician / Whoever Pays Best | Glory 최대치의 두 배 저장 및 배너 제한 문구 제거 이유 | 전직 전체의 현재 효과 목록은 아님 |
| Gemling / Ancestral Warrior Totem | 추가 Quality,20 quality 부모 조건; 토템 생명력50% 증가 → 활성 토템당 공격 속도6% 증가 | 일반 Quality와 합치지 않음. 공격 속도50→6으로 계산하지 않음 |
| Artillery Ballista | 젬7–20레벨 볼트 피해29–52%, 이전24–40%; 생명력35% less | 레벨별 중간값을 계산하지 않음 |
| The Adorned | 부모와 Corrupted Magic/Rare Jewel 조건·별도 문구 보존 | 이전 아이템과 Divine 적용을 공지 범위 밖으로 일반화하지 않음 |
| Galvanic Shards / Shockburst Shards | 스킬 절은 전자→후자, 꾸미기 절은 반대 방향 | 서로 다른 맥락을 자동 병합하지 않고 공식 후속 확인 필요 |
| Shockburst Rounds / Galvanic Rounds | 역시 스킬·꾸미기 절의 방향이 반대 | 원문별로 보존 |
| The Dancing Mirage / Vow of Noama | 본문 부모는 The Dancing Mirage, 자식은 Vow of Noama로 개명. 정정문은 Vow→Vow 반복 | 정정문을 임의로 고치거나 과거 항목 연결을 확정하지 않음 |

원문 포인터와 전체 문장은 `source_issues` 및 실제 조회 JSON에 있다. 원문 제목 `attrs.id`가 null인 것을 확인하여 기존 생성 `#slug`가 실제 앵커라고 보장하지 않는다. 게시물 URL과 정확한 로컬 JSON pointer로 추적한다.

## 명령과 자체 확인

실제 Python: `C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe` (3.12.14). 모든 Python 명령은 `-X utf8 -B` 사용. Node는 `C:/Program Files/nodejs/node.exe` v24.16.0. Windows에서 실행했으며 Linux 결과로 확대하지 않는다.

| 실행 | 결과 |
|---|---|
| `…/python.exe -X utf8 -B scripts/build_release_reference.py` | exit0; 원문1,738행·기존안내2건, 부모 차이0 |
| `…/python.exe -X utf8 -B tests/test_release_reference.py` | exit0; 14검사 통과 |
| `…/python.exe -X utf8 -B research/release_1_0_followup/20261208/check_queries.py` | 최종 exit0; CLI47회 + HTML JS 문법검사1회, 총48명령 |
| `…/python.exe -X utf8 -B research/release_1_0_followup/20261208/check_preservation.py` | exit0; 사전 보호5파일 모두 동일, 저장 응답7파일 바이트/해시 일치 |

14검사는 원본을 별도 순회해 모든 listItem pointer·문장·부모 관계를 비교하고, 원문 객체/문단 보존, 기존 ID/legacy 값, JSON=SQLite, 재생성 동일성, 원문 효과 검색의 직접 기대 집합, 정확ID/pointer, 추가Quality 조건, 선택 부모의 자식 보존, 개명·상충, CSV 후보 범위, 필터/표시 상태, HTML 내장 데이터를 확인했다. 기대값을 생산 검색 결과로 만들지 않았다. 재생성은 메모리 결과와 현재 JSON의 실질 동일성 비교이며 SQLite 파일 바이트의 재현성을 보장하는 검사는 아니다.

실제 CLI는 Tactician·Glory·추가Quality·The Adorned·개명·보조젬·정정·한국어·Shadow·패시브·검색 상태를 Markdown/JSON으로 확인했다. 6개 질의는 Python/Node 반환 객체까지 일치했다. 기존 젬 Spark·Character Tactician·고유 Brynhand·Modifiers Strength1은 `--historical` 대표 JSON, Node 기존 Artillery Ballista는 기존 DB 경로를 확인했다. HTML은 내장 데이터와 실행 JS 문법/공유 검색 로직을 확인했으며 브라우저 시각·클릭 동작을 별도 인증하지 않았다.

최종 [명령·출력 manifest](../../research/release_1_0_followup/20261208/queries_134413/commands.json)와 [결과](../../research/release_1_0_followup/20261208/queries_134413/result.json)를 보존했다. 이전 두 검사 실행도 각각 `queries_134343`, `queries_134357`에 남겼다. 첫 실패는 검사 스크립트의 `utf8-sig` 인코딩 이름 오타, 두 번째는 대소문자 무시 검색 결과의 소문자 glory를 검사에서 대문자로만 찾은 오류다. 검사 코드 수정 후 최종 통과했으며 생산 조회 결함으로 기록하지 않는다. 개발 중 생성기의 안내2건에 historical_candidates 초기화가 빠진 KeyError도 발생했으며 원본/DB 쓰기 전 실패했다. 공통 초기화 후 정상 재생성 및 집중 검사를 마쳤다.

## 보존과 변경 위치

[사전 해시](../../research/release_1_0_followup/20261208/before_hashes.json) · [보존 대조](../../research/release_1_0_followup/20261208/preservation.json) · [최종 파일 manifest](../../research/release_1_0_followup/20261208/after_hashes.json).

사전 보호5파일은 원래0.5.5 폴더의 STATUS·search_corpus.py·운영DB, 1.0 폴더의 이전DB·INSTALL_1.0.0.json이다. 모두 SHA-256 동일했다. 추적한 변경 대상14파일의 수정 전 사본도 사전 해시와 일치한다. `scripts/search_corpus.py`, 원래 설치 manifest, 이름 대조 CSV는 변경하지 않았다. 기존 raw·derived·collections·다른 분야 코드는 쓰지 않았다. 기존 폴더 전체의 전후 해시/게임 내용을 재감사했다고 주장하지 않는다.

주요 변경: `scripts/release_lookup.py`, `scripts/search_release.cjs`, `scripts/release_query.cjs`(신규), `scripts/build_release_reference.py`(신규), `scripts/capture_release_source.py`(신규), `tests/test_release_reference.py`(신규), 1.0 JSON/DB/CSV/HTML, STATUS·README·SCHEMA·CURRENT_CORPUS·SOURCE_INDEX, 이 문서군과 별도 실행 증거. 원래 INSTALL 보호 기준을 덮어쓰지 않고 후속 manifest를 별도로 남겼다.

## 분야별 다음 공백

| 분야 | 지금 답할 수 있는 것 | 남겨 둔 공백 |
|---|---|---|
| 클래스·전직 | 공지에 적힌 추가·변경 효과와 기존 저장 원문을 별도 조회 | 출시 클라이언트 전체 전직 레코드·내부 ID·이미지 속 상세 미확보/미검증 |
| 스킬·보조젬 | 공지의 전후 문구·조건·개명 및 기존 snapshot 설명 | 1.0 전체 레벨별 수치·태그·Support 호환성·게임 동작 미검증 |
| 고유·Base Items·Augments·Modifiers | 공지에 기재된 변경·획득/적용 제한, 기존 ID 이름 후보·기존 원문 | 전체 1.0 export·내부 ID/변형/계산 조건 미확보/미검증 |
| 패시브 | 공지37행(기존 색인 분류)의 변경 문구, 기존 트리 별도 조회 | 새 전직 포함 1.0 전체 그래프 미검증. 이번에 새 트리 수집/적용하지 않음 |
| 기타 시스템·캠페인·엔드게임 | 저장 공식 공지의 목록·조건 검색 | 게임 내 전체 규칙 데이터·출시 후 핫픽스 별도 확인 필요 |
| 한국어·판본 | 확보 별칭·이전/보강47요약과 영문 원문 | 공식 한국어 전체 자료, 문장별 효과 동일성·게임 적용 인증 없음 |

이전 README에 기재된 공식 트리 저장소 blob 조사 결과는 과거 보고 내용으로만 보존한다. 이번에 그 저장소를 재조회하거나 1.0 전체 그래프라고 승인하지 않았다. 다음 작업은 이 변경층의 독립 검토와 공개된 실제 1.0 판본의 범위 확인이다. 이름 대응 후보를 일괄 확정하거나 공지 미언급 항목을 삭제하는 작업으로 확대하지 않는다.
