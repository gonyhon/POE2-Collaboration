# 공식 패시브 원문 1단계 연결 조회 보고

2026-09-18 · **독립 검토 완료·이번 범위 마감 · AUDITED_PARTIAL**. 아래 구현·자체 검증 기록은 보존하며, 전달된 독립 판정과 이번 증거 확인은 말미에 구분한다.

## 시작 기준과 구현 범위

STATUS, 공식 Character REPORT/SCHEMA, 패시브 후속 조사, 한국어 기초 자료 REPORT/SCHEMA와 실제 산출물·CLI를 읽었다. 한국어 기본 트리 확보·최소 조회 마감은 유지한다. 이전 `PASSIVE_FOLLOWUP.md`의 “stats 검색/한국어 기본 트리 없음”은 조사 당시 설명이며, 최신 STATUS와 코드에서는 이미 제공되는 기능이다. 이를 재구현하거나 마감 감사를 반복하지 않았다.

기존 `search_corpus.py --character`에 **`--character-neighbors`**를 추가했다. `/nodes/<key>` 또는 고정 commit의 정확한 record_id 한 개를 지정해 해당 원문의 out/in/edges 참조를 조회한다. 이름·내부 id·skill을 key로 자동 변환하지 않는다. 일반 이름 검색에서 pointer를 선택하는 흐름은 [사용법](README.md)에 기록했다.

공식 정규화의 source 메타데이터와 기존 예외를 재사용하고, 원문 바이트의 SHA-256을 확인한 뒤 고정 공식 JSON에서 지정 노드 및 1단계 관계를 읽는다. 전체 정규화는 재생성하지 않는다. nodes와 skillOverrides 공간을 합치지 않고, 후자는 인접 조회 selector로 거부한다. out/in의 반대편 항목이 없어도 덧붙이지 않는다. edge 인덱스의 원래 위치·중복과 전역 edge의 from/to를 분리한다.

한국어는 검토된 `derived/korean_passives/20260918/records.json`의 명시 식별 대응을 재사용한다. 이름·stats 원문·상태·source_row_id·대응 근거와 모든 후보를 별도 영역에 표시한다. 실제 대상의 공식 id/skill과 근거를 대조하며 이름만으로 연결하지 않는다. 원문 효과를 번역하거나 공식 stats의 빈자리에 채우지 않는다.

공식: `bd87e6512c92b868542eddfb1ba4ea8b6dc2da36`, **commit_labeled_0.5.5**. 한국어: snapshot `20260918`, **version_unconfirmed**. baseline **0.5**는 이번 경로에 사용하지 않는다. 양쪽 원문 URL·수집 시각·경로는 실제 JSON 및 Markdown에 표시된다.

## 대표 원문 대조

|지정 레코드|확인 결과|
|---|---|
|`/nodes/47753` Fire Penetration|대상 51868/64819 두 개, 원문 관계 발생 4회. 각각의 공식 이름·stats와 한국어 후보·근거를 별도 표시|
|`/nodes/35653` Grenade Damage|35653 자기 자신을 삭제하지 않음. out/in 각각 1회 및 `/edges/3440`을 가리키는 노드 edges 위치 2회, 총 self-loop 근거 4회 보존|
|`/nodes/root`|6대상의 out에 대응하는 in 부재를 비대칭으로 유지. root의 한국어 식별 후보 없음, 공식 stats 필드 부재. 별도 group=0 미해결 맥락도 보존|
|`/nodes/50459` RANGER|in이 비어 있어도 명시 edges[0]의 root→50459를 보존. 빈 공식 stats를 한국어/다른 자료로 보충하지 않음|

일반 대표의 한국어 후보는 ‘화염 관통’, ‘녹아내린 갑각’, ‘화염 피해 및 방어도’다. 예를 들어 녹아내린 갑각은 점화 상태라는 조건과 방어도 50% 증가/최대 화염 저항 +2%/화염 피해 50% 증가의 원문 배열을 유지한다. 문장별 영어 효과 대응을 인증하지 않는다.

기존 정규화 관계에서 out/in/edges/edge_from/edge_to의 미해결 참조는 관측되지 않았다. 원본의 미해결 root group은 **맥락 예외**로 표시하고 이웃으로 만들지 않았다. Druid override 원본 측 55194·19680과 jewelSlots 미해결은 이번 직접 인접 범위 밖이며 수정하거나 새 노드를 만들지 않는다. 원문에 없는 미해결 인접 관계를 실제 사례라고 보고하지 않는다.

## 실제 실행과 자체 검증

실행 파일: `C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`.

```powershell
python.exe -X utf8 -B scripts/search_corpus.py "/nodes/47753" --character --character-neighbors
python.exe -X utf8 -B scripts/search_corpus.py "/nodes/47753" --character --character-neighbors --json
python.exe -X utf8 -B scripts/search_corpus.py "/nodes/35653" --character --character-neighbors --json
python.exe -X utf8 -B scripts/search_corpus.py "/nodes/root" --character --character-neighbors --limit 1 --json
python.exe -X utf8 -B scripts/verify_character_neighbors.py
```

실행 시 위 Python 전체 경로와 `-X utf8 -B`를 사용했다. 검증 스크립트 **exit 0, 자체 확인 6항목 PASS**, 실제 CLI **17명령 모두 exit 0**. 실제 전체 명령·종료 코드·stdout 경로는 [verification.json](evidence/verification.json)에 기록했다. [일반 Markdown](evidence/general.md), [일반 JSON](evidence/general.json), [self-loop](evidence/self_loop.json), [root 표시 제한](evidence/limited.json)을 보존했다.

