# Jewels 기존 하위 자료 읽기층

## 2026-09-19 하위 pointer 보완 — 마감 보류

**보완·자체 검증 완료·pointer 조회 관련 독립 재검토 대기. AUDITED_PARTIAL 유지.**

독립 증거는 [REVIEW](../../../independent_reviews/jewel_reference_20260919_7c9a3493/REVIEW.md), 같은 폴더의 results.json·followup_results.json·child_pointer.json·child_pointer_markdown.md를 직접 읽었다. 독립 판정은 하위 객체 pointer 결함 발견이며, 기존 원문 보존·이름/ID/문구 정상 확인 범위와 구분한다. 독립 최초 줄바꿈 비교·Catalysts 규칙 경고가 후속 검사에서 해소된 이력도 원본 증거에 그대로 남겼다.

수정 전 실제 CLI 두 출력 모두 exit0이지만 /cluster/0/skills/0은 not_found였다. [수정 전 JSON](pointer_fix/before.json) · [Markdown](pointer_fix/before.md) · [명령](pointer_fix/before_commands.json). 검색이 문자열 잎만 순회해 중간 객체·배열·수치 위치가 빠졌다. 기존 자체 검사도 생산 search()와 같은 결과만 비교하여 잘못된 not_found를 PASS했다. 과거 PASS·출력은 삭제하거나 덮어쓰지 않았다.

수정은 /로 시작하는 입력을 원본 JSON에서 토큰별로 해석하고 실제 위치 존재를 확인한 뒤 읽기층 소유 pointer 토큰과 대조한다. 문자열 접두사 추정이나 제외된 regular_bases/unique_jewels 추가는 없다. 배열 인덱스의 선행0·음수·잘못된 escape·없는 위치는 not_found다. 이름/ID/일반 문구 정확·부분 검색은 기존대로다.

수정 후 /cluster/0/skills/0은 found, total1, owner=/cluster/0, Large Cluster Jewel 전체와 skills17개를 limit1에서도 유지한다. match_evidence의 input_pointer·source_pointer·owner_record_pointer와 source_json_pointer_exact 근거가 Markdown/JSON에 모두 보인다.

원본을 별도 순회한 기대 위치·값·소유 묶음으로 객체·배열·문자열·수치·없는 위치·범위 밖 및 기존 부모/이름/ID/정확·부분 우선순위를 확인했다. 생산 검색 함수를 기대값으로 호출하지 않았다. 21대표 검색×2출력=CLI42회 exit0 및 본문 비교 PASS. [실제 명령·기대값·출력](pointer_fix/20260919T070449012912Z/results.json). 기존 전수 ID 검증·다른 분야 검증은 재실행하지 않았다.

실제 실행:
    C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe -X utf8 -B scripts/verify_jewel_pointers.py
종료 코드0. 수정 전 재현 준비의 첫 inline 명령은 셸 인용 오류로 Python 구문 분석에서 exit1이었으며 프로젝트 파일 변경 전 실패했다. 임시 스크립트로 다시 실행해 수정 전 두 CLI 결과를 보존했다.

변경: scripts/jewel_reference.py, scripts/verify_jewel_reference.py(원문 기반 기대값 보완·새 실행 증거 경로), scripts/verify_jewel_pointers.py 및 관련 안내 문서. 기존 전체 검증기는 실행하지 않았다. 원본 재수집·정규화 재생성·DB 변경 없음. [전후 보호 비교](pointer_fix/preservation_result.json). 기존 원본·파생 JSON·scope 후보 JSON·독립 증거·이전 자체 증거 모두 동일. 후속표는 Splinter tag 부분 문자열과 Catalysts 정확 tag를 설명하고 단순 합산 금지만 추가했으며 후보 집합은 바꾸지 않았다.

남은 출처·버전·게임 적용 한계는 동일하다. 이번 자체 PASS는 독립 재검토 통과가 아니며 재검토를 pointer 동작과 수정 영향에 한정한다.

## 이전 구현·자체 검증 기록

2026-09-19 · **구현·자체 검증 완료·독립 검토 대기 · AUDITED_PARTIAL**

## 실제 공백과 중복 구분

|저장 영역|실제 단위|기존 제공 범위와 이번 처리|
|---|---:|---|
|regular_bases|9행|baseline bases에 동일 필드 투영9행. Base Items Jewels는9기초 카드·1관련 카드,10URL,9베이스 표현. 새 조회 복제 없음|
|unique_jewels|7행|baseline uniques에7개 전체 값이 동일. 기존 --uniques --baseline 재사용. Grand Spectrum3행도 유지|
|crafted_mods|377행|ID377개 모두 RePoE에 있으나 0.5 type/group/level/mods 원문은 기존 wrapper 조회에서 제공되지 않음. 별도 읽기층 제공|
|cluster|3묶음·skills55개|Large17/Medium21/Small17. 중첩 효과·enchant·범위·원문 필드 제공|
|timeless|3필드 객체1개|설명·source_files·node_count 원문 제공. 참조 파일명3개를 실제 노드 자료로 바꾸지 않음|

