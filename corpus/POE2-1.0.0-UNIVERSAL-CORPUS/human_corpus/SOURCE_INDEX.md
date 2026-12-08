# 1.0 공식 공지 변경층 추가 (2026-12-08)

기존 범용 코퍼스의 분야·ID·원문은 유지하며, 공지 변경·추가·삭제/제한·개명만 별도 조회한다. 미언급은 현행 동일 확인이 아니다. **구현·자체 검증 완료·독립 검토 대기 / AUDITED_PARTIAL.**

[현재 사용법](../docs/release_1_0/README.md) · [원문 및 실제 조회 보고](../docs/release_1_0/REPORT.md) · [스키마](../docs/release_1_0/SCHEMA.md).

공식 제목66·목록1,738행·안내2건·별도 맥락15블록. 이름 대응643후보는 기존 공지614행을 참조하며 게임 ID·값 승계 미확정이다. 기존 분야별 조회는 `--historical`을 명시한다. 아래 분야별 완료·공백은 당시 판본의 이력이며 1.0 검증으로 승격하지 않는다. 새 클라이언트·전체 트리·세부 수치·한국어 전수·게임 적용은 미완료다.

---

# 전체 확보 현황과 다음 작업 후보

## 2026-09-19 Jewels pointer 최소 보완

**보완·자체 검증 완료·pointer 조회 관련 독립 재검토 대기. 마감 보류·AUDITED_PARTIAL 유지.** 하위 객체 pointer의 not_found 결함을 원본 토큰 순회로 수정했다. 독립 원본 기대값으로 대표21검색의 JSON/Markdown CLI42회 exit0·본문 확인. 전수 ID·다른 분야 감사·재수집·재정규화 없음. 기존 증거·정상 확인 범위 보존. [수정 전후·독립 증거 출처·실행 기록](../docs/jewel_reference/REPORT.md). 아래는 과거 상태 기록이다.


## 2026-09-19 Jewels 잔여 읽기층

**구현·자체 검증 완료·독립 검토 대기 · AUDITED_PARTIAL.** --jewel-baseline으로 baseline0.5 cluster3묶음(중첩55효과)·crafted_mods377행·timeless1설명 객체, 총381묶음의 원문을 조회한다. 기존 베이스9행·고유7행은 기존 경로를 재사용한다. ID381건·CLI20회 자체 확인, 보호1712파일 변경 없음. [보고](../docs/jewel_reference/REPORT.md) · [사용법](../docs/jewel_reference/README.md) · [14계통 후속 구분](../docs/base_items/SCOPE_FOLLOWUP.md). 한국어 대응·현행 게임 포함·버전 인증은 미확정이며 무기스킬394키는 대기다.


## 2026-09-19 독립 검토 반영 — 포함36분류 마감

**포함36분류의 기초 자료 확보·통합 조회 독립 검토 완료·이번 단계 마감. AUDITED_PARTIAL 유지.**

직접 읽은 독립 REVIEW·final_results·evidence_manifest의 출처는 ../independent_reviews/base_items_20260919_b1043388이다. 독립 보고는 필수 결함 없음, 원문4191표·40416행·82152셀 대조 및 CLI30회(정상29회 exit0, 없는 snapshot1회 의도된 exit1)를 기록한다. 아래 과거 자체 검증과 별도 출처다. 이번에는 검증기를 재실행하지 않았고 증거 manifest의 파일별 바이트·SHA-256만 대조했다. [열람·대조 기록](../docs/base_items/independent_review_read.json) · [독립 보고](../../independent_reviews/base_items_20260919_b1043388/REVIEW.md).

독립 검사 최초81건은 검사기 상대 경로 해석 문제였고 후속 검사에서 해소됐다. 생산 결함으로 바꾸지 않는다. scope_pending14계통, 관련34블록 미해석, 표현별 Metadata 귀속·계산 조건·버전·게임 적용 한계는 그대로다. 없는 snapshot의 간결한 오류 안내와 Markdown 링크·좌표 안내는 선택적 개선이며 이번에 구현하지 않았다.

## 이전 기록 (당시 상태)

## 2026-09-19 한손 철퇴 독립 재검토 완료

