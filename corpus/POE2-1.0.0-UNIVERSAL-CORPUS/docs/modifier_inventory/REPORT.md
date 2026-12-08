# Modifiers 기존 자료 조사와 다음 조회 구현안

**AUDITED_PARTIAL · 현황 조사만 완료. 조회 구현·재수집·DB 변경 없음.** 기존 [MODIFIERS_OVERVIEW](../../human_corpus/MODIFIERS_OVERVIEW.md)를 출발점으로 [SOURCE_AUDIT](../../SOURCE_AUDIT.md), [2026-09-08 감사](../../AUDIT_20260908.md), 실제 raw·SQLite·importer를 대조했다. 기존 사람용 조회 산출물인 OVERVIEW는 보존하고 이번 상세 조사는 별도 문서에 기록한다.

## 재검산한 레코드 단위

| 자료 | 실제 개수 | 단위와 중복 |
|---|---:|---|
| RePoE mods | 16,784 | 최상위 mod ID별 레코드. SQLite modifiers의 raw_json과 전부 동일 |
| RePoE bases | 5,496 | Metadata base ID별 레코드. SQLite repoe_base_items와 전부 동일 |
| mods_by_base 원본 | 82 class 표시명 / 689 태그 묶음 | 각 묶음의 bases 배열 + generation/family/mod ID 트리 |
| 원본 mod leaf | 86,761 | 태그 묶음별 mod ID/value. 베이스별 확장 전 수 |
| DB mods_by_base | 345,389 | 묶음의 각 base × mod leaf. 원본 확장 결과와 멀티셋 전체 동일 |
| 실제 관계 대상 | mod 3,520 / base 2,068 | 16,784개 mod 또는 5,496개 base 전체의 관계가 있다는 뜻이 아님 |
| 태그 묶음의 base 소속 | 5,496 / 중복 0 | base는 모두 묶음에 있지만 148개 묶음의 mods는 빈 객체 |
| 관계 중복·고아 | 모두 0 | 전체 튜플 중복, base/mod 쌍 중복, 없는 mod/base ID 참조 없음 |

관계가 없는 base 3,428개, mod 13,264개를 적용 불가·삭제·미출시로 판정하지 않는다. 원본 mod에는 item 8,151뿐 아니라 monster 2,382, area 2,145 등 여러 domain이 있으며 16,784를 일반 제작 옵션 수로 사용하면 안 된다. generation type은 unique 10,447, prefix 2,767, suffix 2,458, corrupted 126, essence 117 등을 포함한다. 전체 분포는 [inventory.json](inventory.json)에 있다.

비어 있지 않은 name은 6,470개이고 같은 이름의 초과 레코드는 3,907개다. 비어 있지 않은 text는 13,364개이고 동일 문구 초과 레코드는 2,307개다. 이름·문구가 같아도 ID별 레코드를 유지해야 한다. name은 효과 문구가 아니라 접두·접미 등 명칭일 수 있다.

## 출처·버전·수집 시각

원문 URL·SHA-256·시각·실패 응답 기록은 [evidence.json의 sources](evidence.json)에 원래 manifest 값 그대로 보존했다. 아래 시각은 UTC다.

| 출처 | 수집 시각 (2026-09-08) | 버전 근거 |
|---|---|---|
| repoe-fork.github.io/poe2/mods.min.json | 04:55:05.239483 | 파일 내부 export 버전 없음. version_unconfirmed |
| 같은 endpoint의 mods_by_base.min.json | 04:55:05.829142 | 동일. 원본에 관계 트리가 존재한다는 근거 |
| base_items.min.json | 04:55:06.386702 | 동일. drop_level은 mod.required_level과 다른 필드 |
| item_classes.min.json / tags.min.json | 04:55:19.387223 / 19.640418 | 사전 키/표시명 자료. 현재 게임 적용 인증 아님 |
| poe2db.tw/kr/Modifiers | 04:55:29.439239 | 한국어 저장 페이지. version_unconfirmed |
| Gemling_Table runes.json | 04:55:01.555247 | 파일 version=0.5, source=repoe-fork/pob-data PoB export |
| Gemling_Table corruptions.json | 04:55:02.151548 | version=0.5, built_at=2026-06-09T14:07:14 (시간대 표기 없음) |

