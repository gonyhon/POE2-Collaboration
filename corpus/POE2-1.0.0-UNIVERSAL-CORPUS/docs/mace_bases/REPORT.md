# 한손 철퇴 한국어 기초 자료 확보·최소 조회

## 2026-09-19 한손 철퇴 독립 재검토 완료

**독립 검토 완료·이번 범위 마감. AUDITED_PARTIAL 유지.** 사용자 제공 프로젝트 외부 증거 `../independent_reviews/mace_table_fix_20260919_edc32fbc`의 REVIEW.md·results.json·evidence_manifest.json을 직접 읽고 manifest6파일 바이트/SHA-256 일치를 확인했다. 원본 증거는 재복제하지 않았다. [독립 보고](../../../independent_reviews/mace_table_fix_20260919_edc32fbc/REVIEW.md) · [결과](../../../independent_reviews/mace_table_fix_20260919_edc32fbc/results.json) · [증거 manifest](../../../independent_reviews/mace_table_fix_20260919_edc32fbc/evidence_manifest.json). 독립 원문 DOM/좌표 검사118표·1,350행·2,700셀 및 대장장이 CLI JSON/Markdown exit0 보고를 근거로 표 결함 보완 범위를 마감한다. 과거 자체 검증·결함·보완 기록은 아래/기존 기록에 보존한다. 표현 귀속·계산 조건·버전/게임 적용 인증으로 확대하지 않는다.

## 이전 구현·결함·보완 기록 (마감 전 당시 상태 보존)

2026-09-19 · **보완·자체 검증 완료·관련 범위 독립 재검토 대기 · AUDITED_PARTIAL**

## 2026-09-19 독립 검토 표 경계 결함 보완

**보완·자체 검증 완료·관련 범위 독립 재검토 대기. 이번 범위 마감 보류·AUDITED_PARTIAL 유지.** 아래 최초 자체 검증 기록은 역사적 기록이며 독립 검토 통과가 아니다.

사용자 전달 독립 결함과 접근한 `C:/Users/gonyh/AppData/Local/Temp/mace_review_zv1h243n`의 results.json·commands.json·smith.json 및 관련 검사 코드/출력 전체27파일(2,277,080바이트)을 [독립 증거](table_fix/independent_review/)에 원본 그대로 복사했다. [원래 경로·파일별 SHA-256/바이트·복사 일치](table_fix/review_preservation.json). 폴더 내 관련 증거 전부를 보존했으며 검토 결과를 재구성하지 않았다. 수정 전 JSON·자체 CLI 증거·코드·문서도 [before](table_fix/before/)와 [파일 해시](table_fix/before_manifest.json)에 분리 보존했다. 기존 evidence/도 그대로 남겼다.

### 원인·수정 전후

기존 Document는 선택적으로 생략 가능한 th/td/tr 종료를 처리하지 않아 다음 셀·행을 현재 셀의 자식으로 붙였다. 대장장이 망치 `7e3ca63b04e3e155:table:1` rows[3]은 Req. level 뒤 Stats까지 포함했고 위치는28134–28482였다. [직접 재현](table_fix/reproduction_before.json). 한손 철퇴 전용 MaceDocument가 새 셀/행 시작과 표 종료에서 열린 셀/행을 실제 원문 토큰 시작점에 닫도록 수정했다. 공용 Document 및 다른 분야는 변경하지 않았다.

수정 후 cells는 `["Req. level", "1"]`, 위치는 **28134–28158**이며 다음 Stats 행은 별도다. 셀별 tag/raw_html/location도 추가해 th와 td를 모두 추적한다. UTF-8 해독 문자열의 끝 제외 character 좌표와 CRLF를 유지하며 DOM 재직렬화 위치를 원문 위치로 사용하지 않는다. 표/카드/팝업 ID, 목록/팝업 본문과 Metadata 근거는 전후 동일하다.

### 직접 비교와 검증 공백 보완

원문 DOM을 기대값으로 만든 전체118표·1,350행·2,700셀 비교 및 원문 토큰 경계 대조를 수행했다. 변경은 **19페이지·29표·157행**이며 저장 독립 table_issues의 (표ID,행) 집합과 정확히 같다. 나머지89표도 같은 비교를 통과했다. [행별 전후·위치·보존 결과](table_fix/comparison.json).

초기 검증은 표 전체를 DOM으로 다시 파싱해 비교했으므로 잘못 저장된 rows를 검증하지 못했다. 추가로 td만 읽어 th의 Family/Req. level을 놓쳐 대상 검사가0건이어도 통과했다. 이제 `./th|./td`로 **대상29표·실제 비교29표**를 기록하고 0건/불일치는 실패한다. 생산 추출 행을 기대값으로 쓰지 않고 lxml DOM의 행/셀과 별도 원문 태그 경계를 대조한다.

### 실행·출력·보존

Python 실행 경로: `C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`.