**독립 검토 완료·이번 범위 마감. AUDITED_PARTIAL 유지.** 사용자 제공 프로젝트 외부 증거 `../independent_reviews/mace_table_fix_20260919_edc32fbc`의 REVIEW.md·results.json·evidence_manifest.json을 직접 읽고 manifest6파일 바이트/SHA-256 일치를 확인했다. 원본 증거는 재복제하지 않았다. [독립 보고](../../independent_reviews/mace_table_fix_20260919_edc32fbc/REVIEW.md) · [결과](../../independent_reviews/mace_table_fix_20260919_edc32fbc/results.json) · [증거 manifest](../../independent_reviews/mace_table_fix_20260919_edc32fbc/evidence_manifest.json). 독립 원문 DOM/좌표 검사118표·1,350행·2,700셀 및 대장장이 CLI JSON/Markdown exit0 보고를 근거로 표 결함 보완 범위를 마감한다. 과거 자체 검증·결함·보완 기록은 아래/기존 기록에 보존한다. 표현 귀속·계산 조건·버전/게임 적용 인증으로 확대하지 않는다.

2026-09-18 · **AUDITED_PARTIAL**. 기존 전체 출처 현황표를 현재 산출물 기준으로 갱신했다. 코드 변경·수집·재생성·DB 변경·검증기 실행·추가 감사 없이 JSON 배열/객체 수, manifest, 파일 목록과 읽기 전용 SQLite 집계만 확인했다. 최근 패시브 인접 조회 마감은 전체 코퍼스 마감이 아니다.

## 기준과 읽는 방법

[프로젝트 목적/범위](../README.md)는 특정 빌드와 무관한 장기 재사용 오프라인 Fact·Human 자료를 목적으로 한다. 실제 범위는 Gems, Items(Base/Unique/Rune/Soul Core/Jewel/Corruption/weapon metadata), Modifiers, Patch이며 이후 Character System이 추가됐다. 사용자가 제시한 최초 범위의 **Enchantments를 독립 분야로 정의한 로컬 명세·대장을 확인하지 못했다**. README의 ‘속성 부여’를 자동으로 Enchantments와 동의어 처리하지 않는다.

버전은 **F=공식 고정 커밋 bd87e6512c92b868542eddfb1ba4ea8b6dc2da36의 commit_labeled_0.5.5**, **L=PoE2DB/RePoE의 version_unconfirmed**, **B=명시 baseline 0.5**로 구분한다. snapshot_target=0.5.5나 파일명은 데이터 버전 인증이 아니다. 같은 이름·여러 목록·페이지·팝업·출처 행·게임 항목 수를 합산하지 않는다.

SQLite는 초기 통합층이며 후속 별도 JSON이 최신 조회 입력인 경우가 많다. 모든 분야를 DB에 다시 넣어야 한다는 요구로 해석하지 않는다. 아래 ‘한국어 문서’는 설명/색인과 전체 효과 한국어 확보를 구분한다.

## 분야별 현황표

