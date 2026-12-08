# PoE2 1.0.0 — 기존 코퍼스 보존 + 공식 공지 변경층

**2026-12-08 구현·자체 검증 완료·독립 검토 대기. 전체 AUDITED_PARTIAL 유지.**

기존 0.5.5 폴더 및 기존 Fact의 항목·식별자·원문·검증 이력은 유지한다. 1.0 근거가 있는 변경·추가·삭제/제한·개명은 별도 공지 변경층으로 읽는다. 공지 미언급을 현행 동일 확인으로 판정하지 않는다. 새로운 게임 ID를 생성하거나 이전 값을 1.0 빈칸에 복사하지 않는다.

공식 게시물의 저장 JSON에서 **66제목·1,738목록 행(정정12 포함)**을 다시 계산했다. 기존 안내2건 및 목록 밖15블록도 보존했다. JSON·SQLite·HTML·CLI에 원문과 pointer·수집 시각·부모 조건을 추가했다. 기존 공지 행 ID/부모 관계와 이름 대조표643후보(공지614행)는 유지한다. 후보는 ID·효과·판본 동일성의 확정 연결이 아니다.

- [사용법·대표 실제 명령](docs/release_1_0/README.md)
- [보고·직접 확인 범위·미검증 공백](docs/release_1_0/REPORT.md)
- [변경층 스키마](docs/release_1_0/SCHEMA.md)
- [실제 실행48회 기록](research/release_1_0_followup/20261208/queries_134413/commands.json)
- [기존 공지 색인 원본과 안내 사본](research/release_1_0_followup/20261208/before)

`scripts/search_corpus.py` 기본은 공지 검색이며 `--historical`로 기존 고급 조회를 사용한다. `node scripts/search_release.cjs`와 `1.0.0 변경 목록.html`도 같은 원문을 읽는다. 원본은 공식 공지의 판본 표기(`official_notice_labeled_1.0.0`)이며 출시 클라이언트·게임 동작의 검증이 아니다.

미확보/미검증: 1.0 클라이언트 전체 레코드·내부 ID, 새 전직 포함 전체 트리, 전체 젬 태그/호환성/레벨 수치, 전체 고유·속성·베이스 데이터, 한국어 전수 번역 및 출시 후 핫픽스. 공지에 직접 기재된 일부 값은 원문으로 읽을 수 있다. 기존 `commit_labeled_0.5.5`, PoE2DB `version_unconfirmed`, baseline `0.5`는 혼합하지 않는다.

---

## 이전 1.0 설치 및 0.5.5 이력 (보존)

# 1.0.0 — 공식 공지 색인 / 출시 데이터 검증 대기

공식 목록 1,738줄 + 안내 2건. 로컬 0.5.5 자료와 별도 버전으로 검색합니다. 자세한 범위와 보류 항목은 README_1.0.0.md를 참고하세요.

---

## 아래는 0.5.5 역사 기록

# STATUS — PoE2 0.5.5 Universal Corpus v0.2

## 2026-09-19 Jewels pointer 최소 보완

**보완·자체 검증 완료·pointer 조회 관련 독립 재검토 대기. 마감 보류·AUDITED_PARTIAL 유지.** 하위 객체 pointer의 not_found 결함을 원본 토큰 순회로 수정했다. 독립 원본 기대값으로 대표21검색의 JSON/Markdown CLI42회 exit0·본문 확인. 전수 ID·다른 분야 감사·재수집·재정규화 없음. 기존 증거·정상 확인 범위 보존. [수정 전후·독립 증거 출처·실행 기록](docs/jewel_reference/REPORT.md). 아래는 과거 상태 기록이다.


## 2026-09-19 Jewels 잔여 읽기층

**구현·자체 검증 완료·독립 검토 대기 · AUDITED_PARTIAL.** --jewel-baseline으로 baseline0.5 cluster3묶음(중첩55효과)·crafted_mods377행·timeless1설명 객체, 총381묶음의 원문을 조회한다. 기존 베이스9행·고유7행은 기존 경로를 재사용한다. ID381건·CLI20회 자체 확인, 보호1712파일 변경 없음. [보고](docs/jewel_reference/REPORT.md) · [사용법](docs/jewel_reference/README.md) · [14계통 후속 구분](docs/base_items/SCOPE_FOLLOWUP.md). 한국어 대응·현행 게임 포함·버전 인증은 미확정이며 무기스킬394키는 대기다.


## 2026-09-19 독립 검토 반영 — 포함36분류 마감

**포함36분류의 기초 자료 확보·통합 조회 독립 검토 완료·이번 단계 마감. AUDITED_PARTIAL 유지.**

직접 읽은 독립 REVIEW·final_results·evidence_manifest의 출처는 ../independent_reviews/base_items_20260919_b1043388이다. 독립 보고는 필수 결함 없음, 원문4191표·40416행·82152셀 대조 및 CLI30회(정상29회 exit0, 없는 snapshot1회 의도된 exit1)를 기록한다. 아래 과거 자체 검증과 별도 출처다. 이번에는 검증기를 재실행하지 않았고 증거 manifest의 파일별 바이트·SHA-256만 대조했다. [열람·대조 기록](docs/base_items/independent_review_read.json) · [독립 보고](../independent_reviews/base_items_20260919_b1043388/REVIEW.md).

독립 검사 최초81건은 검사기 상대 경로 해석 문제였고 후속 검사에서 해소됐다. 생산 결함으로 바꾸지 않는다. scope_pending14계통, 관련34블록 미해석, 표현별 Metadata 귀속·계산 조건·버전·게임 적용 한계는 그대로다. 없는 snapshot의 간결한 오류 안내와 Markdown 링크·좌표 안내는 선택적 개선이며 이번에 구현하지 않았다.

## 이전 기록 (당시 상태)

## 2026-09-19 Base Items 한국어 통합 조회 확장

- **구현·자체 검증 완료·독립 검토 대기. AUDITED_PARTIAL 유지.** 포함36분류의 기초1,747카드+관련33카드, 상세1,703URL(베이스본문1,695/관련아이템8), 베이스1,754표현·관련53표현. 명시Metadata1,762페이지 후보이며 게임 베이스 총수가 아니다.
- 목록59(재사용55/신규4), 상세1,703(재사용61/신규1,642). 실패·미처리0. [분류별 확보·범위](docs/base_items/INDEX.md) · [보고](docs/base_items/REPORT.md) · [통합 조회 사용법](docs/base_items/README.md). --base-items 이름/Metadata/행ID 및 --base-category 제공, 기존 mace/baseline/Modifiers 유지.
- 전체 표4,191·행40,416·셀82,152 대조, CLI55회 exit0/본문 확인, 보호58파일 동일. 본 베이스 Stats 미분류0, 관련 원문34블록 의미 분류 미지원은 원문과 상태 유지. 범위 판단 필요14링크는 미집계이며0개/전수완료가 아니다.
- 한손 철퇴는 아래 독립 재검토 근거로 마감했지만 이번 확장에는 그 독립 판정을 확대하지 않는다. 표현 귀속·계산 조건·버전/게임 적용·전체 완료 기준은 기존대로 유지한다.

## 2026-09-19 한손 철퇴 독립 재검토 완료

**독립 검토 완료·이번 범위 마감. AUDITED_PARTIAL 유지.** 사용자 제공 프로젝트 외부 증거 `../independent_reviews/mace_table_fix_20260919_edc32fbc`의 REVIEW.md·results.json·evidence_manifest.json을 직접 읽고 manifest6파일 바이트/SHA-256 일치를 확인했다. 원본 증거는 재복제하지 않았다. [독립 보고](../independent_reviews/mace_table_fix_20260919_edc32fbc/REVIEW.md) · [결과](../independent_reviews/mace_table_fix_20260919_edc32fbc/results.json) · [증거 manifest](../independent_reviews/mace_table_fix_20260919_edc32fbc/evidence_manifest.json). 독립 원문 DOM/좌표 검사118표·1,350행·2,700셀 및 대장장이 CLI JSON/Markdown exit0 보고를 근거로 표 결함 보완 범위를 마감한다. 과거 자체 검증·결함·보완 기록은 아래/기존 기록에 보존한다. 표현 귀속·계산 조건·버전/게임 적용 인증으로 확대하지 않는다.

