# 한손 철퇴 한국어 기초 자료 확보·최소 조회

2026-09-19 · **구현·자체 검증 완료·독립 검토 대기 · AUDITED_PARTIAL**

## 범위와 수집 결과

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