|분야|실제 확보 수량·단위 / 출처·언어·버전|원본·JSON·SQLite·한국어 문서·CLI|마감 범위 / 남은 공백|근거|
|---|---|---|---|---|
|Gems|목록 출처 1,114행=Skill 427+Spirit 53+Support 557+Lineage 77(중복 보존). 상세 hover 994개, 텍스트 16,446행, 참조 1,187개, 조회 그룹 964. PoE2DB KR/EN L + 구조화 EN B. Supported By 후보 407페이지/427변형/65,350관계; 대표 보충 포함 HTML 408파일|원본·정규화 JSON·DB gem_rows/variants/lines/refs 모두 있음. 한국어 상세 964문서. `--gems`, `--supported-by`, `--supports-skills`; baseline 별도. Supported By 신규 관계는 DB 미병합|저장 설명·변형·Quality 및 정/역관계 조회 사용 단계 정리됨. 효과/레벨별 해석·버전·장착/효과 검증은 별개. Firebolt 214관계 변형 미확정, Corpus 확정 연결도 미확정. hover 확보와 모든 개별 전체 페이지 확보는 다름|[정규화](../GEM_NORMALIZATION.md), [JSON](../derived/gem_reference/reference.json), [관계](../collections/poe2db_supported_by/REPORT.md), [조회](../docs/supported_by_lookup/REPORT.md)|
|Unique Items|목록 493출처 행=일반445+Cultivated48, URL 조회 그룹445. 추가 상세 후보445 모두 처리; 보충 포함459저장 페이지. 후보 팝업 unique_display498/context미확정18/관련notable2. B395행과 별도. KR 중심·일부 EN L/B|목록/상세 원본·별도 JSON·한국어 상세445문서. DB에는 B395 및 초기 live index 등이 있으나 신규 상세459 미병합. `--uniques --details --baseline`을 별도 영역으로 제공|기본/상세/검색·필터 오류 수정 검토 마감. 고유 내부 ID, 베이스 Metadata 전수, 표현 동일성·계산 조건·공식 영문 대조는 미확정. 후보별 요구/옵션 표기 있음이 의미 완성은 아님|[목록 JSON](../derived/unique_reference/reference.json), [상세 수집](../collections/poe2db_unique_details/REPORT.md), [조회](../docs/unique_reference/REPORT.md)|
|Enchantments|독립 목록/전수 범위는 확인되지 않음. KR ModsView의 `enchant`는 **78배열·0행**. `liquid`는 주얼 8페이지의96행, RePoE generation=instilled는10 mod이나 별도 분류. `enchantment` generation은0|독립 Enchantments 원본/JSON/DB/한국어 대장/CLI는 확인되지 않음. 관련 일부 행은 Modifiers 경로로 읽을 수 있음|2026-09-19 대표 범위 조사 완료·분류 채택은 제안. 공식 타락 enchantment 용례 확인. 기존 분야 교차 색인 권고, 주입/주얼 제작/augment는 구분. 빈 enchant 배열은 게임상 부재나 수집 완료 증거가 아님|[실제 category JSON](../derived/modifier_pages/normalized.json), [mod 원본](../raw/repoe/mods.min.json), [분류 스키마](../docs/modifier_pages/SCHEMA.md)|
|Modifiers|RePoE EN L mod16,784/base5,496. mod↔base 345,389확장행: 등장 mod3,520/base2,068. KR L78페이지/24,428출처 행/명시ID1,239/관계11,505. ID 없는18,624행 보존|원본·별도 JSON·초기 mod/base/관계 DB 있음. KR78페이지는 별도 JSON/분류별 한국어 문서. `--modifiers`; `--korean-pages`의 이름/효과/출처 행/제작 아이템 검색. KR 자료 DB 미병합|구조화·한국어 출처 행 조회 마감. 한국어 문장별 stat 대응, 영어 페이지 전수, ID 없는 행 연결, required_level/가중치 의미는 미확정. 관계 미관측≠적용 불가|[구조화 조회](../docs/modifier_reference/REPORT.md), [KR JSON](../derived/modifier_pages/normalized.json), [KR 보고](../docs/modifier_pages/REPORT.md)|
|Classes|공식 F classes12출처 레코드. KR 기본 트리 원문에도 classes12 있음. 플레이 가능 클래스 수가 아님|공식 원본·JSON·한국어 개요/CLI `--character` 있음. KR 클래스 이름은 트리 원문에 있으나 클래스 소개·한글 별명 전수 조회층으로 정리되지는 않음. 공식 신규자료 DB 미병합|저장 Character 조회 마감. 클래스 전체 게임 특성/사용 가능성 인증은 별개|[공식 스키마](../docs/character_system/SCHEMA.md), [공식 JSON](../derived/character_system/normalized.json), [조회](../docs/character_lookup/REPORT.md)|
|Ascendancy|공식 중첩 전직25/ascendancyId 있는 nodes669(미선언 포함). KR 기본 트리 중첩37선언은 F25와 같지 않음. 한국어 상세 index209행→원래212페이지/211표현/273팝업, 보강10페이지/30표현/34팝업. 동일 게임 노드 수로 합산 금지|F EN 원본/JSON와 KR L 상세 원본/JSON·한국어 문서·`--character`. 본 효과/추가팝업/page_context 분리. 신규 DB 미병합|공통 정규화·저장 조회·Abyssal 부모16 URL 보강 마감. 보강 공식 미대응5표현·귀속 미확정6페이지. 영어 상세 미수집과 효과/버전 동일성 미확정 유지|[전직 상세](../docs/ascendancy_details/REPORT.md), [보강](../docs/abyssal_supplement/REPORT.md), [공식 JSON](../derived/character_system/normalized.json)|
|Passive Tree|F nodes5,153=일반4,483+전직669+root1, groups1,623/edges6,076/skillOverrides80/jewelSlots31. KR 기본 트리5,153행: 일반 한국어 이름4,482행/효과4,113행. 공식 식별 후보5,152, 대체공간 후보0|원본·공식/KR 별도 JSON·한국어 색인. `--character` 이름/ID/stats/종류 및 `--character-neighbors`; `--korean-passives`. DB는 과거 B notable982/keystone33 전용 표가 있고 신규 트리 미병합|공식 정규화·표시문구/종류·KR 기본자료·1단계 조회 마감. 한국어 별도 대체 레이어 미확보, Druid 참조55194/19680 미해결. 빈 값/미사용 의미·문장별 효과 대응 미확정|[공식 보고](../docs/character_system/REPORT.md), [KR 보고](../docs/korean_passives/REPORT.md), [1단계 마감](../docs/character_neighbors/REPORT.md)|
|Base Items|RePoE EN L5,496 Metadata 레코드(사용 item_class91/사전118); B1,715행. KR Items는 분류 인덱스. 고유 상세 보충의 베이스 페이지8개만 별도 확보|원본JSON·DB repoe_base_items5,496 및 entities.bases1,715. B 영문 목록문서 있음. `--modifiers --base-id/--item-class`는 mod관계 조회; 일반 `--dataset bases`는 B 검색. KR 개별 베이스 전수 상세/전용 조회 없음|마감된 독립 base 상세 단계 없음. 한국어 이름·기본 수치·요구사항·베이스별 출처 연결이 주요 자료 공백. Modifiers class 페이지는 모든 base 상세가 아님|[베이스 원본](../raw/repoe/base_items.min.json), [기존 재고](../docs/modifier_inventory/REPORT.md), [추가 베이스8의 한계](../collections/poe2db_unique_details/REPORT.md)|
|Runes/Soul Cores 등 소켓 아이템|B283=Rune213+SoulCore34+Idol31+AbyssalEye4+Mist1. 별도 RePoE L augments313 Metadata 원문 확보. KR Modifier socketable5,051/bonded3,907행은 페이지별 출처 중복. 대표 item 페이지6, 파일럿 augment2항목|B 원본·DB283·영문 중심 문서/일반 `--dataset runes`. L313은 별도 JSON·색인·`--augments` 제공: 영문313, 한국어 연결2항목/98출처행, 미연결311. 독립 검토 완료·이번 범위 마감. KR class별 효과는 `--modifiers --korean-pages`에서 가능|저장 augment313 전체 정리·최소 조회는 독립 검토로 마감. 전수 한국어 확보·게임 인증은 아님. 전체 일반/Bonded·target/stat 읽기층 제공. 한국어 연결 근거311항목 미확보, 문장별 효과 대응 미확정. 원시 수치 배열은 export에 없음|[대표 조사](../research/modifier_source_probe/REPORT.md), [313 원문](../research/modifier_source_probe/sources/a17f3a4f283e71aa.bin), [전체 조회 구현](../docs/augment_reference/REPORT.md), [파일럿](../research/modifier_normalization_pilot/REPORT.md)|
|Essence/Alloy|RePoE generation essence117 mod. KR essence1,935+perfect_essence516 출처 행; Essence 관계2,220/Alloy231. 대표 아이템 한·영 페이지와 명시 Code 파일럿 있음|mod 원본/JSON/DB, KR 출처행 JSON/한국어 분류문서/Modifiers 조회 있음. 별도 Essence 아이템 목록·상세 전수 여부는 이번에 확정하지 않음|같은 행의 제작 아이템·Code/class 관계는 이용 가능. `essences.min.json` 과거404 그대로이나 대체 관계 자료는 확보됨. 개별 아이템 전수 상세·공식 버전 연결과는 구분|[KR 스키마](../docs/modifier_pages/SCHEMA.md), [파일럿](../research/modifier_normalization_pilot/SCHEMA.md), [조사 manifest](../research/modifier_source_probe/manifest.json)|
|Corruptions|B200출처 행/127 ID, RePoE corrupted126 mod. KR corrupted610/corruption_upgrade1,040행은 다른 단위/출처|별도 정규화200행과 한국어 class별 조회 있음. **DB entities.corruptions6은 wrapper**이며 항목6개가 아님. DB를 고치지 않고 별도 JSON을 사용|복원/조회는 Modifiers 마감에 포함. 고유 변환 결과 B null, 버전/효과/적용 규칙은 미확정|[복원 보고](../docs/modifier_reference/REPORT.md), [B 원본](../raw/gemling_table/corruptions.json)|
|Jewels|B regular_bases9/unique_jewels7/cluster3/ crafted_mods377, timeless는3필드 객체. KR mod 페이지 및 고유 주얼은 각 기존 분야에 포함|원본 있음. **DB entities.jewels7과 JEWELS.md는 최상위 wrapper**로 실제7주얼 조회가 아님. 전용 통합 조회/유효한 한국어 주얼 대장 없음|자료 미확보와 importer/표시 미정리 공백이 함께 있음. 고유/Modifiers 일부 조회를 전체 주얼 구축으로 보지 않음|[B 원본](../raw/gemling_table/jewels.json), [현재 문서](JEWELS.md), [DB 스키마](../SCHEMA.md)|
|Weapon-skill metadata|B skills394 키별 무기/방패 요구 관련 원문|raw JSON 있음. **DB entities.weapon_skills5는 wrapper**. 전용 메타데이터 조회·한국어 문서 없음. 젬 조회의 요구사항과 별도|기존 원문을 출처별로 찾아 읽는 정리 부족. B 무기 조건을 live 젬 조건으로 자동 채울 수 없음|[B 원본](../raw/gemling_table/weapon_skills.json), [importer](../scripts/sync_and_build.py)|
|Patch/번역 보조층|공식 패치 delta의 new_soul_cores17명+changes23행, DB patch_delta40. 별도 EN stat 번역10,759객체/handler74 원문 확보; 파일럿 번역5객체|공식 HTML1파일·patch JSON/DB/한국어 문서. 번역 원문은 연구경로 JSON 응답이며 한국어 번역표/전수 조회 엔진은 없음|기재 delta 보존과 전체 레코드에 대한 패치 인증은 다름. 다음 패치/핫픽스 자동 반영 없음. EN 번역 확보를 KR 문장별 대응 확보로 간주하지 않음|[패치](../patches/patch_0_5_5_delta.json), [번역 조사](../research/modifier_source_probe/REPORT.md)|

