# Base Items 한국어 기초 자료 확보·통합 조회

## 2026-09-19 독립 검토 반영 — 포함36분류 마감

**포함36분류의 기초 자료 확보·통합 조회 독립 검토 완료·이번 단계 마감. AUDITED_PARTIAL 유지.**

직접 읽은 독립 REVIEW·final_results·evidence_manifest의 출처는 ../independent_reviews/base_items_20260919_b1043388이다. 독립 보고는 필수 결함 없음, 원문4191표·40416행·82152셀 대조 및 CLI30회(정상29회 exit0, 없는 snapshot1회 의도된 exit1)를 기록한다. 아래 과거 자체 검증과 별도 출처다. 이번에는 검증기를 재실행하지 않았고 증거 manifest의 파일별 바이트·SHA-256만 대조했다. [열람·대조 기록](independent_review_read.json) · [독립 보고](../../../independent_reviews/base_items_20260919_b1043388/REVIEW.md).

독립 검사 최초81건은 검사기 상대 경로 해석 문제였고 후속 검사에서 해소됐다. 생산 결함으로 바꾸지 않는다. scope_pending14계통, 관련34블록 미해석, 표현별 Metadata 귀속·계산 조건·버전·게임 적용 한계는 그대로다. 없는 snapshot의 간결한 오류 안내와 Markdown 링크·좌표 안내는 선택적 개선이며 이번에 구현하지 않았다.

## 이전 기록 (당시 상태)

2026-09-19 · **구현·자체 검증 완료·독립 검토 대기 · AUDITED_PARTIAL**

## 범위와 분류

한손 철퇴는 사용자 제공 [독립 재검토](../../../independent_reviews/mace_table_fix_20260919_edc32fbc/REVIEW.md)의 보고·결과·manifest를 직접 읽고 manifest6파일의 바이트/SHA-256을 확인하여 마감했다. [확인 기록](mace_review_read.json). 증거는 기존 외부 프로젝트 경로에 그대로 두고 재복제하지 않았다. 과거 자체 PASS·표 결함·보완 기록은 mace_bases 문서에 보존했다. 이 판정을 이번 전체 확장의 독립 통과로 쓰지 않는다.

최신 저장 Items의 `아이템` 본문 링크를 기준으로 **63개 분류/안내 링크**를 대조했다. **포함36분류·기존 분야11링크·안내 묶음2링크·범위 판단 필요14링크**다. [분류별 원문·근거·카드/URL·처리 상태 색인](INDEX.md), [전체 후보와 원문 위치](../../collections/poe2db_base_items/20260919/candidates.json).

무기·방어구·장신구와 플라스크·호신부·주얼·유물·경로석·서판을 포함했다. 방어구는 기존 세부 class 목록을 합치지 않고 각각 출처를 유지한다. disabled로 표시된 분류도 저장 자료 자체를 버리지 않았으며 현재 사용 가능 판정으로 설명하지 않는다. RePoE5,496 Metadata는 장비 베이스 목표 수가 아니다.

범위 판단 필요: 중첩 화폐, 징조, 인큐베이터, Splinter, 기폭제, 지도 조각, 기타 지도 아이템, 새겨진 결전, 시련 주화, 최종 열쇠, 금고실 열쇠, 은신처, 은신처 장식물, 금고. 이들은 소비/입장/화폐/오브젝트 등 다른 단위와 기존 확보 중복 범위가 있어 이번 독립 상세 분야로 확정하지 않았다. 미집계는0이 아니다. 징조4개 등 다른 목록의 Ref로 관측한 일부는 관련 참조 자료로 확보했지만 해당 계통 전수 확보로 쓰지 않는다. 기존 젬·고유·Cultivated·Augment·Liquid Emotions·Essence는 기존 분야와 경계를 표시했으며 전수 완성을 새로 인증하지 않았다.

## 수량과 처리 결과

|집계 단위|결과|
|---|---:|
|포함 분류 / 목록 페이지|36 / 59|
|목록 재사용 / 신규|55 / 4|
|전체 출처 카드|1,780|
|기초 목록 카드 / Ref 관련 카드|1,747 / 33|
|서로 다른 상세 후보 URL|1,703|
|상세 재사용 / 신규|61 / 1,642|
|전체 응답 기록: 목록+상세|1,762|
|전체 재사용 / 신규 원본|116 / 1,646|
|베이스 본문·Type 확인 URL / 관련 아이템 본문 URL|1,695 / 8|
|상세 베이스 표현 / 관련 표현|1,754 / 53|
|서로 다른 명시 Metadata / RePoE 일치 후보|1,762 / 1,762|
|Metadata 미대응|0|
|접근 실패·오류 페이지·미처리·구조 미확인|0 / 0 / 0 / 0|