**상태: AUDITED_PARTIAL**

## 2026-09-19 한손 철퇴 독립 검토 결함 보완

- **보완·자체 검증 완료·관련 범위 독립 재검토 대기. 이번 범위 마감 보류·AUDITED_PARTIAL 유지.** 독립 검토에서 th/td/tr 생략 종료 경계 결함 발견. 원본 증거27파일·2,277,080바이트 복사/해시 일치, 수정 전 산출물·자체 검증 기록 보존.
- 실제19페이지·29표·157행 보완. 전체36페이지118표·1,350행·2,700셀 및 원문 위치 대조, Family/Req. level 대상29표/비교29표, CLI19회 exit0·본문 확인. 직접 관련 보호71파일 해시 동일. 수집기 재실행·웹 요청 없음.
- [원인·초기 검증 공백·수정 전후·독립 증거](docs/mace_bases/REPORT.md). 자체 검증을 독립 재검토 통과로 표현하지 않는다. 아래 최초 구현 기록은 보존한다.

## 2026-09-19 한손 철퇴 한국어 기초 자료 확보·최소 조회

- **구현·자체 검증 완료·독립 검토 대기. AUDITED_PARTIAL 유지.** 목록44출처 카드/36상세URL 대조, 기존1재사용·신규35확보·실패0. 상세 베이스44표현 및 관련패시브1개를 분리했다. [사용법](docs/mace_bases/README.md) · [수집/집계/검증 보고](docs/mace_bases/REPORT.md).
- --mace-bases는 이름·정확 Metadata·출처ID를 조회한다. 페이지 묶음 내 카드/표현/표는 제한으로 자르지 않는다. Type44 Metadata는 페이지 수준 후보이며 표현별 귀속·목록/상세 동일성을 확정하지 않았다. 목재 곤봉 상속힘100/착용요구 미표기/RePoE힘0을 분리한다.
- 원문 전체 직접 관련 대조·실제CLI19회 exit0/본문 확인·보호19파일 동일. 계산 조건·버전/게임 적용·표현 귀속은 미확정. DB병합·다른 분류 수집·전체 감사·전체 완료 기준 변경 없음.

## 2026-09-19 Base Items 한국어 확보 경로 대표 조사

- **대표 조사 완료·다음 범위 제안, AUDITED_PARTIAL 유지.** [제공 필드·대표 근거·후보 목록](research/base_source_probe/REPORT.md). RePoE5,496은 장비 외 레코드 포함이며 장비 총수/목표로 쓰지 않는다. 기존 영문 베이스8페이지와 한국어 class HTML을 재사용할 수 있다.
- 실제 header가 참조한 한국어 자동완성 JSON은403으로 오류 원문 보존, 우회 없음. 전체 한국어 상세 일괄 JSON은 이번 범위에서 확보하지 못했다. 새 HTML6·JS3은200, JSON요청1은403; 한국어 무기/갑옷/목걸이 상세3개에서 Type Metadata 근거 확인. 수치/버전 동일성 인증 아님.
- 첫 실행 제안은 한손 철퇴44출처 카드/36URL의 별도 snapshot 수집·필드 정리·최소 이름/ID 조회. 복수 표현은 보존한다. 이번에는 조사 기록/원본/manifest/후보만 생성했으며 구현·DB/기존 정규화 변경·마감 감사 재실행은 하지 않았다.

## 2026-09-19 저장 한국어 목걸이 주입 레시피 마감