### Enchantments 저장 관측과 최신 범위 제안

2026-09-19 [대표 출처 조사](../research/enchantment_scope_probe/REPORT.md)에서 공식 PoE2 타락 enchantment 용례 및 새 대표 원본6응답을 확보했다. 초기 독립 용어 의도는 여전히 확인 불가다. 타락은 기존 분야 참조, 목걸이/지도 주입은 관련 분류, 주얼 liquid 제작·augment·Essence는 별도 분류 유지 제안이다. 아래 집계는 저장 관측이며 전수 외연이 아니다.

`derived/modifier_pages/normalized.json`의 78페이지에 category `enchant`가 각각 있으나 행 참조가 모두 빈 배열이었다. 실제 행 24,428개 중 enchant 행은 0이다. RePoE `mods.min.json`의 generation_type에도 `enchantment`는 없다. 한편 `liquid`96행은 Diamond/Emerald/Ruby/Sapphire와 Time-Lost 대응 8페이지의 제작 표현이다. 예: `/liquid/0`의 `Code=CraftedJewelMaximumChaosResistance`, ‘농축된 액체 고립’ 링크와 한국어 효과가 같은 행에 있다. 이것은 해당 기재 사실이며 Enchantments 전체와의 동치 근거가 아니다.

generation=instilled10은 실제 area domain의 지도 효과 레코드이며, 이름에 Enchant를 포함하는 ID 중에도 suffix/item, unique/chest·area 등이 섞인다. 따라서 keyword hit 수·빈 category·룬/에센스 이름을 Enchantments 확보 수로 사용하지 않았다. **독립 분야의 게임상 외연과 누락 규모는 판단 미완료**, 기존 확인 범위의 빈 원문과 일부 관련 표현 확보는 확인됨으로 구분한다.