기존 DB 및 human_corpus/JEWELS.md의7행은 version/source를 포함한 wrapper이다. 기존 검색 코드는 entities.name/description/tags를 검색하고 하위 raw_json을 결과로 출력하지 않아 cluster·crafted 하위 효과를 실제로 읽을 수 없었다. 새 조회 단위는 **381개 원문 묶음**, 게임 주얼381종이 아니다. 기존 다른 분야를 재구현하지 않고 baseline 잔여 원문만 분리한다. 한국어 Modifiers 출처 행은 별도 version_unconfirmed이며 문장·이름으로 자동 연결하지 않았다.

원문 URL: https://raw.githubusercontent.com/spik3erickson/Gemling_Table/main/data/jewels.json · 수집2026-09-08T04:55:01.849505+00:00 · 103636바이트 · SHA-256 `5652c00e68d9f7003e3e115fe56f5aa0acd250d1754028b29360baf1cec2d259`. 원문0.5 선언이며 현재 PoE2 유효성·전체 출처 생성 과정은 인증하지 않는다.

## 검증 및 실제 실행

아래 실행은 모두 실제 설치 Python 및 `-X utf8 -B`를 사용했다.

```powershell
& 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -X utf8 -B scripts/jewel_reference.py --build
& 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -X utf8 -B scripts/verify_jewel_reference.py
```

두 명령 exit0. 원문에서 별도 구성한 pointer→값381개와 파생 전체를 대조하고381개 로컬 ID 검색을 확인했다. 중첩 값·순서·빈 값 보존 확인. 실제 CLI20회 exit0 및 본문 대조: 신규8검색×Markdown/JSON16회, 기존 Base Items Jewels·Unique baseline·Modifiers·baseline bases4회. [argv·종료 코드·출력 위치·집계](evidence/results.json). 생산 결과만으로 기대값을 만들지 않고 원문 보존을 먼저 검사했다. JSON/Markdown CLI 전달은 API 결과와 추가 대조했다.

대표: CraftedJewelAdditionalPrefixAllowed는 Suffix/group PrefixSuffixAllowed/level1/`+1 Prefix Modifier allowed`를 원문으로 반환한다. Large Cluster Jewel은 skills17개 전체와 각 stats/enchant를 반환한다. timeless는 node_count231 설명만 반환하고 노드를 생성하지 않는다. 없는 검색어는 not_found, limit1은 내부 효과를 생략하지 않는다.

보호1712파일의 작업 전후 SHA-256 일치: Jewels/기존 baseline·RePoE 입력·snapshot_manifest·DB 본체 및 Base Items 파생 전체. [기준](preservation_before.json)과 results.json 확인. 기존 보호 기준·원본·과거 증거는 덮어쓰지 않았다. 네트워크 요청·DB 쓰기·마감 분야 전체 감사 없음.

## 변경 및 남은 작업

신규 scripts/jewel_reference.py, scripts/verify_jewel_reference.py, derived/jewel_reference/index.json, 이 문서·색인·증거. 공용 scripts/search_corpus.py에 --jewel-baseline만 추가. STATUS·SOURCE_INDEX·Base Items 안내에는 별도 독립 마감을 반영했다. docs/base_items/independent_review_read.json은 기존 독립 manifest74파일 일치를 기록한다. 독립 검사 자체를 재실행하지 않았다.

[scope_pending14 분류별 후속 근거](../base_items/SCOPE_FOLLOWUP.md): 11계통은 저장 class/tag 후보 읽기층을 제안하고3계통은 범위 결정·확보 여부 확인이 필요하다. 한국어 상세 확보를 목표로 삼으면 신규 수집도 필요하며 현재 전체 충족으로 분류한 계통은 없다. 이번에 수집하지 않았다.

cluster의 현행 게임 포함 여부, timeless 참조 파일의 실제 하위 노드 자료, 0.5와 현재 버전 동일성, 한국어 문장별 대응·게임 적용·수치 해석은 미확정이다. 기존 raw 파일 목록에서 timeless의 source_files 이름에 해당하는 별도 원문 파일을 찾지 못했으며 다른 데이터로 복원하지 않았다. baseline 무기스킬394키 읽기층은 다음 대기 항목이다. 자체 PASS는 독립 검토 통과가 아니다.