같은1,762라는 응답 수와 Metadata 수는 다른 집계다. URL/표현/카드/Metadata를 게임 베이스 수나 일대일 대응 증거로 사용하지 않는다. 분류별 URL 합계와 전체 서로 다른 URL 수도 분리한다.

[manifest](../../collections/poe2db_base_items/20260919/manifest.json)는 원래 시각/경로/해시를 유지한 재사용과 새 요청을 구분한다. 신규 시각은2026-09-19T03:06:33.215069+00:00–03:33:38.058726+00:00. 요청 간0.6초·순차·재시도/접근 우회 없음. 목록 재사용55개를 우선 사용하고 Jewels/Relics/Waystones/Tablet4목록만 새로 받았다. 첫 후보1,752카드/1,675URL에서 경로석·서판을 포함하면서1,780/1,703으로 증가했다. 후보의 원문 링크만 사용했으며 이름으로 URL을 만들지 않았다.

전체1,762응답은HTTP200이며 리디렉트0·동일 최종URL 중복0. 정상 제목의 HTML과 실제 상세 구조를 별도 판정했다. 전체104,754,604바이트의 파일별 바이트/SHA-256이 manifest와 일치했다. [원본 검산](evidence/acquisition.json). 재사용 원본은 복사하거나 시각을 갱신하지 않았다.

## 공통 구조와 실제 보완

한손 철퇴의 검토된 MaceDocument/표 추출 방식을 재사용했다. th/td/tr 생략 종료를 처리하고 원문 문자 좌표(CRLF 유지, 끝 제외)를 사용한다. 공용 원래 Document와 마감된 mace_bases 코드는 변경하지 않았다.

- RunicNormalPopup613표현: 룬벼림/룬숙련 방어구의 실제 다른 표시 클래스를 확인했다. NormalPopup과 함께 베이스 표시로 읽되 원문 클래스를 남기며 계산/적용을 인증하지 않는다. [개발 중 구조 확인 기록](evidence/runic_structure_before.json).
- NecropolisPopup9표현: 생명력 플라스크 목록의 LifeFlask 근거와 팝업의 생명력 플라스크 property를 함께 확인해 지원했다. [확인 전 상태](evidence/flask_structure_before.json). 회복량·시간·충전량은 표시 수치, 허리띠 장착/충전 안내는 source_notices다.
- grantsSkill은 img에 붙은 경우 실제 이름/링크가 있는 부모 블록을 보존했다. 상세323부여스킬 블록을 확보했으며 Gem Corpus에 이름으로 연결하지 않았다.
- 호신부 utilityMod의 면역/저항 효과와 implicitMod의 사용 조건을 분리했다. 기본 팝업 효과와 같은 이름의 GemPopup/buff 설명을 합치지 않았다.
- 목록 Ref 카드33개와 CurrencyPopup 관련 아이템8페이지를 별도로 유지했다. Bonded 등 상세 의미는 기존 Augment 분야와 구분한다.

모든 선택 결과의 카드·팝업·표·RePoE raw를 유지한다. Type는 **페이지 수준 후보**로만 연결하고 표현별 귀속을 추정하지 않는다. 표시 수치와 RePoE properties/requirements/drop_level, 상속 파라미터와 mod Req. level을 서로 덮어쓰지 않는다. 목재 곤봉 상속힘100/착용요구 미표기/RePoE힘0 구분을 기존 조회와 함께 유지했다.

원문 블록 중 별도 의미 분류 미지원은 **관련 표현34블록**(스킬/패시브17·관련 아이템17)이다. 본 베이스 표현의 Stats 직계 미분류 블록은0이다. 이 수는 전체 HTML의 의미 해석 완료 수가 아니다. 관련34블록도 원문·위치·미분류 상태로 JSON/Markdown에 제공한다. 조회 목적을 막는 확보 실패는 없으며 버전·계산 조건·표현 귀속은 여전히 미확정이다.

## 실제 조회·검증