## 과거 설명과 현재 산출물의 차이

- 이 표의 이전 `sync required`는 과거 설명이다. 초기 manifest는35요청 중32성공/3실패이며, raw·DB가 이미 존재한다.
- 초기 `stat_translations.min.json`, `stats.min.json`, `essences.min.json` 404는 그대로다. 그러나 이후 다른 경로의 EN 번역10,759·augments313과 한국어 Essence 관계를 확보했다. ‘대체 출처 전혀 없음’은 현재 사실이 아니다. 반대로 공개 한국어 번역표 확보로도 볼 수 없다.
- 고유 상세/Supported By 수집 REPORT 첫머리의 ‘조회 통합 없음’, Modifiers 과거 조사/정규화의 ‘조회 없음’은 단계 당시 설명이다. 최신 STATUS·조회 코드에는 각 명시 옵션이 있다. DB 미병합은 유지된다.
- 공식 패시브 효과 검색·한국어 기초자료·1단계 조회는 마감됐지만, 전직 모든 언어/대체 레이어/게임 규칙 완성은 아니다. KR 기본 트리 classes12/전직 선언37과 공식12/25의 차이도 버전 동일성 인증을 막는 출처 차이이며 임의 병합하지 않는다.
- SQLite 범용 entities의 wrapper 수를 실항목 수로 읽지 않는다. Corruptions는 별도 복원됐지만 Jewels·weapon_skills는 해당 조회층 공백이 남았다. passive_notables982/passive_keystones33의 별도 표와 잘못된 범용 wrapper는 구분한다.

