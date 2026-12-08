# Character System 기존 재고·공식 원본·대표 출처 조사

조사일 2026-09-17(KST). 전체 상태 **AUDITED_PARTIAL**. 이번 완료는 기존 자료 재고, 공식 0.5.5 원본 확보, PoE2DB 대표 구조 확인과 다음 정규화 제안이다. 전체 전직 상세 수집·조회 구현·운영 DB 병합은 하지 않았다.

## Modifiers 단계 마감

기존 구조화 자료 조회와 저장 한국어 페이지의 출처 행·관계 조회를 마감한다. **독립 검토에서 필수 결함 미발견**은 이번 사용자 전달 검토 결과로 기록한다. 이번 조사에서 새 독립 검토를 수행했다는 뜻은 아니다. 기존 [조회 보고서](../../docs/modifier_pages/REPORT.md)와 [사용법](../../docs/modifier_pages/LOOKUP.md)을 유지한다.

버전 인증·한국어 문장별 stat 대응·제작 확률·인게임 검증은 미완료다. 검색 일치 근거 표시는 선택적 개선으로 남겼으며 **구현하지 않았다**. Modifiers 코드/조회 산출물은 이번에 변경하지 않았다.

## 기존 로컬 자료 재고

STATUS, SCHEMA, SOURCE_AUDIT, AUDIT_20260908, snapshot manifest, 실제 raw/derived 목록과 SQLite 스키마, `sync_and_build.py` importer를 확인했다. DB는 `mode=ro`로 열었다. 별도 baseline 디렉터리에는 이 분야 자료가 없으며, 실제 기존 baseline은 `raw/gemling_table/`의 version `0.5` JSON이다.

`raw/repoe/item_classes.min.json`은 장비 item class 자료이며 캐릭터 기본 클래스로 세지 않았다.

|대상|기존 확보 자료|정확한 단위·공백|
|---|---|---|
|기본 클래스|raw HTML 메뉴/링크 및 DB aliases의 일부 표기|예: Warrior→워리어. 정식 클래스 레코드·시작점·속성 구조는 기존 로컬에 없음|
|클래스→전직|메뉴의 Ascendancy_class 링크 정도|관계를 담은 전용 raw/DB 테이블 없음. 링크 이름만으로 관계를 만들지 않음|
|전직 패시브|과거 209개를 재현할 기존 전용 원문 없음|이번에 받은 인덱스를 별도 live 시점으로 집계. 과거 수치의 당시 원본을 복원했다고 주장하지 않음|
|일반 패시브 일부|tree_notables.json, tree_keystones.json|영문 이름+효과 문자열. 노드 ID·좌표·간선·클래스 소속 없는 선택 목록|
|전체 일반 트리|SOURCE_AUDIT에서 tree_layout 언급|실제 기존 저장 파일 없음. 파일 존재와 과거 제공 언급을 구분|

기존 baseline과 DB를 원문 배열에서 다시 계산했다.

|입력|실제 행|서로 다른 이름|제공된 노드 ID|동일 전체 레코드 반복|전용 DB|범용 entities의 wrapper|
|---|---:|---:|---:|---:|---:|---:|
|`raw/gemling_table/tree_notables.json` `/notables`|982|982|0: 필드 없음|0|passive_notables 982|5|
|`raw/gemling_table/tree_keystones.json` `/keystones`|33|33|0: 필드 없음|0|passive_keystones 33|4|

전용 DB의 raw_json multiset은 각 원본 배열과 일치했다. 전용 테이블의 PK는 **name**이며 현 입력에는 중복 이름이 없지만, 이 설계를 새 공식 전체 트리의 노드 식별자로 재사용하면 안 된다. 범용 entities의 5/4행은 version/source/note/count/배열 wrapper를 읽은 잔존 행이다. `sync_and_build.py:361`의 generic importer가 `notables/keystones`를 인식 목록에 포함하지 않는 구조를 확인했다. 이번에 DB를 고치거나 재생성하지 않았다.