[사용법](README.md) · [스키마](SCHEMA.md) · [정규화 색인](../../derived/base_items/20260919/index.json) · [미해결 목록](../../derived/base_items/20260919/unresolved.json).

```powershell
& "C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe" -X utf8 -B scripts/search_corpus.py "말라버린 마법봉" --base-items --json --limit 1
& "C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe" -X utf8 -B scripts/search_corpus.py "" --base-items --base-category Body_Armours --json --limit 1
& "C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe" -X utf8 -B scripts/search_corpus.py "해동 호신부" --base-items --limit 1
```

말라버린 마법봉은 카오스 화살 부여 문구/링크, 해동 호신부는 동결 면역 효과와 동결 시 사용 조건 및 별도 관련 팝업을 읽을 수 있다. 하위 생명력 플라스크는3초 동안50 회복, 충전60중10사용 표시와 허리띠 안내를 구분한다. 룬숙련 고통 곤봉6표현·성소 셉터4표현 등의 같은 URL 복수 표현도 제한으로 잘리지 않는다.

최종 생성 exit0, 독립 DOM 비교 코드 exit0: **59목록·1,780카드·1,703상세 후보**, 상세의 **4,191표·40,416행·82,152셀·1,807팝업** 대조. Family/Req. level 대상442표를 실제 DOM에서 확인하고 비교했으며0건 통과를 금지한다. 원문 바이트/해시·행/셀 원문 경계·Metadata·RePoE raw·부여스킬/안내·utility 효과를 확인했다. [세부 비교](evidence/dom.json).

실제 CLI **55회 모두 exit0·본문 확인**. 무기/방어구/장신구/플라스크/호신부/주얼/유물/경로석/서판, 복수 표현, 한국어·영문·Metadata·행ID, 정상/제외/잘못된 필터·자료 없음, 표시 제한을 포함한다. 기존 mace·baseline·Modifiers 대표3회도 포함된다. [명령과 출력](evidence/cli/commands.json), [마법봉 JSON](evidence/cli/Wands.json), [생명력 플라스크](evidence/cli/Life_Flasks.md), [호신부](evidence/cli/Charms.md), [복수 표현](evidence/cli/multiple.json).

개발 중 첫 목록 선택은 dropdown 메뉴를 가정해 exit1이었으며 실제 `아이템` 본문을 확인해 수정했다. 초기 DOM 문구 검사는 lxml.text_content가 블록 문구를 붙이고 표시용 plain이 줄바꿈을 추가하는 차이로 실패했다. [초기 결과](evidence/partial_dom_initial.json). 비교에서는 공백 차이를 제외하고 문구 순서를 검사하며, 원문 HTML·행/셀 경계는 별도로 정확히 대조한다. 데이터 원문을 변경해 통과시키지 않았다. 중간 구조 보완 전 결과도 evidence에 보존했다. 자체 검증을 독립 검토 통과로 표현하지 않는다.

## 변경과 보존

신규 코드: collect_base_items.py, base_items.py, verify_base_items.py, verify_base_items_cli.py. 기존 search_corpus.py에는 통합 --base-items/--base-category/--base-snapshot 분기만 추가했다. 기존 --mace-bases/--dataset bases/--modifiers 경로는 유지한다. 별도 collection/derived, 분류별 한국어 색인·스키마·보고·실행 증거를 생성했다. STATUS/SOURCE_INDEX와 한손 철퇴 마감 안내를 갱신했다.

직접 관련 기존 보호58파일 SHA-256 전후 동일. [기준](preservation_before.json), [확인](evidence/dom.json). 추가로 재사용116응답의 기존 경로·바이트/해시는 원래 manifest 기준과 대조했다. 원본·DB·기존 정규화·과거 독립 증거·기존 보호 기준은 변경하지 않았다. 새 분류별 승인/마감 절차 없이 공통 구조를 묶어 처리했으며 이번 확장 전체는 **구현·자체 검증 완료·독립 검토 대기**다.

한국어 베이스 수치 읽기 범위이며 전체 게임 아이템/화폐/모든 장비 버전의 전수 확보 선언이 아니다. scope_pending14계통, 관련34블록의 의미 해석, 표현 귀속·계산 조건·공식 영문/버전/게임 적용 인증은 남아 있다. 운영 DB 병합·기존 마감 분야 재감사·광범위한 손상 검사·전체 완료 기준 변경은 하지 않았다.