## 남은 작업의 네 종류

|종류|확인된 남은 항목|판단 미완료와의 구분|
|---|---|---|
|자료 미확보|한국어 별도 skillOverrides 레이어, 개별 베이스 한국어 상세 전수, 일반 mod의 한국어 문장↔내부 stat 전수 대응 원문, augment 원시 수치 배열, 원래 미수집 영어 상세|Enchantments 전체 범위·외부 출처 존재 여부, Essence/Rune 모든 상세 페이지 확보율은 이번 로컬 확인만으로 확정하지 않음. ‘게임상 없음’이라고 쓰지 않음|
|정리·조회 미제공|B 주얼의 실제 하위 항목과 weapon_skills394의 읽기층, 베이스 자체 전용 조회·한국어 연결. 클래스 KR 원문12도 독립 정리 미흡|자료가 없어서 막힌 경우와 기존 wrapper/빈 요약 문서 때문에 읽기 어려운 경우를 구분. 모든 분야 SQLite 추가가 해법은 아님|
|검증·해석 한계|live 버전 인증·언어/문장별 효과 대응·고유 표현 동일성/계산 조건·required_level/weight 해석·인게임 지원/배분 규칙. 전직 보강5미대응/6페이지 귀속 미확정 및 공식 미해결 참조|미확정 상태를 보존한 기초 조회의 마감을 자동으로 다시 열지 않는다. 식별자 후보를 효과 인증으로 승격하지 않음|
|선택적 확장|최단 경로·포인트·대체 적용 트리·빌드 평가·제작 확률/데미지 계산·패치 자동 갱신|기초 자료 확보/출처 추적과 별도 프로젝트 범위. 새 수집분을 별도 snapshot으로 추가하는 현 구조는 유지 가능|

## 다음 작업 우선순위 — 제안만, 착수하지 않음

1. **Enchantments 범위·출처 대표 조사 — 2026-09-19 조사 완료, 분류 제안 제시.** 아래는 선정 당시 제안이다. 현재 결과와 다음 한 작업(저장 목걸이 주입 레시피 정리)은 [조사 보고](../research/enchantment_scope_probe/REPORT.md)를 따른다. 빠진 것은 독립 분야 정의와 실제 항목 원문 경로다. “어떤 부여 계통이 저장됐고 어떤 항목을 더 확보해야 하나?”에 답하도록, 현재 빈 enchant/실제 liquid·socketable·essence와의 차이를 먼저 정리한다. 기존 저장 HTML/JSON을 재사용하고 필요한 경우에만 후속 공개 출처 대표 조사 제안. **마감선:** 포함/제외 기준·실제 근거가 있는 대표 항목/필드·수집 후보 또는 근거 부족 목록을 갖춘 대장. 전수 수집/게임 적용 인증은 이 단위에 포함하지 않는다.
2. **Rune/Soul Core 등 augment313의 저장 자료 정리·최소 조회 — 이후 독립 검토 완료·이번 범위 마감.** 아래는 선정 당시 제안이며, 현재 결과는 [구현 보고](../docs/augment_reference/REPORT.md)를 따른다. 현재 빠진 것은 전체 Metadata별 일반/Bonded·category/target/stat의 읽기층이다. “이 소켓 아이템은 어느 대상에 어떤 문구가 기재돼 있는가?”에 답할 수 있다. 기존313원문·파일럿2항목·KR class행을 우선 재사용하며 이름·Metadata 대응이 없는 항목은 미확정으로 남긴다. 새 수집을 선행 조건으로 삼지 않는다. **마감선:**313출처 레코드 보존, 아이템ID/확보된 이름 검색, 원문 조건·출처·상태 표시와 대표 대조. 원시 수치 역산/인게임 검증 제외.
3. **Base Items 한국어 기초 레퍼런스의 첫 수집·조회 범위.** 원래5,496 Metadata는 있으나 KR 상세 전수와 독립 조회가 없다. “이 베이스의 이름·기본 수치·요구사항·기재 mod 관계는?”에 답할 수 있게 한다. 기존 RePoE/B/베이스 대표8페이지/Items 인덱스 재사용, 한국어 상세는 새 공개 일괄 출처 여부를 먼저 조사해야 한다. **마감선:**우선 선택한 한 장비 분류의 실제 후보와 확보/실패 목록, 기본/표시값·요구사항·출처 구분, 최소 이름/ID 조회. 다른 분류 전수는 후속으로 명시한다.