snapshot_manifest의 target=0.5.5는 수집 목표이며 export 내용 인증이 아니다. DB source_files의 patch_claim도 `0.5 baseline / live page depending on source`라는 포괄적 문구라 RePoE를 0.5 또는 0.5.5로 확정할 수 없다. Rune·Corruption baseline은 명시된 0.5로 별도 유지한다.

stat_translations.min.json, stats.min.json, essences.min.json은 manifest에서 404 실패이며 실제 raw 파일도 없다. SOURCE_AUDIT의 “구조화 출처 확인”을 해당 파일 확보 완료로 읽으면 안 된다.

## 필드별 확보와 위치

JSON 위치는 RFC 6901 pointer로 해석한다. minified 파일의 행 번호 대신 ID/pointer를 사용한다. SQLite는 각 테이블 PK와 원문 경로를 연결해야 한다.

| 정보 | 확보 상태 | 원문 위치 / 한계 |
|---|---|---|
| mod ID, generation type, domain, required_level | 16,784 모두 키/필드 보유 | raw/repoe/mods.min.json `/<mod ID>` 및 `/generation_type`, `/domain`, `/required_level`; DB modifiers 동일 컬럼 |
| groups | 16,784 필드 / 비어 있지 않은 16,728 | `/<ID>/groups`; DB groups_json. 빈 배열을 무제한 조합 가능으로 해석 금지 |
| 내부 stats와 min/max | 16,337 mod, stat 행 26,082 / 서로 다른 stat ID 5,371 | `/<ID>/stats/<순번>/{id,min,max}`. 모든 stat 행 min/max 있음. 단위·수식·증가/증폭 의미를 숫자만으로 확정하지 않음 |
| 영어 효과 text | 13,364 확보 / 3,420 필드 없음 | `/<ID>/text`, DB raw_json 내부. name과 구분. `[Strength|Strength]` 같은 링크 토큰 보존 필요 |
| 영어 text ↔ stat | mod 레코드 단위 동시 제공 | 특정 문장/숫자와 stat 각각의 변환식·번역 규칙은 별도 미확정. 다중 stat을 순서만으로 문장과 확정 연결하지 않음 |
| spawn_weights | 7,395 mod에 비어 있지 않은 배열, 총 17,058행 | `/<ID>/spawn_weights/<순번>/{tag,weight}`. 9,125행은 weight=0. 배열 순서는 DB에도 동일하게 보존 |
| 추가 조건 자료 | adds_tags, implicit_tags, is_essence_only, generation_weights, grants_effects | 전체 raw_json에 유지. generation_weights는 모두 빈 배열; grants_effects는 28개 mod에 존재. 비어 있음은 인게임 조건 없음의 증거가 아님 |
| base / item class | base Metadata와 item_class 키, tags | raw/repoe/base_items.min.json `/<base ID>`. 사용된 item_class 키 91개 모두 118개 item_classes 사전에 존재 |
| 관계 class 표시명 | 원본 82개 | mods_by_base class는 표시명, base.item_class는 내부 키. item_classes[key].name으로 대조 시 관계 345,389행 불일치 0 |
| 한국어 효과 ↔ mod ID | 전수 대응 미확보 | raw/poe2db_kr/modifiers.html에 한국어 인덱스/관련 문구가 있으나 전체 mod ID 번역 표가 아님 |

예: `mods.min.json#/Strength1`은 name=`of the Brute`, generation=`suffix`, domain=`item`, required_level=1, groups=[Strength], stat=`additional_strength` min=5/max=8, text=`+(5-8) to [Strength|Strength]`이다. spawn_weights는 ring부터 시작해 여러 tag를 거쳐 마지막 default=0인 순서가 보존된다. 이 순서에 “첫 일치 적용” 등 실행 규칙을 붙일 소스 코드는 로컬에서 확인하지 못했다. weight=1을 1% 또는 균등 확률로 읽지 않는다.

