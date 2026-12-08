# 패시브 트리 현재 기능과 후속 범위 제안

2026-09-18 · **AUDITED_PARTIAL**. 기존 파일·스키마·조회 코드의 읽기 조사다. 구현 방향은 확정하지 않았다. 수집·웹 요청·정규화 재생성·조회 기능 변경·전체 감사 및 테스트 재실행은 하지 않았다.

## 현재 가능한 조회와 공백

공식 [스키마](SCHEMA.md)·[정규화 보고](REPORT.md)·[개요](../../derived/character_system/INDEX.md), [조회 사용법](../character_lookup/README.md)·[보고서](../character_lookup/REPORT.md), `character_lookup.py`, `normalize_character.py`, 한국어 상세 스키마와 저장 JSON을 읽었다. 옛 정규화 보고서/개요의 ‘조회 연결 후속’ 표현은 작성 당시 상태이며 현재 기능은 조회 코드·최신 사용법 기준이다. 개요의 `None`은 JSON null 표기이며 필드 부재나 실제 게임 이름이 아니다.

`--character`는 classes·ascendancies·nodes·skillOverrides를 색인한다. **일반 노드도 이미 이름·내부 ID·skill·객체 key·공식 pointer/record_id로 검색 가능**하다. 정확 일치 우선, 이후 부분 문자열 검색이다. 결과 `official.record.raw`에 stats 표시 문구, isNotable/isKeystone/isJewelSocket 등의 원문 플래그, group/orbit 및 out/in/edges가 있으면 그대로 포함한다. **효과 문구 stats는 검색 색인에 없고 종류 전용 필터도 없다.** 종류·효과의 원문 출력 가능과 효과 검색 가능은 구분한다. stats는 내부 stat ID가 아니다.

기존 명령 예시(이번 조사에서 재실행하지 않음):

```powershell
& $python -X utf8 -B scripts/search_corpus.py '/nodes/58058' --character --json
& $python -X utf8 -B scripts/search_corpus.py 'Bow Mastery' --character --character-kind passives
```

`--character-kind passives`는 일반 노드만을 뜻하지 않으며 전직·대체·일부 페이지 맥락도 포함한다. 클래스 필터는 명시 소속/시작점/override 소유 관계에 따르므로 해당 클래스가 실제 배분 가능한 모든 일반 노드를 찾는 필터가 아니다. 동일 이름을 합치지 않고 출처 레코드를 유지한다.

## 자료의 저장 상태와 현재 사용

아래 개수는 이번 저장 JSON 재고 읽기로 확인했다([inventory.json](passive_followup/inventory.json)). 원본 전수 검증을 다시 수행한 수치가 아니다.

|영역|저장 상태|현재 조회 사용 / 공백|
|---|---|---|
|nodes|5,153: root 1, ascendancyId 있는 669, 그 외 4,483|raw와 식별 검색 제공. 4,483은 구조상 분류이며 실제 배분 가능 수가 아님|
|groups|1,623, raw의 x/y·orbits·nodes|별도 저장·관계 해석됨. CLI 독립 그룹 조회/좌표 해설 없음|
|edges|6,076, from/to 및 배열 인덱스|방향·순서·중복 보존. 노드 raw에서 edge 인덱스를 볼 수 있으나 이웃을 해석한 전용 출력 없음|
|classStartIndex|원문 참조 12회|클래스 시작점 관계·필터에 사용. 12개 독립 시작 노드라는 뜻 아님(기존 조사에서 6노드가 두 클래스씩 참조)|
|jewelSlots|31개|별도 참조와 예외 저장. CLI 독립 목록/해석 없음|
|skillOverrides|80개|별도 공간에서 검색·raw 반환. nodes에 적용하지 않음|
|overridePairs|74쌍|클래스·전직 소유, original/replacement 후보·미해결 상태를 표시. 효과나 간선을 덮어쓰지 않음|

관계·역색인은 `derived/character_system/normalized.json` 및 `relations.json`에 이미 있다. CLI가 관계 전체를 탐색하는 것은 아니며 classStartIndex·ascendancyId·override 소유 등을 사용한다. groups/edges/jewelSlots를 일반 검색 레코드로 추가한 기능은 없다. raw 필드·null·배열 순서는 정규화에 보존된다.

## 한국어 대응 범위

공식은 `commit_labeled_0.5.5`, 한국어 PoE2DB는 `version_unconfirmed`, 예전 `raw/gemling_table/tree_notables.json`·`tree_keystones.json`은 baseline `0.5`다. baseline의 영어 이름/효과 선택 목록(기존 재고 982/33행)은 공식 노드 ID가 없고 현재 Character에 통합되지 않았다. 이름으로 0.5.5 대응을 만들 수 없다.

두 한국어 정규화 입력은 전직 상세 212페이지와 별도 보강 10페이지다. 저장 official_links 후보가 가리키는 서로 다른 공식 대상은 236개이며, 위 일반 분류 4,483개와 겹치는 것은 **11개**다. 이 11개는 보강의 Curse Area·Minion Duration·Energy Shield·Energy Shield if Consumed Power Charge 페이지에 있다. 이는 **식별 문자열 후보 교집합**이며 한국어 효과가 확정 연결된 일반 노드 11개라는 뜻은 아니다. 해당 페이지에는 복수 표현/팝업 귀속 공백이 있어 본 효과를 개별 노드에 배정하지 않는다. 나머지 **4,472개**는 이 두 입력의 명시 공식 후보에 없다는 뜻이며, 다른 페이지의 부가 팝업/본문에 언급조차 없다는 뜻은 아니다.