- **독립 검토 완료·이번 범위 마감.** 사용자 전달 독립 판정: 원본892카드의 순서·재료·결과·본문·위치 및 효과1,621블록/추가 property4개 보존, 전 카드 display_index의 DOM 순서 일치, 동명/동일URL 분리·출처/한계 표시 유지. 외부 검사 exit0·실제 CLI18회 결과/본문 확인이 보고됐다. 아래 자체16회 실행 기록과 구분한다.
- 접근한 독립 증거23파일·3,016,706바이트를 원본 그대로 별도 보존하고 원본/사본 파일 수·바이트·파일별 SHA-256 모두 일치 확인. [판정 출처·보존 manifest](docs/liquid_recipes/REPORT.md#독립-검토-결과와-이번-범위-마감). 검토 전후5,451파일 변경 없음은 독립 보고와 저장 기록이며 이번 추가 감사 결과가 아니다.
- 개발 중 검사 오류 및 생산 display_index 수정 이력은 보존했다. 공식 노드·재료 Metadata 연결, 카드 밖 상세, 게임 적용·버전 동일성은 미완료다. **AUDITED_PARTIAL 및 기존 전체 완료 기준 유지.** 이번에는 문서·증거 보존만 수행했으며 구현/생성/검증 재실행은 하지 않았다.

## 2026-09-19 저장 한국어 목걸이 주입 레시피 정리·최소 조회

- **구현·자체 검증 완료·독립 검토 대기. AUDITED_PARTIAL 유지.** 저장 한국어 Liquid Emotions의 Passives875+Only Passives17, 총892카드를 별도 정리하고 `--liquid-recipes` 이름·결과 URL·출처 행 ID 조회를 제공한다. [사용법](docs/liquid_recipes/README.md) · [집계·실행 보고](docs/liquid_recipes/REPORT.md).
- 원문 카드·재료 순서/중복·효과/추가 속성 보존. 동명21묶음·동일 결과URL18묶음은 합치지 않았다. 미해석0행, 공식/한국어 트리 확정 연결0, 전892행 페이지 링크 수준. 카드 밖 상세·버전·게임 적용은 미확정이다.
- 별도 DOM으로 전체892카드 대조, 실제 CLI16회 본문 확인 및 직접 관련 보호5파일 동일. 새 웹 요청·DB 병합·기존 정규화 재생성·전체 감사 없음. Enchantments 분류 제안과 전체 완료 기준은 변경하지 않았다.

## 2026-09-19 Enchantments 범위·출처 대표 조사

- **범위 제안·대표 조사 완료, 독립 검토 미실시. AUDITED_PARTIAL 유지.** 초기 Enchantments 독립 정의는 로컬 명세에서 확인하지 못했다. [출처·포함 제안·후속 작업 표](research/enchantment_scope_probe/REPORT.md).
- 공식 PoE2 문서의 corruption enchantment 용례와 PoE2DB 명시 목록을 확인했다. 저장 enchant78배열·0행은 게임상 부재가 아니다. 타락 결과는 기존 Modifiers/Corruptions를 참조하고, 주입·지도 효과·주얼 제작·Augment·Essence는 원래 분류를 유지하는 교차 색인을 제안한다. 분류 확정이나 전체 완료 기준 변경은 아니다.
- 대표 원본6응답(HTTP200 6건)·URL/UTC/해시·근거를 별도 보존했다. live version_unconfirmed와 공식 역사적0.2.0/0.3.0 문서 표제를 구분한다. 외부 전수 확보율·누락 총수는 미산출.
- 다음 제안은 이번 저장 한국어 Liquid Emotions 목록의 목걸이 주입 재료→결과 패시브 관계 최소 정리 한 가지다. 전수 수집·정규화 재생성·조회 구현·DB 변경·마감 감사 재실행은 하지 않았다.

## 2026-09-18 저장 augment 전체 정리·최소 조회 마감

- **독립 검토 완료·이번 범위 마감.** 사용자 전달 판정: 현재 활용을 막는 누락·오연결·표시 오류 없음. 313 Metadata·526 category·897 일반/Bonded 묶음, 영문313·한국어2항목/98출처 행 확인. 외부 검사 최종 exit 0 및 CLI 20회 결과·본문 확인이 보고됐다. 아래 자체 검증 이력과 구분한다.
- 접근 가능한 독립 증거 26파일·11,415,390바이트를 원본 그대로 보존하고 파일별 바이트·SHA-256 일치를 확인했다. [판정 출처·보존 manifest·외부 검사 수정 이력](docs/augment_reference/REPORT.md#독립-검토-결과와-이번-범위-마감). 보호221파일·DB 본체 유지 및 검토 전후5,388파일 변경 없음은 독립 보고/저장 기록이며 이번 재감사가 아니다.
- 외부 검사 최초 page ID/source ID 혼동과 검사 코드 수정 후 통과를 보존했다. 생산 코드 결함이 아니다. 영혼 핵 사례를 단일 target(Helmets)·복수 stat로 정정했다.
- 한국어 미연결311항목·원시 수치 배열·문장별 stat 대응·버전/게임 적용 인증은 미완료. **AUDITED_PARTIAL 유지**. 이번에는 문서·증거 보존만 수행했으며 기능 변경·검증기 재실행·추가 감사는 하지 않았다.

## 2026-09-18 저장 augment 전체 정리·최소 조회

- **구현·자체 검증 완료·독립 검토 대기. AUDITED_PARTIAL 유지.** 저장 원문 313 Metadata 전체를 별도 JSON으로 보존하고 `--augments`로 이름·정확 Metadata 조회를 제공한다. [사용법](docs/augment_reference/README.md) · [실행·보존 보고](docs/augment_reference/REPORT.md).
- category 526개, 일반/Bonded 존재 묶음 897개. 영문 이름 313항목, 명시 Metadata·URL 근거의 한국어 연결 2항목/98출처 행, 미연결 311항목. 한국어와 영문 효과는 별도 출처로 유지한다. 원시 수치 배열·문장별 대응·버전·인게임 검증은 미완료다.
- 원문 전체 대조·대표 HTML·실제 CLI 18회 본문 확인 및 재생성 동일성 자체 검증 완료. 영속 보호 221파일 변경 0개. SQLite 런타임 sidecar 2개 소멸은 보고서에 별도 기록했으며 작업 전 기준은 유지했다. 새 웹 수집·DB 병합·Enchantments 범위 변경은 없다.

## 2026-09-18 전체 확보 현황·다음 작업 정리

- 기존 [전체 출처 현황표](human_corpus/SOURCE_INDEX.md)를 최신 JSON·manifest·읽기 전용 SQLite 집계로 갱신했다. 분야별 원본/정리/DB/한국어 문서/CLI·마감 범위·공백을 구분한다. 최근 패시브 1단계 조회 마감은 전체 코퍼스 완료가 아니다.
- Enchantments 독립 범위는 판단 미완료이며 KR ModsView enchant78배열은0행이다. Modifiers 전체 또는 liquid/socketable/essence를 같은 분야로 간주하지 않는다. 기존 augment313원문, 주얼·무기스킬 baseline의 정리/조회 공백과 베이스 한국어 상세 미확보를 구분했다.
- 다음 후보는 Enchantments 범위/출처 대장, augment313 최소 조회, 한 장비 분류의 한국어 base 기초 자료다. 모두 **제안만**이며 구현/수집을 시작하지 않았다. 역사적 v1.0 COMPLETE 기준의 존재와 현재 목적과의 차이도 기록했다.
- 코드·수집·정규화·DB 변경, 검증기 재실행·추가 감사 없이 기존 현황 문서만 갱신했다. **AUDITED_PARTIAL 유지**.

## 2026-09-18 공식 패시브 원문 1단계 연결 조회 마감

- **독립 검토 완료·이번 범위 마감.** 사용자 전달 독립 판정은 “현재 활용을 막는 결함 없음, 이번 범위 마감 가능”이다. 대표 4노드의 원문 관계·이름·stats·한국어 식별 대응/표시, 외부 독립 검사 exit 0 및 실제 CLI 19회 결과·본문 확인이 보고됐다.
- 지정 증거에 접근해 저장 기록을 읽고 24파일을 별도 보존했다. 원본/사본 파일 수·총 1,057,998바이트·파일별 SHA-256 모두 일치. 검토 전후 5,335파일의 추가·삭제·내용 변경 0개는 독립 검토의 저장 보고이며 이번에 재감사한 결과가 아니다. [판정 출처·보존 manifest·확인 범위](docs/character_neighbors/REPORT.md#독립-검토-결과와-이번-범위-마감).
- 아래 구현·자체 검증 기록은 당시 이력이다. 마감은 대표 4노드 및 직접 관련 CLI의 원문 1단계 조회에 한정한다. 게임 배분 가능성·경로·포인트·override·한국어 효과 및 버전 동일성은 인증하지 않는다. **AUDITED_PARTIAL 유지**. 이번에는 문서 갱신·증거 보존만 수행했다.

## 2026-09-18 공식 패시브 원문 1단계 인접 관계 조회

- **구현·자체 검증 완료 · 독립 검토 대기.** `--character --character-neighbors`로 정확한 공식 `/nodes/key`의 out/in/edge 인덱스→from/to 근거와 1단계 대상 이름·stats를 조회한다. 방향·발생 위치·중복·self-loop·비대칭을 보존하며 skillOverrides를 적용하지 않는다.
- 한국어 snapshot의 기존 식별 대응과 이름·효과를 별도로 병기한다. 공식 `commit_labeled_0.5.5`, 한국어 `version_unconfirmed`, baseline 0.5를 혼합하지 않는다. 후보 부재·빈 stats·미해결 맥락을 유지한다. [사용법](docs/character_neighbors/README.md) · [구현·실제 실행 보고](docs/character_neighbors/REPORT.md).
- 대표 4노드 원문 대조 및 집중 확인 6항목 PASS, 실제 CLI Markdown/JSON 17명령 exit 0. 직접 관련 보호 입력 10파일 변경 0개. 한국어 기본 트리 마감 감사나 무관한 분야 전수 검사는 반복하지 않았다.
- 완료는 원문 1단계 조회에 한정한다. 경로·포인트·배분 가능성·override 적용·문장별 효과 대응·버전/게임 정확성 인증은 미완료. **AUDITED_PARTIAL 유지**.

## 2026-09-18 한국어 기본 트리 자료 확보·최소 조회 단계 마감

- **사용자 전달 독립 검토 판정:** 현재 저장 자료의 활용을 막는 누락·오연결·표시 오류가 발견되지 않음. 이에 **한국어 기본 트리 자료 확보·최소 조회 단계 마감**을 기록한다. 아래 구현·검토 대기 기록은 당시 이력으로 보존한다.
- 지정된 독립 검토 증거에 접근해 저장 기록을 읽고 33파일을 별도 경로에 그대로 보존했다. 원본/사본의 파일별 바이트 수·SHA-256 모두 일치. [판정 출처·증거 보존 기록](docs/korean_passives/REPORT.md#독립-검토-전달과-단계-마감).
- ‘능력치’의 **이름이 같은 출처 행 297개**와 **효과 문구 부분 일치까지 포함한 검색 결과 325개**는 서로 다른 집계다.
- 한국어 별도 대체 레이어, 빈 값·미사용 표현의 의미, 문장별 공식 효과 대응, 버전·인게임 정확성은 미완료다. **AUDITED_PARTIAL 유지**. 이번 작업은 문서와 증거 보존만 수행했으며 기능 변경·추가 수집·재생성·테스트 재실행·추가 감사는 하지 않았다.

## 2026-09-18 일반 패시브 한국어 기초 자료 확보

- **자료 확보·최소 조회 구현 완료, 독립 검토 대기.** PoE2DB 한국어 트리의 공개 JS에서 일괄 JSON 경로를 확인해 새 snapshot으로 저장했다. 기본 트리 원문의 5,153 node 행(일반 4,483 / 전직 669 / root 1)을 모두 보존했다. 일반 4,482행에서 한국어 이름, 4,113행에서 효과 문자열을 확보했다.
- 기존 CLI에 `--korean-passives`와 `--passive-snapshot`을 추가했다. 이름·효과·ID 검색, 한국어 색인, 출처·시각·미확정 상태를 제공한다. 공식 `--character` 조회는 유지한다. [사용법](docs/korean_passives/README.md) · [출처·범위·실행 보고](docs/korean_passives/REPORT.md).
- 명시 id/skill 동시 일치 4,912행, skill만 일치 240행, 식별자 없는 root 1행. 이는 공식 식별 후보이며 효과 번역 확정 수가 아니다. 공식 skillOverrides 80개에 대응하는 별도 한국어 대체 자료는 이번 일괄 JSON에 없다. 빈 효과·DNT·조건을 보존하고 게임 배분 가능성으로 해석하지 않는다.
- 새 live는 `version_unconfirmed`, 공식 고정 커밋은 `commit_labeled_0.5.5`, baseline은 0.5로 분리한다. 기본 트리 응답 전체 확보를 게임 전체/모든 대체 트리의 한국어 확보 완료로 확대하지 않는다.
- 자체 집중 검증 8항목·실제 CLI 18명령 exit 0. 기존 보호 5,207파일 변경 0개. 독립 검토·버전 인증·문장별 효과 대응·인게임 검증은 미완료이며 **AUDITED_PARTIAL 유지**.

## 2026-09-18 공식 패시브 표시 문구 검색·종류 구분 단계 마감

- **사용자 전달 독립 재검토 결과:** 전직 선언 상태 오표시와 필터 검증 순서 결함 해소, 이번 수정과 직접 관련된 회귀에서 새 필수 결함 없음. 현재 코드로 신규 3개+기존 24개, 총 27개 테스트 및 독립 재현 통과가 보고되어 **공식 패시브 표시 문구 검색·종류 구분 단계 마감**을 기록한다.
- 지정 증거 경로에 접근해 저장 실행 기록을 읽고 28파일을 별도 보존했다. 파일별 원본/사본 바이트 수·SHA-256 일치. [마감 판정 출처·증거·한계](docs/character_lookup/PASSIVE_SEARCH.md#표시-문구-검색종류-구분-단계-마감과-독립-재검토).
- 과거 normal_before.json 경로 오류·재실행 기록은 유지한다. 당시 실패와 재실행 사이 제품 코드 해시 기록이 없어 코드 불변까지 독립 입증하지 못한 역사적 한계는 현재 코드의 독립 재실행 통과와 별개다.
- 이번 작업은 문서와 증거 보존만 수행했다. 기능 변경·수집·정규화 재생성·테스트 재실행·전체 감사 없음. 버전 동일성·게임 동작 정확성·전체 Corpus 완성을 뜻하지 않으며 **AUDITED_PARTIAL 유지**. 아래 대기·보류 상태는 당시 이력이다.

## 2026-09-18 선언 상태·필터 검증 순서 수정

- **선언 상태·필터 검증 순서 수정 완료·독립 재검토 대기.** 전직 선언은 고정 공식 classes의 중첩 ascendancies 레코드와 원문 pointer로 판정한다. 미선언 ID를 위한 빈 색인 key는 선언 근거로 사용하지 않는다.
- 종류·scope·클래스/전직 필터는 고정 원본의 구조·소속/override 소유 근거로 판정한 뒤 현재 레코드를 검증한다. 원본상 필터 안의 손상을 현재 값으로 제외하지 않으며 원본상 필터 밖 오류 제외 정책은 유지한다.
- 원본 순회로 미선언 204레코드·12 ID를 재계산해 대조했다. 신규 3개+기존 24개 최종 PASS, 정상 출력 6개 동일, 최종 실행 exit 0. 중간 테스트 가정/실행 경로 오류는 별도 보존했다. 보호 대상 **5,146파일 변경 0개**.
- [수정 전후 동일 Store 재현·집중 검증·보존 기록](docs/character_lookup/PASSIVE_SEARCH.md#선언-상태필터-검증-순서-수정). 효과 검색 단계 마감은 보류한다. 전체 **AUDITED_PARTIAL 유지**, 자체 검증은 독립 검토 통과나 게임 정확성 인증이 아니다.

## 2026-09-18 공식 패시브 효과 검색·종류 구분

- **공식 패시브 효과 검색·종류 구분 구현 완료·독립 검토 대기.** 사용자 선택에 따라 기존 `--character`에 명시적 stats 검색과 원문 구조/종류 필터를 추가했다. 기존 기본 이름·ID·pointer 검색은 유지한다.
- stats 원문·배열 위치·일치 근거, general/ascendancy/root/override 및 선언 여부, 겹친 종류 플래그·부재/false 상태를 구분한다. 표시 문자열을 내부 stat ID나 해석된 효과로 바꾸지 않는다.
- 독립 기대값 7조합 일치, 관련 집중/회귀 **24개 PASS / exit 0**, 기존 정상 출력 6개 동일. 보호 대상 **5,119파일 변경 0개**. 자체 검증이며 독립 검토 통과 또는 게임 정확성 인증이 아니다.
- [사용법·자체 검증·보존 보고](docs/character_lookup/PASSIVE_SEARCH.md). 한국어 추가 수집·효과 합산·인접 관계/경로 계산·override 적용은 하지 않았다. 전체 **AUDITED_PARTIAL 유지**.

## 2026-09-18 저장 부모 Abyssal Lich 링크 보강 단계 마감

- **사용자 전달 독립 재검토 결과:** 원문 식별 근거 부재 처리 결함 해소, 이번 재검토 범위에서 새 필수 결함 없음. 이전 독립 검토 결과와 합쳐 **저장 부모 페이지의 Abyssal Lich 링크 보강 단계 마감**으로 기록한다. 저장 부모의 **16 URL 확보 범위에 한정**한다.
- 공식 미대응 **5표현**, 표현/팝업 귀속 미확정 **6페이지**는 유지한다. 전체 전직 수집·버전/효과 동일성·인게임 검증 완료가 아니며 **AUDITED_PARTIAL 유지**.
- 지정 임시 증거에 접근해 기존 실행 기록을 읽고 **36파일을 바이트 그대로 복사·해시 대조**했다. [마감/증거 출처](docs/abyssal_supplement/REPORT.md#저장-부모-링크-보강-마감과-독립-재검토-출처). 아래 수정·대기 상태는 당시 이력으로 보존한다.
- [패시브 트리 현황·후속 범위 비교](docs/character_system/PASSIVE_FOLLOWUP.md): 기존 `--character`의 일반 노드 원문 조회를 재사용하며, 첫 작은 후보로 원문 1단계 인접 관계 조회를 제안한다. 방향 확정·새 기능 구현·수집·정규화 재생성·전체 감사는 진행하지 않았다.

## 2026-09-18 정확한 표 검색의 원문 식별 근거 부재 처리 수정

- **원문 식별 근거 부재 처리 수정 완료·독립 재검토 대기.** 저장 표현의 ID/hash는 손상 자료 발견에만 사용하고 원문 대신 공식 대상 선택에 사용하지 않는다. 정확한 표 위치·식별 라벨/값 확인 실패는 정상 공식 미대응과 구분한다.
- 원문 근거를 확인할 수 없으면 공식 대상·소속을 확정하지 않고 `link_validation_failed`와 검색 페이지·표현·이유를 보존한다. 별도의 공식 정확 일치 결과, 원문 근거가 있는 hash-only·복수 후보 정책은 유지한다.
- 관련 집중·회귀 **19개 PASS / exit 0**, 수정 전후 동일 Store CLI Markdown/JSON 12회와 정상 출력 동일성 확인. 보호 대상 **5,048파일 변경 0개**. 웹 요청·재수집·정규화 및 원문 전수 감사는 하지 않았다.
- [재현·검증·보존 보고](docs/abyssal_supplement/REPORT.md#원문-식별-근거-부재-처리-수정). 자체 검증이며 독립 검토 통과를 뜻하지 않는다. 보강 마감은 보류하고 전체 **AUDITED_PARTIAL 유지**.

## 2026-09-18 Abyssal Lich 정확한 표 검색 연결 검증 우회 수정

- **연결 검증 우회 수정 완료·독립 재검토 대기.** 정확한 표 ID·명시 ID/hash의 반환 후보를 저장 HTML과 공식 원본에서 확인하고, 검색 근거 페이지·표현을 연결 검증까지 유지한다. 변조된 저장 후보만으로 다른 공식 대상을 반환하지 않는다.
- 동일 Store의 실제 연결 입력을 변경해 record_id 단독·pointer 단독·동시 변조 및 복원을 검사했다. 독립적으로 유효한 공식 원문은 유지하고 손상된 한국어 상세는 제외하며, 필터와 표시 제한에 관한 기존 진단 정책을 유지한다.
- 관련 집중/회귀 **17개 PASS / exit 0**, 수정 전후 같은 Store의 CLI Markdown/JSON 12회 확인. 보호 대상 **5,009파일 변경 0개**이며 과거 기준과 증거는 보존했다.
- [수정 전후 재현·집중 검증·보존 기록](docs/abyssal_supplement/REPORT.md#정확한-표-검색의-연결-검증-우회-수정). Abyssal Lich 보강 마감은 독립 재검토 후 판단한다. 웹 요청·수집·정규화 재생성 없이 전체 **AUDITED_PARTIAL 유지**.

## 2026-09-18 Abyssal Lich 보강 구현 완료·독립 검토 대기

- 저장 부모 HTML의 PassiveSkills 16링크/16 URL을 재계산해 기존 snapshot 미수집 10 URL만 별도 수집했다. 10페이지 HTTP 200·상세 구조 확인, 재시도/실패/미처리/리다이렉트/중복 대상 0개. 재개 실행은 요청 0회·10개 재사용이다. 기존 212페이지 snapshot·과거 증거는 보존한다.
- 별도 정규화는 30표현·34팝업·implicitMod 894개와 기타 효과 블록 2,069개다. 본/추가 팝업/page_context를 분리하며 페이지 맥락 2,926블록을 본 전직 효과로 해석하지 않는다. 6페이지의 표현↔팝업 귀속은 미확정이다.
- 공식 식별 문자열 일치 25표현(nodes 19, skillOverrides 6), 공식 미대응 5표현. 기존 공식 대상 25개에 한국어 상세 연결이 추가됐으며 신규 공식 레코드는 0개다. `--character`에서 보강 시각·collection·출처·version_unconfirmed를 구분해 조회한다.
- 보강 HTML 10페이지 재조립/효과·관계 검증, 검색 60건, 대표 Markdown/JSON CLI 6회, 기존 집중 테스트 14개 PASS / exit 0. 보호 파일 4,921개 및 복사한 독립 증거 34파일 변경 없음. 전체 Corpus 감사·전수 ID 검색은 반복하지 않았다.
- [보강 보고·조회 예시·실행/보존 근거](docs/abyssal_supplement/REPORT.md) · [스키마/미해석 상태](docs/abyssal_supplement/SCHEMA.md). **Abyssal Lich 보강 구현 완료·독립 검토 대기**, 전체 **AUDITED_PARTIAL 유지**. 저장 부모 HTML의 16 URL 확보 범위이며 전직 자료 전수 확보·버전/게임 동작 인증은 미완료다.

## 2026-09-18 Character 저장 자료 조회 단계 마감

- **사용자 전달 독립 재검토 결과:** 동일 Store 입력 변경 미반영 결함 해소, 이번 재검토 범위에서 새 필수 결함 없음. 클래스·전직·패시브의 **저장 자료 조회 단계 마감**으로 기록한다. 전직 자료 전수 확보나 버전·게임 동작 인증 완료를 의미하지 않는다.
- 제시된 임시 증거 경로에 접근해 실행 PASS·정상 출력 동일·보존 결과 기록을 확인했다. 원본 34파일을 [별도 증거 경로](research/character_lookup_review/store_refresh_review_zfv7rms1/)에 바이트 그대로 보존하고 [원본 경로·복사 SHA-256](docs/abyssal_supplement/review_provenance.json)을 기록했다. 이 결과는 외부 독립 검토이며 이번 보강 구현의 자체 검증과 구분한다.
- [범위·출처 기록](docs/character_lookup/REPORT.md#저장-자료-조회-단계-마감과-독립-재검토-출처). 전체 **AUDITED_PARTIAL 유지**. 아래 수정 대기 기록은 이 재검토 이전의 이력이다.

## 2026-09-18 Character 조회 입력·파생 색인 일관성 수정

- **수정 완료·독립 재검토 대기.** 같은 Store의 `ko` 목록 변경을 조회 시작 시 검색·페이지·효과·관계 색인 전체에 반영하도록 수정했다. 검증 캐시 초기화만으로 삭제 전 레코드가 남던 문제를 해결한다.
- 동일 Store에서 정상 조회→효과 삭제/참조 동시 삭제/개수 유지 중복·치환→복원을 검사한다. 손상 시 공식 원문은 유지하고 한국어 상세와 삭제된 로컬 레코드는 제외하며 누락 근거를 진단한다. 필터·표시 제한·exit 0 정책은 유지한다.
- [수정 전후 동일 Store 재현·검증·보존 기록](docs/character_lookup/REPORT.md#동일-store-입력-변경-미반영-수정). Character 조회 단계의 최종 마감은 독립 재검토 후 판단한다. 전체 수집/정규화 감사·Abyssal Lich 추가 수집은 하지 않았으며 **AUDITED_PARTIAL 유지**.

## 2026-09-18 Character System 저장 자료 읽기 전용 조회

- `--character`로 클래스·중첩 전직·공식 패시브/대체 레코드와 연결 가능한 한국어 상세를 Markdown/JSON으로 조회한다. 공식 ID·skill/hash·pointer·한국어 출처 행/표현/팝업 ID·URL 검색과 일치 근거, 공식 관계에 따른 클래스/전직 필터를 제공한다.
- 공식 클래스 중첩 관계·node ascendancyId·override 소유 관계를 구분한다. nodes/skillOverrides, 본 효과/추가 팝업/page_context, 공식 `commit_labeled_0.5.5`/PoE2DB `version_unconfirmed`/baseline `0.5`를 혼합하지 않는다. 38813 hash-only·키타바 두 노드·Rupture 대체 관계·Abyssal 구조 미확정·grantedSkill의 미검증 상태를 유지한다.
- 전수 식별자 조회 45,763건, 집중 테스트 6개, 실제 대표 Markdown/JSON CLI 24회 PASS. 기존 분야 대표 JSON 6개는 변경 전후 동일하며 보호 파일 4,842개 변경 0개다. 필터 제외·자료 없음·잘못된 필터·연결 실패를 구분하고 표시 제한으로 오류를 숨기지 않는다.
- [사용법·명령](docs/character_lookup/README.md) · [구현·검증·보존 보고](docs/character_lookup/REPORT.md). 완료는 **저장 자료 조회 연결**이다. Abyssal Lich 원문에서 재계산한 미수집 URL 10개와 영어 미수집 212개는 후속 목록으로 유지한다. 전체 전직 수집·버전/효과 동일성·인게임 검증·override 적용·DB 병합은 미완료이며 **AUDITED_PARTIAL 유지**.

## 2026-09-18 전직 상세 검증기 수정·저장 한국어 원문 별도 정규화

- 기존 검증기의 속성 표 expression_id·효과 text 변조 누락을 먼저 재현하고 수정했다. 원문에서 표/연결 ID를 재산출하고 효과 HTML·text·offset을 각각 검사한다. 기존 8개 테스트와 신규 정상/CLI 변조 검사 통과 후 정규화했다.
- index_candidates 209페이지(209출처 행·208제목)와 representative_extras 3페이지, 영어 not_collected 후보 212개를 분리한다. 속성 표 211개·본 전직 팝업 211개·추가 팝업 62개·implicitMod 1,123개·추가 explicitMod/qualityMod 691개를 원문 위치·순서·포함 관계와 함께 보존했다.
- 공식 후보는 id_hash_match 210개(nodes 209 + skillOverrides 1), hash_only_match 1개다. 38813의 null id/빈 이름, 동명 키타바 두 행, Rupture the Flesh의 override 근거를 유지한다. Abyssal Lich는 structure_unconfirmed/identifier_table_absent이며 정상 대체 대표는 실패 대신 representative_scope 후속 항목으로 구분한다.
- 원문 212페이지 전체 바이트 재조립·독립 텍스트/연결 재계산·손상 거부·실제 CLI FAIL/exit 1·임시 재생성 5파일 바이트 동일성 PASS. 기존 검증기와 신규 검증기 정상 exit 0. 이번 보호 목록 3,085파일 변경 0개, 이전 해시 기준도 유지했다.
- [보고·수정 전후 재현·실행/보존 기록](docs/ascendancy_details/REPORT.md) · [스키마](docs/ascendancy_details/SCHEMA.md) · [한국어 색인](derived/ascendancy_details/INDEX.md). 완료 범위는 **저장 원문 별도 정규화**다. 읽기 전용 조회 연결의 자료 기반은 확보했으나 이번에는 연결하지 않았다. 영어/hover 추가 수집·효과/버전 동일성·인게임 검증·대체 적용·DB 병합은 미완료이며 **AUDITED_PARTIAL 유지**.

## 2026-09-18 PoE2DB 전직 패시브 상세 원문·공식 연결 근거 조사

- 저장 인덱스의 제목 직접 링크를 다시 계산하여 209출처 행·209상세 URL·208한국어 이름을 확인했다. 효과 본문의 추가 링크는 후보에서 제외하며 동명 행은 보존했다.
- 후보 상세 209개 모두 원문 확보·HTTP 200·상세 속성 표 확인. Titan 시작점·Abyssal Lich 클래스 맥락·살점 파열 대표를 별도로 추가하여 총 저장 페이지는 212개다. 신규 응답 210개, 기존 원문 재사용 2개, 재시도/접근 실패/미처리 0개. Abyssal Lich 클래스 페이지 1개는 ID/hash Attr 표가 없어 상세 구조 미확인으로 남긴다.
- ID/hash 속성 표 211표현 중 양쪽 식별 일치 210개(nodes 209 + skillOverrides 1), hash만 일치 1개다. 후보 209개만의 양쪽 일치는 208개이며 `왕에게 바치는 헌신`은 공식 `/nodes/38813`의 null id/빈 이름 때문에 hash-only 미확정이다. 효과·버전 동일성과 인게임 검증은 미완료다.
- 실제 언어 전환 링크의 영어 후보 212개는 `not_collected`로 보존했다. 기존 대표 영어 원문 위치는 별도 참조한다. PoE2DB는 `version_unconfirmed`, 공식은 `commit_labeled_0.5.5`, baseline은 `0.5`로 구분한다.
- 독립 원문 표/공식 후보 재계산, 저장 응답 해시, 출처 연결, 충돌·복수 후보·오류 페이지·무요청 재개 등 집중 테스트 8개 PASS. 기존 보호 기준 및 작업 전 보호 목록 변경 0개. [완료 보고·대표 대조·명령·한계](research/ascendancy_detail_links/REPORT.md) · [collection](collections/poe2db_ascendancy_details/README.md).
- 완료는 **상세 원문 확보와 공식 연결 근거 조사**다. 한국어 전수 정규화·읽기 전용 조회 연결·운영 DB 병합·override 적용·게임 동작 검증은 하지 않았으며 **AUDITED_PARTIAL 유지**.

## 2026-09-17 공식 Character System 공통 정규화

- 저장된 공식 커밋 `bd87e6512c92b868542eddfb1ba4ea8b6dc2da36`의 data.json만 사용하여 classes 12, ascendancies 25, nodes 5,153(root 포함), groups 1,623, edges 6,076, skillOverrides 80, jewelSlots 31개 출처 레코드를 별도 정규화했다. 공식 버전은 `commit_labeled_0.5.5`, PoE2DB 대표는 `version_unconfirmed`, 기존 baseline은 `0.5`로 구분한다.
- 독립 검토 보완: 클래스 Witch/Huntress/Druid 및 Abyssal Lich의 overridePairs 총 74쌍을 보존했다. Druid 원본 측 55194·19680 미해결과 미참조 skillOverrides 6개를 별도 기록한다. 대체 레이어를 적용하지 않는다.
- 전체 원문 재조립, 원본에서 독립 재산출한 관계·예외 검증, 집중 테스트 11개, 재실행 산출물 바이트 동일성 PASS. 미해결 참조 219건과 root/self-loop/중복/미참조 예외는 정확한 출처 위치로 유지한다. 기존 보호 기준과 추가 조사 증거 해시 변경 0개.
- [구현·검증 보고](docs/character_system/REPORT.md) · [스키마](docs/character_system/SCHEMA.md) · [사람용 개요](derived/character_system/INDEX.md). 완료 범위는 **공식 원본 공통 정규화**다. 웹 수집·DB 변경·기존 조회 연결 없음. 한국어 전수 대응·대체 적용·최단 경로/포인트 비용·인게임 규칙 검증은 미완료이며 **AUDITED_PARTIAL 유지**.

## 2026-09-17 Modifiers 저장 자료 조회 단계 마감·Character System 조사

- **Modifiers 마감 범위:** 기존 구조화 자료 조회 및 저장 한국어 페이지의 출처 행·관계 조회. 사용자 전달 독립 검토에서 **필수 결함 미발견**. [기존 구현·검증](docs/modifier_pages/REPORT.md)과 [사용법](docs/modifier_pages/LOOKUP.md)을 유지한다.
- 버전 인증·한국어 문장별 stat 대응·제작 확률·인게임 검증은 미완료다. 검색 일치 근거 표시는 **선택적 개선으로 보류**, 이번에 구현하지 않았다. AUDITED_PARTIAL 유지.
- **Character System은 대표 조사 완료:** 기존 0.5 baseline의 일반 Notable 982행/Keystone 33행과 전용 DB를 대조했다. 범용 entities의 wrapper 5/4행과 구분한다. 기존 전용 클래스/전직 원본과 전체 트리 파일은 없으며 일부 메뉴/alias만 있다.
- 공식 GGG 저장소의 `0.5.5` 라벨 커밋 **bd87e6512c92b868542eddfb1ba4ea8b6dc2da36**의 data.json 원본을 별도 저장하고 blob/해시를 확인했다. 공통 원본은 classes 12행, nodes 5,153항목(root 포함), edges 6,076행, skillOverrides 80행을 제공한다. 사용 가능 클래스/노드 수와 동일시하지 않는다.
- 신규 PoE2DB 전직 인덱스는 실제 카드 **209행·208한국어 이름·209페이지 URL**, 내부 노드 ID 개수는 목록만으로 확인 불가다. 공식 전직 nodes 669행/Notable 208행과 범위를 구분한다. Titan·Colossal Capacity 대표에서 명시 내부 ID+PassiveSkillsHash 대응 근거를 확보했지만 live 버전/효과 동일성은 미확정이다.
- [Character 조사 보고·미해결·공통 정규화 제안](research/character_source_probe/REPORT.md). 공식/대표 응답 14건 저장 및 검증 PASS, 기존 보호 자료 변경 0개. 다음 최소 작업은 고정 공식 원본의 클래스·전직·일반 트리 공통 정규화다. 전체 PoE2DB 전직 상세 수집·조회 구현·DB 병합·인게임 그래프 검증은 하지 않았다.

## 2026-09-17 저장 한국어 Modifiers 조회 가능

- `--modifiers --korean-pages`로 한국어 이름·효과·source_row_id·명시 ID·페이지 URL/slug·제작 아이템 URL을 읽기 전용 조회한다. page/category는 같은 출처 행의 AND 필터다. 기존 RePoE `--modifiers`와 분리했다.
- 78페이지·42category·24,428출처 행 전체 ID 조회를 확인했다. ID 없는 행과 같은 ID의 여러 출처·후보 상태, Essence/Alloy/기타 링크, 일반/Bonded 효과를 보존한다. Markdown/JSON에 원문·출처·수집 시각·version_unconfirmed·해석 미확정 상태를 제공한다.
- 결과 없음·필터 제외·잘못된 필터·연결 오류를 구분하고 limit으로 오류를 숨기지 않는다. 관련 13개 테스트 및 실제 CLI 15사례의 Markdown/JSON 검사 PASS. 기존 Modifiers·젬 설명/Supported By·고유 기본/상세의 대표 JSON 5개는 변경 전과 동일하다. 보호 자료 4,049파일 변경 0개. 과거 해시 기준은 유지하고 승인된 CLI 코드 변경을 별도 기록했다.
- [사용법·복사 가능한 명령](docs/modifier_pages/LOOKUP.md) · [보고·실행/보존 기록](docs/modifier_pages/REPORT.md#2026-09-17-저장-한국어-modifiers-cli-연결). 완료는 **저장 자료 조회**다. 영어/hover 확보·한국어 번역 전수 확정·내부 stat 문장 대응·레벨 의미·버전 인증·제작/인게임 검증은 미완료다. 웹 요청·정규화 재생성·DB 병합 없이 **AUDITED_PARTIAL 유지**.

## 2026-09-15 저장 한국어 Modifiers 78페이지 별도 정규화

- 저장 페이지 78개 / ModsView 78개를 원문에서 검산하여 별도 정규화했다. category 42종·페이지별 배열 3,270개(빈 배열 2,734개), 출처 행 24,428개, 서로 다른 명시 ID 문자열 1,239개를 보존한다. `ids` 맥락 원소 60개는 mod 행으로 세지 않는다.
- Essence 2,220·Alloy 231·기타 아이템 링크/표현 9,054 관계를 출처 행·class·원래 category별로 유지한다. 한국어만 있는 collection에 양언어 대응을 생성하지 않았다. ID 부재 18,624행도 유지한다.
- 객체 재조립·전체 행/관계/색인·재실행 바이트 동일성 및 관련 24개 테스트 PASS. 기존 양언어 진단은 원문 기반 독립 비교 집합으로 40건 확인했으며 정상 관계와 보호된 파일럿은 유지했다. 기존 보호 기준 4,115개 및 보충 검사 4,003개 해시 불일치 0개(중복 집합, 합산 금지).
- [정규화·검증 보고](docs/modifier_pages/REPORT.md) · [스키마/상태](docs/modifier_pages/SCHEMA.md) · [분류별 색인](derived/modifier_pages/INDEX.md). 완료 범위는 **저장 원문 별도 정규화**다. 웹 수집·조회 통합·DB 병합은 하지 않았다. 버전 인증·영어/hover 확보·문장별 stat 연결·레벨 의미·인게임 검증은 미완료이며 **AUDITED_PARTIAL 유지**.

## 2026-09-14 Modifiers 혼합 ID 진단 수정·78개 후보 원문 수집

- 정상 ID 대응과 추가 동명 불일치가 공존하는 경우도 진단한다. category·제작 아이템 경로 범위를 유지하며, ID 문자열 불일치를 게임 mod 동일성 주장으로 해석하지 않는다. 관련 테스트 17개 PASS. 현재 자료 재생성 시 진단 40개만 추가되며 기존 파일럿 산출물은 보존했다.
- 기존 후보 78개를 원문 링크에서 재확인하고 별도 collection에 확보했다. **신규 77개·재사용 1개, HTTP 200 및 데이터 구조 확인 78개, 실패·응답 이상·미처리 0개**. 재사용 시각/해시를 유지하고 후보 밖 페이지·CDN은 수집하지 않았다.
- 수집기 테스트 4개 및 저장 바이트/SHA-256 검증 PASS. 원래 보호 해시 기준 4,115개와 기존 pilot.json/unresolved.json은 변경되지 않았다. [수정·수집 보고](collections/poe2db_modifier_pages/REPORT.md) · [manifest](collections/poe2db_modifier_pages/manifest.json).
- 완료 범위는 **진단 수정과 원문·manifest 확보**다. 새 자료는 version_unconfirmed이며 전체 정규화·조회 통합·운영 DB 병합·버전/인게임 검증은 미완료다. **AUDITED_PARTIAL 유지**.

## Modifiers 저장 자료 기반 조회 검토 완료

- `--modifiers`로 mod ID·내부 stat ID·영어 효과, base ID/item class의 저장 관계를 Markdown/JSON으로 조회한다. generation/domain 필터와 표시 제한·연결 오류 진단을 구분한다.
- mod 16,784개 전부, 관계 345,389행, base 5,496개를 별도 정규화에 보존했다. Corruptions는 200개 출처 행/127 ID를 복원했으며 운영 DB wrapper 6행 공백은 그대로다.
- **검토 완료 범위:** ID·내부 stat·확보된 효과/이름 검색, 분류 필터·표시 제한·연결 오류 구분, Corruptions 출처 행 보존, Markdown 원문 이름 표시(빈 이름 대체 금지·동일 이름 ID 분리·특수문자 보존). 한국어 번역·특수 계통의 확정 연결 완료를 뜻하지 않는다. [이름 수정 검증](docs/modifier_reference/REPORT.md#2026-09-12-markdown-원문-이름-누락-수정).
- **한국어·특수 계통 대표 출처 조사:** PoE2DB 언어 페이지/ModsView, RePoE 번역·augments 구조를 조사했다. 새 자료는 별도 조사 디렉터리의 `version_unconfirmed` 증거이며 기존 조회에 통합하지 않았다. [대표 조사와 다음 권고](research/modifier_source_probe/REPORT.md).
- 완료 범위는 **저장 자료 기반 조회**다. required_level 의미, 확률·인게임 적용, 한국어 stat 대응, 버전 인증은 미완료이며 **AUDITED_PARTIAL**을 유지한다. [사용법](docs/modifier_reference/README.md) · [구현·검증 보고서](docs/modifier_reference/REPORT.md).

## 2026-09-12 고유 아이템 조회 단계 마감 및 Modifiers 조사

- **고유 아이템 조회 구현·관련 오류 수정 검토 마감.** 기본 snapshot, `--details` 추가 live, `--baseline` 0.5를 분리한다. 445개 페이지/493개 출처 행과 추가 표현을 조회하며, 보충 팝업 ID 검색·연결 오류 보존·분류 필터 제외 판정을 검증했다.
- 분류 제외는 `filtered_out`(현재 필터에 해당하는 결과 없음), 실제 연결 오류는 별도 진단이다. `--limit`으로 필터 안 오류를 숨기지 않는다. [조회·검색·필터 수정 보고서](docs/unique_reference/REPORT.md) · [사용법/상태 정책](docs/unique_reference/README.md).
- **미완료 유지:** 버전 인증, 고유 내부 ID, 게임 표현 동일성, 기본/표시/개별 예시 수치의 계산 조건, 공식 영문명 대조, 인게임 검증. 고유 조회 단계 마감은 정보 완성이나 CORPUS_COMPLETE를 뜻하지 않는다. 전체 상태는 **AUDITED_PARTIAL**.
- **Modifiers는 현황 조사·구현안까지 완료:** mod 16,784, base 5,496, mod↔base 확장 345,389행을 raw/DB로 재검산했다. 실제 관계 대상은 mod 3,520·base 2,068이며 관계 부재를 적용 불가로 판단하지 않는다. required_level 의미·가중치 실행 규칙·한국어 stat 대응은 미확정이다.
- Corruptions baseline은 원본 200개 분류별 행/127 ID지만 DB는 wrapper 6행으로 들어 있어 후속 정규화가 필요하다. 새 조회/수집/DB 변경은 하지 않았다. [Modifiers 기존 자료 조사 및 다음 구현안](docs/modifier_inventory/REPORT.md) · [보존한 기존 개요](human_corpus/MODIFIERS_OVERVIEW.md).

## 2026-09-09 현재 사용 가능한 기능과 남은 공백

- **젬: 현재 snapshot 설명·관계 조회 가능.** 한국어·영문 이름 검색, 효과·조건·확보된 수치 원문, 일반 Quality와 Gemling 추가 Quality, 언어·팝업 변형·출처 조회를 지원한다.
- `--gems --supported-by`로 스킬 페이지의 변형별 지원 목록, `--gems --supports-skills`로 보조젬의 역방향 목록을 조회한다. `--json`에도 원본 상태를 보존한다. 기존 0.5 baseline은 별도 보충이다.
- **미완료:** live 버전 인증, Corpus 항목·내부 효과의 확정 연결, 레벨별 수치·단위·조건 해석, 인게임 장착·효과 검증. `source_listed`는 사이트 목록 관찰이고 `source_tab_order`는 탭 순서 근거다.
- Firebolt 214관계는 변형 연결 미확정. Unleash 보조형 ID 필터의 요약은 **“필터에 해당하는 저장 관측 관계 0개”**이며, 장착 불가나 관련 정보 전체 부재가 아니다. 무필터 스킬형 목록과 역방향 관계는 별도로 존재한다.
- [젬 사용법](docs/supported_by_lookup/README.md) · [실제 예시](docs/supported_by_lookup/EXAMPLES.md).
- **고유 아이템 재검산:** live 445행 = Weapon 88 + Armour 219 + Other 138. raw의 Cultivated 48행은 이 목록과 중복된다. baseline은 395행/393개 이름이며 Grand Spectrum의 세 베이스를 합치지 않는다. 행 수 차이를 신규·삭제로 판정하지 않는다.
- **고유 아이템: 저장 HTML 필드·조건·출처 조회 가능.** `--uniques`로 현재 목록을 조회하며 baseline은 명시적 `--baseline`으로 분리한다. 493개 출처 행 → 445개 페이지 조회 그룹·493개 원문 표현을 보존했다. Cultivated 48행의 추가 옵션 187개는 일반 옵션과 별도로 유지한다. 문서 수는 게임 아이템 수가 아니다.
- 고유의 기본 수치·내부 ID·게임 변형 확정·버전 인증·인게임 검증은 미완료다. [사용법](docs/unique_reference/README.md) · [원문 복원 및 검증 보고](docs/unique_reference/REPORT.md) · [사전 로컬 조사](docs/unique_inventory/REPORT.md).

## 2026-09-08 로컬 젬 정규화 검증

- 기존 hover 상세 994개 파일 및 manifest 무결성 PASS 확인. 아래 감사 당시의 상세 미수집 항목과 구분하며, 개별 전체 페이지/의미론 검증 완료를 뜻하지 않음.
- 젬 인덱스 1,114행 → 팝업 변형 994개 → 텍스트 16,446행 및 연결 1,187개 정규화 완료.
- raw 1,027개 파일 SHA-256 실행 전후 동일. 기존 테이블을 보존하고 `gem_*` 테이블 추가.
- 변경 전후 기본 validator PASS, v0.2 validator PASS_WITH_SOURCE_GAPS. 신규 젬 validator PASS.
- 재현 방법과 범위: `GEM_NORMALIZATION.md`.

## 완료

- [x] 사용자 PC 전체 sync 실행
- [x] 업로드 결과 재감사
- [x] PoE2DB live Skill /427 파싱 보존
- [x] Spirit /53 파싱 보존
- [x] Support /557 파싱 보존
- [x] Lineage /77 파싱 보존
- [x] Unique Weapon/Armour/Other **445개** 파싱 보존
- [x] Modifiers 16,784개 보존
- [x] RePoE base items 5,496개 보존
- [x] Support compatibility 60,393 pair 보존
- [x] mods-by-base 관계 345,389행 DB 정규화
- [x] Gemling quality 260개 정상화
- [x] Passive notable 982개 / keystone 33개 정상화
- [x] 0.5.5 공식 patch delta 40행
- [x] cross-source 자동 diff 생성

## 열린 항목

- [ ] 젬 상세 자료의 미확보 범위 보완 및 버전 인증 (hover 설명과 407개 지원 목록 후보 페이지는 확보)
- [ ] 0.5 baseline ↔ 현재 snapshot 미확정 대응·미지원 필드의 의미론 검증 (비교 결과와 미해결 목록은 생성됨)
- [ ] RePoE PoE2 404 source 3건의 대체 출처 확정
- [ ] Items 하위 카테고리 PoE2DB 한국어 상세 전수 snapshot
- [ ] Modifier 한국어 표시문구 전수 교차 인덱스
- [ ] 최종 v1.0 integrity audit

## 중요

v0.1의 `validate_snapshot.py PASS`는 **pipeline minimum PASS**로만 봅니다.
`COMPLETE` 판정이 아닙니다. 상세 내용은 `AUDIT_20260908.md` 참조.

## 다음 실행 단계

현재 자료를 사용하려면 (재수집 불필요):

```powershell
python scripts/search_corpus.py "전기불꽃" --gems
python scripts/search_corpus.py "Spark" --gems --supported-by
```

고유 목록 HTML의 필드 복원과 읽기 전용 조회 자료 생성은 완료했다. 다음 수집은 로컬 자료로 해결되지 않는 상세 기본 수치·내부 ID·변형 근거를 대표 사례에서 확인한 후 범위를 정한다. AUDITED_PARTIAL을 유지한다.

## 추가 live 상세 조회 연결

- `--uniques --details`: 저장된 추가 상세를 기존 목록 snapshot과 분리해 Markdown/JSON으로 조회한다. `--baseline`은 별도 0.5 보충 영역을 유지한다.
- 연결은 출처 행·정확한 URL·그룹 ID에 따른 페이지 수준이다. 고유 표시값·베이스 원문·개별 예시·Cultivated·변이 비교표·관련 원문을 분리한다.
- 사용법과 대표 출력: [고유 조회 안내](docs/unique_reference/README.md). 상태는 **AUDITED_PARTIAL**이며 버전·게임 표현 동일성·계산 조건·공식 영문명 대조는 미완료다.