**required_level 의미는 미확정이다.** scripts/sync_and_build.py의 import_repoe_mods(424행 이후)는 이 값을 그대로 복사하며 착용 요구/생성 아이템 레벨 변환을 하지 않는다. 관계 leaf 값도 모든 행에서 해당 mod.required_level과 같다. 이것은 값 일치 근거이며 착용 요구 레벨인지 mod 생성 조건인지 입증하지 않는다. 조회 라벨은 당분간 “원본 required_level (의미 미확정)”으로 해야 한다.

## mod↔base 관계의 의미와 importer 한계

원본 `mods_by_base.min.json`의 경로는 `/<class 표시명>/<tag_group>/mods/<generation>/<family>/<mod ID>`이며 value는 level 값이다. 같은 tag_group의 `bases` 배열에 해당하는 각 Metadata를 붙이면 DB 튜플 `(item_class, tag_group, base_id, generation_type, mod_family, mod_id, required_level)`가 된다.

예: `/Hidden Items/one_hand_weapon,sword,default/mods/suffix/Strength/Strength1` 값 1과 같은 묶음의 `FourOneHandSwordGamble` base가 실제 DB 행과 일치한다. [evidence.json](evidence.json)에 원본 pointer와 base 목록을 저장했다.

따라서 **관계 집합은 저장 RePoE export에 기재돼 있고, DB 행 수는 묶음을 베이스별로 펼친 결과**다. 이번 감사가 spawn weights로 관계를 새로 추정한 것은 아니다. upstream export가 어떤 알고리즘으로 이 집합을 만들었는지, 현재 게임의 모든 조건을 반영했는지는 로컬에서 확인 불가다. `source_export_listed` 같은 관측 의미로 표시해야 한다.

현재 프로젝트의 Python 파일 검색에서 mods_by_base를 다운로드/검사하는 코드는 있지만 이 테이블을 재생성하는 importer는 찾지 못했다. 감사 기록은 v0.2에서 삽입했다고 설명한다. 본 조사에서는 독립적으로 원본을 펼쳐 DB와 일치함을 검증했으며, 다음 정규화 작업에서 이 읽기 전용 변환을 재현 가능한 모듈로 정리할 필요가 있다.

현재 `search_corpus.py --mods`는 ID·name·raw_json의 LIKE 검색과 raw_json 500자 축약 출력만 한다. 따라서 영어 효과/내부 stat 문자열도 검색은 가능하지만 상세 조건·순서·전체 출처를 읽기 좋게 보장하는 조회는 아니다. base/class 관계 필터와 명시적 버전 영역도 아직 없다.

## 한국어 원문과 특수 계통

`modifiers.html` 210행은 장비·특수 분류 탐색 링크다. 226/227/228행에 몬스터 5·지도 18·기타 12개 관련 표가 있으며 전체 tr은 헤더 포함 38개다. 나머지 젬·아이템·고유·Passive 언급을 mod 레코드로 집계하지 않는다. `Strength1`을 직접 식별하는 전수 한국어 대응 표는 확인하지 못했다. 모든 항목의 한국어/영어 stat 문구를 보장하려면 개별 속성부여 출처와 번역 정의가 필요하다.

- **Essence:** generation_type=essence 117개와 is_essence_only=true 44개는 서로 다른 분류 필드다. ID 이름만으로 합치지 않는다. 예시 `EssenceLocalRuneAndSoulCoreEffect1`은 이름에 Essence/Rune이 있지만 generation=suffix, is_essence_only=false다. essences 사전은 404이므로 실제 Essence 아이템→강제 mod 관계 전수 대응은 미확보다.
- **Rune 계통:** baseline runes.json은 283개 = Rune 213 + AbyssalEye 4 + SoulCore 34 + Idol 31 + CongealedMist 1. DB entities.runes도 283개지만 effects는 슬롯별 문구이고 RePoE mod ID 대응이 없다. RePoE mod ID에 rune 문자열이 있는 117개는 탐색 후보일 뿐 Rune 효과 관계로 확정하면 안 된다.
- **Corruption:** RePoE generation=corrupted 126개. 별도 0.5 corruptions.json은 34개 분류의 200행, 서로 다른 mod ID 127개이며 ID는 모두 현재 RePoE에 존재한다. ID 문자열 일치만 확인했으며 동일 버전·동일 효과 인증은 아니다.
- Corruptions `/notes`는 분류 소속을 PoB weightKey/weightVal에서 weight>0인 tag로 계산하고 default를 제외했다고 명시한다. 즉 이 baseline의 class 관계는 **출처 코드로 계산한 분류**다. Unknown(no active weight)에 13개 mod를 남겼다는 원문 설명을 보존해야 하며 이를 적용 불가로 바꾸지 않는다.
- `/unique_corruptions`는 null이며 notes는 해당 PoB export에서 고유 변환 결과를 도출할 수 없다고 설명한다. 게임상 고유 변환이 없다는 뜻은 아니다.
- **DB 공백:** entities.corruptions는 6행이다. generic importer(360–372행)는 by_item_class를 펼치지 않고 wrapper 최상위 키들을 레코드로 처리한다. 이를 6개 corruption이라고 표시하면 오류다. 이번에는 DB를 고치지 않았으며 후속 조회는 원본의 200개 행과 127 ID를 분리 읽어야 한다. 참고로 baseline bases는 1,715개이며 RePoE 5,496개와 단위·집합이 다르다.