1. 생산 조회가 만든 기대값 대신 고정 원문을 별도로 순회하여 대표 4노드의 out/in 위치·값·edge 인덱스·끝점·대상을 계산하고 출력과 대조했다. 지정 및 대상 raw의 이름·stats도 원문과 대조했다.
2. self-loop·중복 edge 인덱스의 서로 다른 발생 위치, root 비대칭, 한국어 미대응과 빈 stats, group 미해결 맥락을 확인했다. root `--limit 1`에서도 전체 관계 및 관측 진단이 유지된다.
3. 정상 조회·예외 대표·잘못된 공간·없는 key의 실제 Markdown/JSON에서 상태·반환 대상·원문 위치를 검사했다. 잘못된 공간/없는 key의 정상적인 조회 응답도 exit 0을 유지했다.
4. 공용 CLI 변경 영향에 해당하는 기존 Character 이름/정확 pointer 검색과 한국어 효과 검색을 대표 JSON으로 확인했다. 무관한 분야 감사·전수 ID 검색은 실행하지 않았다.

이번 자료에서 복수 한국어 후보가 발생하는 대표는 없었다. 구현은 여러 후보 및 후보의 다른 공식 대응을 보존하지만, 존재하지 않는 복수 사례를 실제 검증 사례로 세지 않았다. 광범위한 합성 손상 검사를 추가하지 않았다.

## 변경·보존·한계

- 변경: `scripts/search_corpus.py`, `STATUS.md`, `docs/character_lookup/README.md`.
- 추가: `scripts/character_neighbors.py`, `scripts/verify_character_neighbors.py`, 이 문서 디렉터리의 README/SCHEMA/REPORT·실제 실행 결과·입력 보존 해시.
- 공식 원본/정규화·관계/예외, 한국어 원본/정리/manifest, 운영 DB, 기존 Character/한국어 조회 모듈 **10개 직접 관련 보호 파일의 SHA-256 변경 0개**. [작업 전](preservation_before.json), [작업 후](preservation_after.json). 이는 선택 입력 보존 검사이며 전체 Corpus 감사가 아니다. 기존 보호 기준과 과거 증거를 교체하지 않았다.
- 웹 요청·새 수집·정규화 재생성·운영 DB 수정 없음. 한국어 기초 자료 마감 기록도 보존한다.

완료 범위는 **공식 원문에 기록된 1단계 연결 대상의 이름·stats와 별도 한국어 후보 조회**다. 최단 경로·시작점 거리·포인트·게임 내 배분 가능성·override 적용은 구현하지 않았다. 원문 방향의 게임 의미, 한국어 문장별 공식 대응·버전 동일성·빈 값/미사용 표현의 의미는 여전히 미확정이다. 자체 검증을 독립 검토 통과로 표현하지 않으며 **AUDITED_PARTIAL**을 유지한다.

## 독립 검토 결과와 이번 범위 마감

2026-09-18 **사용자 전달 독립 검토 판정**: 현재 활용을 막는 결함 없음, 이번 범위 마감 가능. 대표 `/nodes/47753`, `/nodes/35653`, `/nodes/root`, `/nodes/50459`의 원문 관계·이름·stats·한국어 식별 대응 및 표시를 확인했고, 외부 독립 검사 exit 0 및 실제 CLI 19회 결과·본문 확인이 보고됐다. 이를 근거로 **독립 검토 완료·이번 범위 마감**을 기록한다.

원본 증거 경로 `C:/Users/gonyh/AppData/Local/Temp/neighbors_review_58dzjki1/`에 접근했다. 저장된 `results.json`, `commands.json`, `preservation.json`을 읽었다. CLI 명령 19개의 exit_code=0 기록과 대표 관계 결과를 확인했다. 외부 독립 검사 실행 및 본문 검사에 대한 판정은 사용자 전달 내용이며, 이번에 `review.py`나 기존 검증기를 다시 실행하지 않았다. 자체 17명령 검증과 독립 19명령 검토를 합산하거나 같은 실행으로 표현하지 않는다.

전체 **24파일**을 [별도 보존 디렉터리](independent_review/neighbors_review_58dzjki1/)에 그대로 복사했다. 원본과 보존본 파일 수 **24/24**, 총 바이트 **1,057,998/1,057,998**, 파일별 바이트·SHA-256 **모두 일치**. [보존 manifest](independent_review/preservation_manifest.json)에 원래 경로·사본 경로·각 파일의 바이트와 양쪽 해시·대조 결과를 기록했다. 이전 자체 검증 증거와 보호 기준은 덮어쓰지 않았다.

독립 증거 `preservation.json`에는 검토 전후 **5,335파일**, 추가·삭제·내용 변경 목록 모두 빈 배열로 기록돼 있다. 이는 **독립 검토 시점의 저장 보고**이며, 이번 문서 마감에서 5,335파일을 재감사한 결과가 아니다. 이번 직접 확인은 저장 증거 열람과 원본/사본 복사 일치 대조에 한정한다.

판정 범위는 대표 4노드 및 직접 관련 CLI다. 게임 배분 가능성·경로·포인트·override 적용·한국어 효과 동일성·버전 동일성을 인증하지 않는다. 전체 **AUDITED_PARTIAL 유지**. 이번 변경은 STATUS·관련 REPORT/README와 증거 보존뿐이며 구현 변경·추가 감사·수집·재생성·검증기 재실행은 하지 않았다.