한국어 이름·효과는 연결 가능한 본 팝업과 추가 팝업/page_context가 분리된다. 일반 트리의 사람이 읽는 한국어 전수 색인·문장별 효과 대응은 없고, 임의 번역/이름 유사도 연결을 제공하지 않는다. 부가 팝업은 존재 자체와 공식 노드 연결이 별개다. 5개 공식 미대응과 6페이지 귀속 미확정을 보강 마감 후에도 유지한다.

## 다음 작은 범위 비교 — 제안, 확정 아님

|후보|기존 기능과 중복|최소 추가 작업 / 선행 공백|
|---|---|---|
|일반 패시브 조회 개선|ID·이름·raw는 이미 구현됨|일반/전직/root/대체 구분 필터, stats 검색과 종류 표시를 좁게 개선 가능. 일반 분류를 게임 사용 가능성으로 해석하지 않는 정의 필요|
|한국어 대응 보강|현재 일부 전직/공통 페이지 후보 재사용 가능|일반 노드 대표 출처·명시 ID 근거 및 표현 귀속부터 조사해야 함. 수집·정규화 규모와 버전 공백이 더 큼|
|원문 1단계 인접 관계 조회|raw 간선 배열은 이미 보이나 해석된 이웃 조회 없음|기존 --character 결과에 요청한 노드의 out/in/edge 인덱스→from/to→대상 raw/pointer를 별도 표시. 새 원문 불필요|

**권장 첫 후보는 원문 1단계 인접 관계 조회**다. 별도 조회 앱을 만들지 않고 기존 `--character`에 명시적 선택으로 덧붙이는 작은 범위가 적절해 보인다. 옵션명·출력 스키마·구현 여부는 다음 작업에서 결정한다. 우선 nodes 한 레코드의 저장 관계만 대상으로 하고 skillOverrides는 별도 미적용 레코드/관계로 유지하는 방안을 제안한다. 입력 ID의 복수 후보는 사용자가 구분할 수 있게 보존한다.

최소 작업은 기존 관계/역색인 재사용, 요청 노드·간선/끝점의 출처 참조 대조, 방향별 목록·중복 발생 위치·미해결 사유·전체/표시/생략 수·공식 커밋 표시다. 노드 raw의 out/in과 edges의 from/to를 조용히 합쳐 하나의 무방향 간선으로 만들지 않는다. 한국어는 이미 연결 가능한 자료만 별도 영역으로 제공한다. 다음 단계의 집중 검증 기준은 저장 관계와 결과의 1단계 대조, 끝점/인덱스 손상 탐지, 양방향 표현 차이, 중복/self-loop, 미해결 참조, 표시 제한 중 진단 유지 및 기존 정상 조회 회귀다. 이번에 이를 구현하거나 검사하지 않았다.

## 확인된 예외와 제안의 경계

기존 정규화 보고·예외 파일은 root group 미해결, root 시작 간선의 in 비대칭 6건, `/edges/3440`의 35653→35653 self-loop와 노드 edge 인덱스 중복, jewelSlots 미해결 12건, 미선언 ascendancyId 204참조/12종을 보존한다. 이런 원문 예외를 삭제하거나 가상 노드를 만들어 없애지 않는 것이 제안 정책이다. root는 기술적 원문 노드로 표시하고 실제 배분 시작점으로 확정하지 않는다. 전직의 소속은 ascendancyId와 중첩 선언을 구분하며 일반 트리와 게임 내 이동 가능하다고 합치지 않는다.

override는 Witch/Huntress/Druid 클래스와 Abyssal Lich 소유 관계다. Druid 원본 측 **55194·19680 미해결**과 미참조 skillOverrides 6개를 유지하며 임의 복구하지 않는다. 원문 인접 관계 조회에는 override 적용이 필요하지 않다. 반면 ‘선택한 클래스/전직에서 적용된 트리’, 효과/연결 대체 후 경로·포인트 비용 계산에는 대체 적용 범위·우선순위·간선/그룹 상속 규칙과 실제 게임 규칙의 추가 근거가 필요하다.

그래프에서 최단 경로를 계산하는 것과 게임에서 배분 가능한 경로를 판단하는 것은 다르다. 방향의 게임 의미, 실제 시작점·전직 전환/경계·포인트 종류/비용, 대체·특수 노드/주얼의 영향, 미해결 참조의 의미는 인증되지 않았다. 단순 그래프 경로도 이번 권장 첫 범위에 넣지 않는다. 게임 배분 검증은 별도 후속 설계와 근거 확보가 필요하다.

## 이번 변경과 확인 범위

STATUS.md·Abyssal 보강 REPORT.md에 사용자 전달 독립 판정과 직접 열람 범위를 구분해 마감을 기록하고 본 제안 문서·재고 JSON·증거 provenance를 추가했다. 독립 증거 36파일의 원본/사본 바이트·SHA-256 대조 PASS(exit 0). 읽기 재고 집계도 `python.exe -X utf8 -B -`로 실행해 exit 0이다. 코드·원문·collection·정규화·DB 및 과거 증거/해시 기준은 수정하지 않았다. 기존 테스트나 전체 감사는 재실행하지 않았으며 새 구현 검증 PASS를 주장하지 않는다.