```powershell
python.exe -X utf8 -B scripts/mace_bases.py --build
python.exe -X utf8 -B scripts/verify_mace_bases.py
python.exe -X utf8 -B scripts/search_corpus.py "대장장이 망치" --mace-bases --limit 1 --json
python.exe -X utf8 -B scripts/search_corpus.py "대장장이 망치" --mace-bases --limit 1
```

생성 exit0, 최종 검증 exit0. 검증 내부 실제 CLI19회 모두 exit0·본문 확인. [정확 명령·종료 코드·표별 비교 수](table_fix/after/verification.json), [대장장이 JSON](table_fix/after/requirements.json), [Markdown](table_fix/after/requirements.md). Req. level / Stats 행이 각각1회 출력되는지 명시 검사했다. 목재 곤봉의 착용 요구 미표기·상속힘100·RePoE힘0, Metadata 페이지 후보, 복수 표현과 기존 baseline/Modifiers/Liquid 대표 조회를 확인했다. 수집기는 재실행하지 않았고 웹 요청도 없다.

기존 보존 기준을 유지하면서 이번 직접 관련 원본·collection·조사 증거·DB 등을 포함한71파일 전후 SHA-256 일치를 확인했다. [추가 전후 기준](table_fix/protected_before.json). 기존 preservation_before.json은 그대로다. 변경 파일은 scripts/mace_bases.py·verify_mace_bases.py, 새 파생 records.json의 표 행/셀 자료, 관련 문서와 새 보완 증거다. 나머지 재생성 파일은 동일하다. 전체 감사·다른 분류 수집·DB 병합은 하지 않았다.

남은 한계는 표현별 Metadata 귀속, 계산 조건, 버전/게임 적용 미인증이다. 이번 원문36페이지의 표 비교 통과를 모든 HTML 구조 지원이나 독립 재검토 통과로 확대하지 않는다.

## 최초 구현: 범위와 수집 결과

최신 STATUS/SOURCE_INDEX와 base_source_probe REPORT·manifest·evidence·candidates를 확인했다. 저장 목록의 한손철퇴아이템 grid 직접 자식 전체를 원문과 다시 대조한 결과 **44출처 카드·36서로 다른 상세 URL**로 후보와 일치했다. 목록/상세/Metadata 수를 게임 베이스 수나 동일성 증거로 삼지 않았다.

기존 research/collections의 manifest11개에서 정확 URL·HTTP200·파일 바이트/해시·베이스 구조를 확인했다. [재사용 검색 범위](../../collections/poe2db_mace_bases/20260919/reuse_inventory.json). 사용 가능한 한국어 목재 곤봉1페이지를 원래 경로·시각·해시 그대로 참조하고, 나머지35URL만 순차 신규 요청했다. 기존 영어 페이지는 다른 URL이므로 한국어 성공본으로 대체하지 않았다.

|집계 단위|결과|
|---|---:|
|목록 출처 카드|44|
|상세 URL 및 처리 기록|36|
|재사용 / 신규|1 / 35|
|HTTP200 및 베이스 본문·Type 표 확인|36|
|접근 실패·오류 페이지·미처리|0 / 0 / 0|
|리다이렉트 / 서로 다른 요청의 동일 최종 URL|0 / 0|
|상세 베이스 표현 NormalPopup|44|
|별도 관련 패시브 팝업|1|
|명시 Type 근거 행 / 서로 다른 Metadata 후보|44 / 44|
|RePoE 미대응 Metadata|0|
|Stats 직계 미분류 블록|0|

재사용 원본은 `research/base_source_probe/sources/f1455b7f08fca1b4.bin`, 원래 시각2026-09-19T02:00:04.434145+00:00 유지. 신규 요청 시각은 2026-09-19T02:16:12.587138+00:00–02:17:15.703915+00:00이다. 요청 간1.5초 지연·재시도 없음·제한 우회 없음. 신규35HTML은 collection/20260919/html에 저장했다. [manifest](../../collections/poe2db_mace_bases/20260919/manifest.json)는 요청/최종URL·UTC·HTTP·바이트·SHA-256·제목·NormalPopup/Type 표 관측을 포함한다. HTTP200만으로 상세 성공을 판정하지 않았다. 실패 레코드도 재실행에서 반복 요청하지 않는다.

## 표현·필드·식별 한계

목록44카드와 상세44베이스 표현을 순서·이름·수치로 일대일 배정하지 않았다. 모든36페이지에서 목록↔상세는 URL 수준, Type↔RePoE는 명시 Metadata 문자열의 **페이지 수준 후보**다. Metadata는44개 모두 One Hand Mace 레코드에 존재하지만 탭·표현 귀속을 확정하지 않는다. 표현44개의 metadata_attribution은 page_candidate_only로 보존한다. 미확정 때문에 카드/표현을 누락시키지 않는다.