## 기존 전체 완료 기준과 이번 판단

전체 완료 기준은 **없지 않다**. [AUDIT_20260908.md §6](../AUDIT_20260908.md#6-다음-완성-단계)는 v1.0 COMPLETE 조건으로 젬 상세, 고유 baseline/live 의미론적 diff, item class별 base 상세, Modifier 양언어 색인, 누락 출처 처리, 최종 cardinality/orphan/duplicate/FK 및 integrity audit를 열거한다. [STATUS](../STATUS.md)의 오래된 열린 항목도 당시 목록이다.

이 기준은 이후의 분야별 저장 자료 마감·공식 Character 추가를 반영한 최신 ‘기초 코퍼스 1차 완료’ 합의와 동일하다고 볼 수 없다. 이번에 기준을 삭제하거나 임의로 새 완료 기준을 확정하지 않는다. 자료 구축·저장 조회 마감과 버전/게임 검증을 분리한 최신 목적에 맞춰, 다음 범위 선택 시 역사적 v1.0 기준의 유지/조정 여부를 별도로 합의할 필요가 있다. **전체 AUDITED_PARTIAL 유지**.

## 이번 확인 방법과 변경 범위

기존 분야별 REPORT/SCHEMA·manifest를 읽고 실제 JSON의 최상위/출처 배열·category·식별자 단위를 집계했다. SQLite는 `file:...sqlite?mode=ro`로 열어 테이블 count 및 dataset별 수만 확인했다. Python은 `-X utf8 -B`를 사용했으며 검증기/수집기/조회 CLI를 재실행하지 않았다. 저장 파일 수로 본문 확보를 단정하지 않고, 연구 원문의403 응답7개는 접근 실패로 구분했다. 전체 재파싱·무결성 재감사·새 웹 조사는 하지 않았다.

변경은 기존 `human_corpus/SOURCE_INDEX.md` 현황표와 `STATUS.md`의 안내 링크뿐이다. 원본·collection·정규화·DB·코드·과거 검토 증거는 변경하지 않았다. 새 구현/수집 후보는 위 제안이며 작업을 시작하지 않았다.

### 저장 augment 단계 마감 반영

사용자 전달 독립 판정(현재 활용을 막는 누락·오연결·표시 오류 없음)을 반영했다. 독립 CLI 20회·최종 검사 exit 0 및 보호221파일/DB·검토 전후5,388파일 불변 보고는 기존 자체 검증과 구분한다. 증거26파일의 원본/사본11,415,390바이트·SHA-256 일치 및 외부 검사 page ID/source ID 수정 이력은 [마감 보고](../docs/augment_reference/REPORT.md#독립-검토-결과와-이번-범위-마감)에 기록했다. 이번에는 문서·증거 보존만 수행했다. 한국어 미연결311항목·원시 수치 배열·문장별 대응·버전/게임 적용 인증의 공백 및 AUDITED_PARTIAL은 유지한다.

### 2026-09-19 저장 목걸이 주입 레시피 최소 조회

[독립 검토 완료·이번 범위 마감](../docs/liquid_recipes/REPORT.md). 한국어 저장목록의 Passives875/Only Passives17을 별도892출처 행으로 보존하고 `--liquid-recipes` 이름·URL·행ID 조회를 추가했다. 지도 instilled·주얼 liquid·augment와 다른 관계다. 미해석0행, 전892행 결과 페이지 링크 수준이며 공식 노드 연결은 추정하지 않았다. 한국어 효과·재료 중복/순서는 해당 카드 근거이고 버전·게임 적용 인증이 아니다. Enchantments 분류 확정이나 전체 완료 선언 없이 AUDITED_PARTIAL 유지. 기존 위 범위 조사·후속 제안은 당시 기록으로 보존한다.


목걸이 주입 단계의 사용자 전달 독립 검토는 892카드·1,621효과·4property와 전 카드 display_index/DOM 순서·중복 분리·표시 한계를 확인했으며, 외부 검사 exit0 및 CLI18회 본문 확인을 보고했다. 독립 증거23파일·3,016,706바이트의 원본/사본 SHA-256 일치 및 검토 전후5,451파일 불변 보고의 출처는 [마감 기록](../docs/liquid_recipes/REPORT.md#독립-검토-결과와-이번-범위-마감)에 구분했다. 기존 자체16회 검사와 개발 중 검사 오류·생산 display_index 수정 기록은 유지한다. 공식 노드·재료 Metadata 연결, 카드 밖 상세, 게임 적용·버전 동일성은 미완료다. 문서·증거 보존만 수행했으며 AUDITED_PARTIAL과 전체 완료 기준은 변경하지 않았다.

### 2026-09-19 Base Items 확보 경로 조사 반영

[대표 조사·한손 철퇴 후보](../research/base_source_probe/REPORT.md)를 추가했다. 기존 영어 베이스8페이지에 더해 한국어 대표3상세를 별도 조사 경로에 확보했으며, 기존 class HTML에 한국어 베이스 카드가 있음을 확인했다. 위 ‘한국어 전수 상세/전용 조회 없음’은 유지하되 ‘베이스8페이지만 확보’는 조사 전 상태다. 실제 참조 자동완성 JSON은403; 전체 수치·Metadata 일괄 export는 미확인이다. 첫 범위는 한손 철퇴44카드/36URL 제안이며 수집·조회 구현은 아직 미착수다. 원문 수치 조건·공식 이름/버전 동일성·게임 적용은 미확정, AUDITED_PARTIAL 및 전체 완료 기준 유지.

### 2026-09-19 한손 철퇴 한국어 기초 조회

[구현·자체 검증 완료·독립 검토 대기](../docs/mace_bases/REPORT.md). 기존 위 Base Items 전용조회 미제공은 조사 당시 설명이다. 현재 한손 철퇴에 한해 --mace-bases 제공: 목록44카드·36URL·상세베이스44표현/관련패시브1·명시Metadata44후보를 별도 단위로 보존. 재사용1/신규35/실패0. 페이지 수준 후보이며 표현 동일성·조건/수치·버전/게임 적용을 인증하지 않는다. 다른 장비 분류 한국어 상세/조회는 후속이며 전체AUDITED_PARTIAL 유지.

## 한손 철퇴 표 경계 보완 상태

독립 검토 결함 발견 후 19페이지·29표·157행을 보완했다. **보완·자체 검증 완료·관련 범위 독립 재검토 대기**, 마감 보류·AUDITED_PARTIAL 유지. 최초 자체 PASS의 th 누락/행 미검증 공백과 원본 독립 증거는 docs/mace_bases/REPORT.md에 보존했다. 최신 조회 예시는 docs/mace_bases/table_fix/after/이며 기존 evidence/는 수정 전 기록이다.

## 2026-09-19 Base Items 한국어 통합 조회 최신 범위

[구현·자체 검증 완료·독립 검토 대기](../docs/base_items/REPORT.md). 위 조사 당시 ‘한국어 베이스 전용 조회 없음/한손 철퇴만 조회’는 현재 상태를 대신하지 않는다. 포함36분류의 기초1,747카드+관련33카드, 상세1,703URL, 베이스1,754표현·관련53표현과 명시Metadata1,762페이지 후보를 확보했다. 목록/상세 전체116재사용·1,646신규, 실패·미처리0. [분류별 경계·처리 상태](../docs/base_items/INDEX.md)와 --base-items 통합 조회를 제공한다.

본 베이스의 Stats 직계 미분류0, 관련 원문34블록은 미분류 상태와 원문을 유지한다. 별도 범위 판단 필요14링크는 미집계이며 해당 계통의 자료 부재를 뜻하지 않는다. 주얼은 기초 목록/상세와 기존 mod·baseline/고유 분야를 구분하고, Augment 관련 참조는 원래 영역을 보존한다. 전체AUDITED_PARTIAL 유지, DB 병합·게임/버전/표현 동일성 인증·전체 완료 기준 변경 없음. 한손 철퇴 독립 마감과 이번 확장 자체 검증을 구분한다.