두 baseline은 version `0.5`, source `grindinggear/poe2-skilltree-export`를 **자체 주장**한다. 원본 공식 commit SHA는 담겨 있지 않다. 다운로드 URL은 Gemling_Table의 main 경로이며 수집 시각은 각각 `2026-09-08T04:55:04.028054+00:00`, `2026-09-08T04:55:04.300214+00:00`이다. 공식 0.5.5로 승격하지 않는다. 필드·wrapper 키·출처·DB 대조는 [local_inventory.json](local_inventory.json)에 있다.

## 공식 0.5.5 export 실재 확인

[GGG Data Exports 문서](https://www.pathofexile.com/developer/docs/data)가 직접 연결하는 [grindinggear/poe2-skilltree-export](https://github.com/grindinggear/poe2-skilltree-export)를 확인했다.

- **commit SHA:** `bd87e6512c92b868542eddfb1ba4ea8b6dc2da36`
- **공식 commit 메시지:** `0.5.5` — [고정 커밋](https://github.com/grindinggear/poe2-skilltree-export/commit/bd87e6512c92b868542eddfb1ba4ea8b6dc2da36)
- commit 시각: `2026-09-04T17:12:04Z`
- 파일: 해당 커밋의 **`data.json`**, `README.md`. 루트 listing의 `assets` 존재도 확인했으나 이미지 자산은 수집하지 않았다.
- [고정 data.json](https://raw.githubusercontent.com/grindinggear/poe2-skilltree-export/bd87e6512c92b868542eddfb1ba4ea8b6dc2da36/data.json), 로컬 원본: [sources/cb2bea1941d74198815c.bin](sources/cb2bea1941d74198815c.bin), **5,140,821 bytes**.
- SHA-256: `b52be9c4f17e4114064255ef1b8c58292e9db0e395d95af235a8d3fef0d44642`
- Git blob SHA-1: `04f67f6704c9076ddd4ae6ca67174224dfb72899`. 저장 바이트로 Git blob 해시를 계산해 고정 커밋 contents API의 값과 일치 확인.

**버전 근거는 공식 저장소의 커밋 라벨과 고정 SHA다.** data.json 내부에는 별도 version 필드가 없으며, 확인한 tags 목록에도 0.5.5 tag는 없었다. main이 최신이라는 이유로 판단하지 않았다. 저장 상태 `commit_labeled_0.5.5`는 공식 export의 버전 출처를 뜻하며 인게임 모든 규칙/효과 검증 완료는 아니다. 커밋 API, 목록 API, tags, README, 공식 안내 HTML도 원본 바이트로 보존했다.

## 공식 공통 원본의 실제 구성

|단위|재집계|주의|
|---|---:|---|
|classes 레코드|12|플레이 가능한 클래스 12개라는 확정 아님|
|classes 아래 ascendancies 레코드/서로 다른 id|25 / 25|이름 있음 23, name=null 2|
|classStartIndex를 가진 시작 노드|6|각각 2개 클래스 위치를 참조하여 12개를 설명|
|nodes 객체 항목|5,153|root 1 + 노드 본문 5,152|
|노드 본문의 서로 다른 skill 값|5,152|숫자 식별자. 객체 key는 문자열|
|non-null 내부 id 문자열|4,912|null id 240과 root의 id 부재를 구분|
|전직 소속 ascendancyId가 있는 nodes 행|669|내부 id 있는 429행 + id=null/빈 이름 240행|
|전직 노드의 서로 다른 비어 있지 않은 이름|336|빈 이름까지 세면 337. 이름으로 합치지 않음|
|그중 isNotable=true|208|208 내부 id·208 이름. 전체 전직 노드 수와 다름|
|root/전직 외 nodes 행|4,483|1,721 이름, 4,483 내부 id|
|skillOverrides|80|80 내부 id, 46 이름. nodes에 단순 추가하거나 덮어쓰지 않음|
|override 중 ascendancyId 명시 레코드|4|Witch3b 계통. 모든 대체 노드가 소속 필드를 갖는 것은 아님|
|groups / edges|1,623 / 6,076|모두 원문 위치로 추적 가능|
|nodes의 isNotable / isKeystone / isJewelSocket|1,192 / 33 / 19|명시 true 플래그 기준|
|jewelSlots 목록|31|19개는 노드 본문/플래그 있음, 12개는 nodes에 없음|

`ascendancyId` 철자가 실제 필드명이다. 669 전직 행 중 240개의 id는 null이고 name은 빈 문자열이다. 사용 가능 노드로 추정하지 않는다. nodes에는 클래스 메타데이터의 ascendancies 배열에 선언되지 않은 Duelist/Marauder/Shadow/Templar 계통 ID 12종도 있다. 반대로 Witch3b는 일반 nodes 소속이 아니라 대체 데이터로 확인된다. 이 범위 차이를 삭제/신규/손상으로 자동 판정하지 않는다.

동일 전체 레코드 반복은 조사한 nodes/overrides 각각 0이다. 일반 트리에서는 같은 이름이 여러 노드에 반복되며 문자열 ID가 없거나 이름이 같아도 출처 key/skill을 유지해야 한다. 자세한 빈 이름·중복 이름 집계는 [official_analysis.json](official_analysis.json)의 counts에 구분했다.

### 제공 필드와 한계

|필드/관계|실제 근거|확인 범위·미확정|
|---|---|---|
|기본 클래스|`/classes/i/name`, base_str/dex/int|별도 class id 필드 없음. 배열 위치는 로컬 참조 위치이며 임의 게임 ID로 만들지 않음|
|클래스 시작점|`/nodes/k/classStartIndex` 배열|명시 참조가 classes 위치를 지정. 이름 유사도 대응이 아님|
|클래스→전직|`/classes/i/ascendancies/j/id`|중첩 관계와 명시 문자열 ID. null 이름/빈 배열 유지|
|전직 노드 소속|`/nodes/k/ascendancyId`|메타데이터 선언 여부 별도 검사. 미선언 ID를 다른 클래스에 억지 연결하지 않음|
|내부 ID/노드 키|`id`, `skill`, 객체 key|각각 구분. id=null도 skill/key로 원문 추적|
|효과|`stats` 문자열 배열|영어 표시 문구·키워드 마크업. 숫자형 stat 값/내부 stat ID 배열 아님|
|좌표·그룹|group/orbit/orbitIndex/x/y, groups의 x/y/orbits/nodes|직접 좌표 제공. 렌더 좌표로 표현 가능하나 배분 규칙은 별개|
|간선|edges의 from/to 및 일부 orbit/orbitX/orbitY|저장 방향과 곡선 렌더 맥락. 방향을 일방통행 배분 조건으로 단정하지 않음|
|분류|isNotable/isKeystone/isJewelSocket/isMastery|플래그와 목록을 별도 유지. 없는 플래그를 다른 목록으로 보충하지 않음|
|추가 조건|unlockConstraint, multipleChoiceParent, isMultipleChoiceOption, hideConnection 등|원문 유지 대상. 완전한 배분 가능성 엔진은 미구현|
|부여 스킬|grantedSkill 53행, 그 안 properties/gemTabs/설명/요구사항|구조화 아이템/젬 표시 자료 확보. 대표의 typeLine/skillName은 이름이며 안정적 ActiveSkillsCode 아님. gemSkill은 이미지 URL|
|내부 stat 식별자|선택 원본의 nodes에 별도 stat ID 필드 없음|`[Slam]` 등 문구 마크업을 RePoE stat ID로 바꾸지 않음|

### 간선 의미와 보존할 예외

6,076개 edge의 양 끝은 모두 nodes에 있다. 모든 edge.from→to는 from 노드의 out에서 확인되고, 양 끝의 edges 배열도 해당 인덱스를 포함한다. 따라서 from/to의 **저장 방향**은 확인된다. 서로 다른 노드 간 역방향 중복 pair는 없으며 게임상의 일방통행 규칙은 여기서 확인되지 않았다.

- root→클래스 시작점 6간선은 대상 in에 root가 없다. root 합성 구조의 예외로 기록한다.
- `/edges/3440`은 `35653→35653` self-loop. `/nodes/35653/edges`에도 3440이 두 번 나온다. 임의 제거하지 않는다.
- root의 group=0은 groups에 없는 합성 참조다.
- jewelSlots의 12개 숫자 참조는 nodes에 없다. 해당 노드를 생성하거나 “장착 불가”로 변환하지 않는다.

이상 항목은 [official_analysis.json](official_analysis.json)의 실제 참조 목록에 있다. 공식 안내/README에는 게임상 경로 탐색의 전체 규칙이나 해당 예외의 설명이 없어 후속 확인으로 남긴다.

## PoE2DB 대표 조사와 209개 재집계

저장한 PoE2DB 페이지는 **7개**뿐이다: Character_class, Warrior, Ascendancy_class, Titan(kr/us), Colossal_Capacity(kr/us). 전직 상세 전체나 CDN hover를 수집하지 않았다. 모두 **version_unconfirmed**다.

신규 Ascendancy_class 원문에서 전직 패시브 영역의 직접 자식 카드가 **209행**, 각 카드 제목 링크 209개, 서로 다른 페이지 URL 209개, hover URL 209개, 한국어 제목 208종이다. 명시 내부 ID/PassiveSkillsHash 표는 목록에 없어 **게임 노드 ID 개수는 이 목록만으로 확인 불가**다. URL/cache hash를 게임 ID라고 세지 않는다.

효과 본문에 다른 패시브 링크 3개가 추가로 있어 PassiveSkills 링크를 무차별 세면 212개가 된다. 제목과 본문 링크를 구분해 209행을 재현했다. `키타바의 각인` 두 행은 `Kitavan_Imprint`와 `Kitavan_Engraving`으로 페이지/hover가 다르므로 두 출처 행 그대로 남겼다. 이름으로 병합하지 않았다.

공식 nodes의 전직 Notable 208과 live 인덱스 209는 범위·시점·대체 표현 포함 정책이 다르다. 차이 1을 신규/삭제/패치 변경으로 판정하지 않았다. 209는 전체 공식 전직 노드 수가 아니다. [행별 위치·제목·관계 원문](representative_evidence.json)에 카드 HTML과 문자 offset을 남겼다.

### 클래스 → 전직 → 패시브 대표 관계

공식 원문에서 다음 경로를 직접 확인했다.

1. `/classes/6/name = Warrior`. `/nodes/47175/classStartIndex = [0,6]`이 이를 참조한다.
2. `/classes/6/ascendancies/0/id = Warrior1`, name=Titan.
3. `/nodes/32534`: id=`AscendancyWarrior1Start`, ascendancyId=`Warrior1`, isAscendancyStart=true. 47175의 out에 32534가 있다.
4. 32534→19424→60634가 각 out/in 및 edges에 있다.
5. `/nodes/60634`: id=`AscendancyWarrior1Notable6`, name=`Colossal Capacity`, ascendancyId=`Warrior1`, isNotable=true. stats에 소지품 슬롯 20개를 추가하는 상자 효과의 영어 문구가 있다.

PoE2DB Titan의 kr/us 상세 표는 **ID=AscendancyWarrior1Start, PassiveSkillsHash=32534**를 명시한다. Colossal_Capacity의 kr/us 표는 **ID=AscendancyWarrior1Notable6, PassiveSkillsHash=60634**를 명시한다. 두 근거가 공식 원문과 동시에 일치하여 **명시 ID+숫자 hash 일치 후보**로 기록했다. 한국어 제목은 타이탄/엄청난 역량이고, 후자의 한국어 효과는 슬롯 20개를 갖는 상자에 관한 표현이다. 영어 페이지의 대표 효과 문구도 공식 stats와 직접 대조 가능하다. 그러나 이 사실을 전체 버전/효과 동일성 인증으로 확대하지 않는다.

PoE2DB의 Warrior 클래스 페이지는 한국어 표기와 서술 자료를 제공하지만 본 조사에서 공식 class id를 직접 확인할 수 없었다. URL/이름 대응은 **페이지 후보**로 유지한다. Ascendancy_class 카드의 캐릭터/전직 링크는 사이트 기재 관계이며 공식 class 배열 순번으로 한국어 행을 연결하지 않는다. 언어 전환 링크는 페이지 대응 근거이고 각 패시브 대응은 별도 ID+hash로 확인했다.

두 번째 구조 사례는 `/classes/1/ascendancies/3`: id=`Witch3b`, name=`Abyssal Lich`, overridePairs 13개다. 예를 들어 23352→390은 `/skillOverrides/390`의 id=`AscendancyAltWitch1Notable1`, name=`Rupture the Flesh`를 가리킨다. 13개 대체 레코드 중 ascendancyId를 직접 갖는 항목은 4개이므로 “Abyssal Lich 노드 4개”로 축약하면 안 된다. 일반 nodes에 덮어쓰기 전에 소유 class/ascendancy와 대체 전후 참조를 별도 보존해야 한다. 이 계통의 PoE2DB 상세는 이번에 수집하지 않았다.

부여 스킬 대표 `/nodes/22541`은 Warrior3 소속 Heat of the Forge이며 grantedSkill에 Fire Spell on Hit 표시 자료·여러 gemTabs와 조건이 있다. 이름만으로 기존 젬 Corpus에 확정 연결하지 않았다.

## 다음 정규화의 최소 범위

**전직과 일반 패시브가 동일 공식 data.json 안에 있으므로 원본 수집·공통 그래프 스키마는 한 번만 구축하는 방안이 적절하다.**

1. 고정 SHA의 이 원본만 사용해 classes, ascendancies, nodes, groups, edges, skillOverrides, jewelSlots를 별도 레코드로 나눈다. 원문 JSON pointer·모든 필드·순서·자료형·null·빈 배열을 유지한다. 그래프와 공식 영어 효과를 먼저 제공할 수 있다.
2. 노드는 `(source commit, nodes 또는 skillOverrides, 원문 key)`로 식별하고 skill/id/name을 분리한다. classStartIndex와 ascendancyId는 명시 참조로 연결하되 미선언 전직 ID/빈 이름/합성 root를 보존한다. nodes를 전직/일반 뷰로 구분하되 중복 원본 저장·별도 파서를 만들 필요 없다.
3. overridePairs를 원본·대체 레코드·소유 클래스/전직의 관계로 보존한다. 대체 레이어 적용/인게임 배분 계산은 후속 범위로 둔다.
4. 검증은 공통 원본 재조립, skill/key/ID 구분, class/전직 참조, 좌표/그룹, 간선 인덱스, root 예외·self-loop·jewelSlots 미해결 참조를 포함한다. 예외를 삭제해 검사를 통과시키지 않는다.
5. 이번 kr/us 대표를 별도 번역 후보 레이어로 유지한다. 한국어 확장을 하려면 209개 목록의 URL 후보를 제목 영역에서 생성하고, 이후 승인된 상세 수집에서 ID+PassiveSkillsHash를 확보한다. 이름·순번만 맞는 경우 확정 연결하지 않는다. 기존 0.5 baseline은 별도 자료로 보존한다.

이 최소 정규화에는 **추가 전수 웹 수집이나 운영 DB 변경이 필요 없다**. 반면 한국어 전수 대응·부여 스킬 내부 ID·내부 stat ID 연결·제작/전투/배분 규칙 검증은 별도 출처와 후속 확인이 필요하다.

## 실행·보존·남은 공백

신규 응답 **14건 모두 HTTP 200**. 공식 API/README/data 6건 + 공식 안내 1건 + PoE2DB 대표 7건이다. 수집 UTC 범위는 `2026-09-16T22:51:30.654679+00:00`~`2026-09-16T22:53:48.726319+00:00`. [manifest](manifest.json)에 요청/최종 URL, 시각, 상태, byte 수, SHA-256, 버전 근거 분류를 보존했다. HTTP 성공과 의미/버전 확인을 구분한다. 이번 실행의 접근 실패는 없으며 미수집 범위를 성공으로 세지 않는다.

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/analyze_character_sources.py
& $python -X utf8 -B scripts/verify_character_probe.py
```

실제 두 명령 **종료 코드 0**. [실행 기록](execution.json)·[검증 결과](validation.json): 저장 응답 전부 해시/바이트 검증, commit/blob 검증, 원문 위치·대표 ID/hash 연결, baseline/전용 DB 일치, 보호 파일 비교 PASS. 원본 수집은 `character_source_probe.fetch()`를 지정 URL에만 호출했으며 같은 URL 재실행은 기존 시각/해시를 보존한다. 재현용 CLI는 `scripts/character_source_probe.py URL --kind SOURCE_KIND --version VERSION_STATUS`이며 전체 URL은 manifest에 있다.

기존 보호 자료 **4,049파일**, 추가로 이전 조회 문서/산출물·CLI·manifest **220파일**의 해시 변경은 각각 0개다. 이전 보호 기준도 그대로 보존했다. 새 조사 경로와 조사 스크립트만 추가하고 STATUS의 단계 기록만 갱신했다. 검색 일치 근거 표시 등 선택 개선은 구현하지 않았다.

남은 공백은 전체 한국어 전직 상세·일반 트리 한국어 대응, 공식 class 안정 ID, 내부 stat ID, 부여 스킬의 안정 내부 ID, 대체 레이어/간선의 인게임 배분 의미, 미선언/빈 노드의 사용 가능 여부, jewelSlots 12개 누락 참조다. 공식 버전 라벨의 확보와 게임 동작 검증을 구분한다. **AUDITED_PARTIAL 유지**.

## 2026-09-17 독립 검토 보완: 클래스 overridePairs와 미해결 참조

초기 조사는 Abyssal Lich 전직의 13쌍을 대표로 설명했지만 클래스 수준 overridePairs와 전체 참조 검사를 빠뜨렸다. 사용자 전달 독립 검토를 반영하여 고정 원본 전체를 다시 순회했다. Witch 23쌍(`/classes/1/overridePairs`), Huntress 18쌍(`/classes/8/overridePairs`), Druid 20쌍(`/classes/11/overridePairs`), Abyssal Lich 13쌍(`/classes/1/ascendancies/3/overridePairs`), 총 74쌍이다. 비어 있지 않은 소유 범위는 이 4개이며 빈 배열도 별도 보존한다.

Druid 원본 측 55194·19680은 nodes와 skillOverrides 모두에서 해석되지 않는다. 대체 측 74개는 skillOverrides에 있으며, overridePairs에서 참조되지 않는 6개 레코드(26297, 14927, 57022, 46793, 44242, 5375)도 유지한다. 원본 참조 부재나 미참조는 사용 불가를 의미하지 않는다. 현재 자료에 복수 영역 후보는 없으나 정규화는 양쪽에 존재할 때 임의 선택하지 않는다.

기존 official_analysis.json·원본·manifest·과거 검증 기록은 변경하지 않았다. 추가 결과는 [공통 정규화 보고](../../docs/character_system/REPORT.md)와 별도 derived/character_system에 있다. SHA-256/Git blob 직접 재계산, 원문 전체 재조립, 관계·예외 독립 재산출 및 손상 거부 테스트를 수행했다. **AUDITED_PARTIAL 유지**.