- 룬숙련 고통 곤봉: 같은 URL 목록6카드·상세6표현 유지. 룬벼림 칼구르 대장망치도 목록4카드·상세4표현을 유지한다. 요청만 중복 제거한다.
- 모닝스타: 베이스와 동명인 notablePopup1개가 상세에 있다. 도리깨 관련 패시브 문구를 related_passive 영역으로 분리하고 한손 철퇴 베이스 효과에 넣지 않는다.
- 목재 곤봉: 팝업 착용 요구 미표기, RePoE requirements.strength=0, 상속 표 AttributeRequirements.strength_requirement=100을 각각 보존한다. 상속100을 착용 요구로 복사하거나 미표기를0으로 채우지 않는다.
- 대장장이 망치: 물리/화염 표시 범위, 레벨4/힘11, 숨은 고정 stat 문구를 그대로 보존한다. 자동 환산/번역·계산하지 않는다.

표시 수치·분류·요구사항·고정/부가효과·부여스킬 필드와 RePoE raw 객체, 별도 상속 표·mod 요구레벨 표를 분리했다. 이번 입력에서 명시 grantsSkill 필드는0개다. 원문 전체 text/HTML도 보존하므로 필드가 없다는 것이 게임 스킬 없음의 인증은 아니다. 품질·아이템레벨·계산 조건 미기재는 미확정이다. 일반/고유/관련 원문을 분리하며 baseline0.5 값으로 보충하지 않는다.

출처 읽기를 막는 수집 실패/미해석 차단 사항은 현재 없다. 표현 귀속·상속 파라미터/수치 의미·버전/게임 적용은 명시된 한계이며 독립 검토는 아직 미실시다.

## 실제 실행·집중 검증

Python: `C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`. 실행은 모두 -X utf8 -B.

```powershell
python.exe -X utf8 -B scripts/collect_mace_bases.py
python.exe -X utf8 -B scripts/mace_bases.py --build
python.exe -X utf8 -B scripts/verify_mace_bases.py
python.exe -X utf8 -B scripts/search_corpus.py "목재 곤봉" --mace-bases
python.exe -X utf8 -B scripts/search_corpus.py "룬숙련 고통 곤봉" --mace-bases --json --limit 1
```

수집 exit0, 최종 생성 exit0, 최종 집중 검증 exit0. 생산 HTMLParser와 다른 lxml DOM으로 전체44목록 카드/36본문의45팝업·모든 표를 원문과 대조했다. 원문 순서·HTML위치·표시/요구/효과 필드·Type 근거·RePoE raw 객체와 후보 URL 처리 범위를 확인했다. 성공본 재실행은 네트워크 호출을 금지한 검사에서 요청0회로 확인했다. 이는 성공/실패 레코드가 재요청되지 않는지 보는 직접 관련 확인이며 전체 Corpus 감사가 아니다.

실제 CLI는 이름·영문명·Metadata·출처 행ID·복수표현·요구/효과·관련패시브·자료 없음의 Markdown/JSON16회, 기존 baseline 베이스·Modifiers base관계·직접 인접 분기의 Liquid 조회3회로 **총19회 exit0·본문 확인**. [명령/종료 코드/결과](evidence/verification.json). `--limit 1`에서도 선택한 묶음의 모든 카드·표현·표를 JSON/Markdown에 유지하는지 확인했다.

개발 중 첫 생성은 Markdown 코드의 닫는 대괄호 누락으로 SyntaxError/exit1이었고 수정 후 생성했다. 후속 수동 확인에서 mod 표의 `Req. level`을 점이 있는 상속 key로 분류할 위험을 발견했다. 상속 key 형식을 좁히고 Family+Req. level 표의 별도 분류 검사를 추가한 뒤 새 산출물과 CLI19회를 재검증했다. 초기 자체 PASS와 최종 수정 후 PASS는 독립 검토를 뜻하지 않는다. 기존 원문/증거는 변경하지 않았다.

대표 결과: [목재 곤봉](evidence/name.md), [Metadata JSON](evidence/metadata.json), [복수 표현](evidence/multiple.json), [요구사항·효과](evidence/requirements.md), [관련 패시브 분리](evidence/related.json).

## 변경·보존

신규 코드: collect_mace_bases.py, mace_bases.py, verify_mace_bases.py. 공용 search_corpus.py에는 --mace-bases 명시 분기만 추가. 신규 collection snapshot·derived/mace_bases/20260919/records.json·unresolved.json·이 문서/스키마/색인/실행 증거. STATUS/SOURCE_INDEX에 이번 범위만 반영했다.

직접 관련 조사 원본/manifest/evidence/candidates·RePoE·baseline·DB 본체·기존 Liquid 코드 등 **19파일 SHA-256 전후 동일**. [기준](preservation_before.json), verification.json의 changed=[]. 기존 보호 기준·마감 기록·과거 증거는 덮어쓰지 않았다. DB 병합·다른 장비 분류 수집·계산식/게임 적용 인증·전체 완료 기준 변경은 수행하지 않았다. 전체 AUDITED_PARTIAL 유지.