## 다음 구현 범위 제안

1. **기존 자료만으로 구현 가능:** 기존 --mods를 확장해 정확한 mod ID·영어 효과/이름/내부 stat 검색, Metadata base ID 및 item_class 내부 키/표시명 조회, source-export-listed 관계와 필터 표시. mod 원문·stat min/max·가중치 순서·조건 필드·출처 pointer·수집 시각을 전부 표시한다. 같은 이름은 합치지 않는다. 관계 없음/자료 없음/연결 오류를 구분하고 확률·장착 가능성을 계산하지 않는다.
2. **별도 정규화 필요:** base/mod/출처의 안정적 식별자, 관계 source pointer와 family/generation/태그 묶음 유지, class 키와 표시명 연결, 영어 링크 토큰 표시, 빈 필드/해석 미지원 상태. Rune·Corruption 0.5는 별도 영역으로 읽고 wrapper 오집계를 피한다. 한국어 유사 문구는 후보로만 사용하고 stat-ID·버전 근거 없이 자동 연결하지 않는다.
3. **추가 출처 조사·수집 필요:** RePoE export 버전/생성 코드, required_level 및 spawn-weight 순서 해석의 정의, 누락된 stats/stat_translations/essences의 대체 출처, PoE2DB base/class별 상세 mod 표와 한국어 stat ID 대응, 특수 계통의 적용 조건. 대표 출처를 먼저 검증하고 전수 수집 여부는 후속 단계에서 정한다.

목표 UI는 mod ID·효과 검색 / base·class에 기재된 mod / 조건·수치·출처 확인이다. 이번에는 이 기능을 구현하거나 수집하지 않았다.

## 실행·보존

실제 명령:

```powershell
& 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -X utf8 -B scripts/audit_modifier_inventory.py
```

최종 종료 코드 **0**. mod/base raw_json, 투영 컬럼과 배열 순서, 관계 전체 멀티셋, 관련 manifest SHA-256 검사 PASS. SQLite는 `mode=ro`로 열었다. **3,854개 보호 파일 SHA-256 전후 동일**: raw·baseline·DB·derived·기존 collection·조회 산출물·연구 원본을 포함한다. [validation.json](validation.json), [작업 전 해시](protected_before.json), [작업 후 해시](protected_after.json).

변경은 STATUS.md와 이 조사 문서·근거 JSON, 신규 읽기 전용 감사 스크립트뿐이다. 기존 MODIFIERS_OVERVIEW 및 조회 산출물은 보존했다. 전체 상태는 AUDITED_PARTIAL이다.

## 후속 구현 상태

이 문서는 구현 전 조사 기록이다. 이후 원본을 보존한 별도 정규화·읽기 전용 `--modifiers` 조회를 구현했다. Corruptions 원본 200행/127 ID를 별도 복원했으며 운영 DB wrapper 6행은 수정하지 않았다. [구현·검증 보고](../modifier_reference/REPORT.md) · [조회 사용법](../modifier_reference/README.md). AUDITED_PARTIAL을 유지한다.
