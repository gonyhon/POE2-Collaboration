# Modifiers 한국어·특수 계통 대표 출처 조사

**AUDITED_PARTIAL. 완료 범위는 대표 출처의 구조·연결 근거 조사다.** 전수 페이지 수집, 기존 조회 통합, 정규화/색인/DB 변경은 하지 않았다. 기존 저장 자료 기반 조회의 검토 완료 범위를 [STATUS](../../STATUS.md)에 반영했다. [기존 조사](../../docs/modifier_inventory/REPORT.md), [조회 구현 및 원문 이름 수정 검증](../../docs/modifier_reference/REPORT.md)은 별도 단계로 유지한다.

## 실제 확인 범위와 증거

새 요청 **35건: HTTP 200 28건, HTTP 403 7건**. 일반 mod의 CDN hover 7건이 접근 거부되어 본문을 mod 상세로 읽지 않았다. 우회·재시도하지 않았다. 기존 404 세 경로를 재요청하거나 유효 경로라고 가정하지 않았다. 요청 URL·최종 URL·UTC 시각·상태·바이트 수·SHA-256은 [manifest.json](manifest.json), 받은 바이트는 `sources/*.bin`에 있다. `.bin`은 수신 HTML/JSON/Python/Markdown 원문 바이트이며 Content-Type은 manifest에 보존했다.

수집 시각은 **2026-09-12 13:15:29–13:20:05 UTC**이다. 새 live는 모두 `version_unconfirmed`. RePoE 인덱스에는 `PoE2 version 4.5.5.2`가 표시되어 있으나 이를 0.5.5로 변환하거나 개별 export의 버전 인증으로 쓰지 않았다. 저장된 과거 snapshot 및 0.5 baseline과도 합치지 않는다. 저장소 master 코드와 export가 같은 생성 커밋이라는 증거는 미확보다. GitHub API 응답은 코드 파일별 blob SHA도 보존한다.

대표 파일로 Rings 한국어/영어, Essence/Rune/Soul Core/Corrupted 탐색 페이지, 하위 육신의 에센스·철 룬·퀴폴라틀의 흐름의 영혼 핵의 양 언어 상세를 확인했다. RePoE는 실제 인덱스에서 연결된 번역 파일·augments·stats_by_file·stat_value_handlers와 저장소 목록·생성 코드를 조사했다. 구조화 export는 파일 단위 그대로 저장했지만, 모든 항목을 페이지별 수집·대응 확정한 것은 아니다.

구조·대표 원문·원본 pointer 및 연결 상태는 [evidence.json](evidence.json)에 있다. HTML은 UTF-8 문자열의 character_offset 또는 table_index, 내장 JSON은 `new ModsView(...)` 아래 pointer로 찾는다. 해당 위치는 원문을 추적하는 위치이며 게임 내부 ID가 아니다.

## 기존 자료에서 가능한 것

raw 재검산 결과 mod 16,784, generation_type=essence 117, is_essence_only=true 44다. 두 Essence 필드는 같은 분류가 아니다. `raw/repoe/mods.min.json#/<ID>/stats`는 내부 stat·범위, `/text`는 영어 효과를 함께 보존하지만 문장별 번역 규칙은 아니다.

`raw/gemling_table/runes.json#/items`는 실제 283행(Rune 213, SoulCore 34, Idol 31, AbyssalEye 4, CongealedMist 1)이다. 슬롯별 영어 문구와 0.5 버전은 있으나 item Metadata/mod ID 연결은 없다. 철 룬은 `/items/91`, 퀴폴라틀의 흐름의 영혼 핵 후보는 `/items/200`에 있다. 이름 및 문구가 같다는 이유로 새 live와 자동 연결하지 않는다.

Corruptions는 `raw/gemling_table/corruptions.json#/by_item_class`의 200행/127 ID를 유지한다. 기존 별도 정규화는 이미 이 행들을 복원했으나 DB wrapper 6행은 고치지 않았다. baseline class 관계는 `/notes`에 명시된 양수 weight tag 분류 결과다. 새 사이트의 class 목록과 같은 의미로 합치지 않는다.

기존 한국어 `raw/poe2db_kr/modifiers.html`에는 `new ModsView(`와 `Strength1`이 없었다. 기존 번역/stat/essences raw 파일은 미확보이며 과거 manifest의 404가 현재 존재 여부를 입증하지는 않는다. 기존 자료만으로 일반 mod의 한국어 문구를 전수 확정하거나 Essence 아이템→mod 관계를 복원할 수는 없다.

## 세 관계를 분리한 대표 결과

| 분야·선정 이유 | 실제 확보 필드와 근거 | 연결 상태·남겨둘 공백 |
|---|---|---|
| 일반 접미: 힘, 동일 이름 중복 위험 | [Rings 한국어](https://poe2db.tw/kr/Rings#ModifiersCalc) `ModsView/normal/0`의 한국어 name·효과·Level·family·generation·spawn 태그와 hover URL. 영어 페이지도 실제 언어 링크로 접근 | 한국어와 영어의 같은 순번은 **후보**. CDN hover 403으로 이 행의 내부 mod ID를 확인하지 못함. 영어 이름의 로컬 후보는 Strength1·HandWrapsStrength1 모두 유지 |
| 일반 접두: 생명력 및 명시 ID 예외 | `normal/63`의 생명력 문구, `normal/84`의 `hover=?s=Data%5CMods%2FIncreasedEvasionRating2` | 후자는 한국어 문구→명시 ID 문자열→로컬 레코드 연결 근거가 있음. 영어 동순번은 직접 ID가 없어 언어 대응 미확정. Level을 착용/생성 레벨로 해석하지 않음 |
| 복수 stat: 공격 물리 피해 | `normal/92`는 최소·최대 피해를 포함한 문구. 영어 이름으로 찾은 AddedPhysicalDamage1 등의 후보는 `name_only_candidate_records`에 원래 stats 배열과 함께 보존 | 후보가 여러 개다. 두 수치가 비슷하거나 순서가 같다는 이유로 일반/무기 로컬/양손 등의 mod를 합치지 않음. 한국어 문장→개별 stat의 확정 규칙은 미확보 |
| Essence: 아이템이 일반 mod를 부여하는 사례 | `ModsView/essence/0`: 실제 아이템 href, `Code=IncreasedLife2`, 한국어/영어 효과, ring 맥락, spawn 태그, reqlvl. [하위 육신의 에센스](https://poe2db.tw/kr/Lesser_Essence_of_the_Body) 상세의 Type=Metadata와 Class/Modifier/Pre-Suf/Required Level 표 | 양 언어 Code가 직접 일치. **아이템→해당 class의 부여 mod** 관계는 사이트 기재 수준에서 확보. 일반 접두 ID이므로 generation=essence 필터만으로는 이 관계를 만들 수 없음. 가격·DropChance를 확률로 쓰지 않음 |
| Rune: 일반 효과/Bonded 분리 | [철 룬](https://poe2db.tw/kr/Iron_Rune)의 양 언어 링크·Type=`Metadata/Items/SoulCores/RuneEnhance`·적용 슬롯·원문. `augments`의 같은 Metadata 키에서 category/target/stats/stat_text 및 bonded_stats/bonded_stat_text 확보 | 사이트 양 언어는 링크+동일 Metadata 근거. export와는 Metadata 문자열 연결이며 동일 버전·효과 인증은 아님. **아이템→stat**이며 mod ID 관계는 미확보. 일반/Bonded 문구를 합치지 않음 |
| Soul Core: 한 대상에 복수 효과 | [퀴폴라틀의 흐름의 영혼 핵](https://poe2db.tw/kr/Quipolatls_Soul_Core_of_Flow), Type=`Metadata/Items/SoulCores/SoulCoreSpecial5`. augments의 Helmet category에 `skill_effect_duration_+%`, `base_cooldown_speed_+%`, target·영어 문구·limit·required_level | 2개 stat와 효과가 같은 category에 기재됨. 한국어 각 문장과 stat를 배열 순서만으로 1:1 확정하지 않음. `limit` 보존, mod ID로 변환하지 않음 |
| Corruption: 명시 ID 및 baseline 분리 | `ModsView/corrupted/0`의 `CorruptionIncreasedMana1`은 Name 필드와 한국어 hover query에 직접 기재. 영어 corrupted 행의 동일 내부 ID Name·문구도 보존 | 한국어/영어/로컬의 **ID 문자열 연결** 가능. 기존 0.5 class 관계와 live 반지 목록을 동일 효과·버전·인게임 결과로 확정하지 않음. Corrupted 탐색 페이지의 관련 고유/스킬 언급은 mod 목록에 포함하지 않음 |

`ModsView.Name`을 항상 mod ID나 접두·접미 이름으로 처리하면 안 된다. normal에서는 표시 이름, corrupted에서는 내부 ID, essence에서는 제작 아이템 HTML인 사례를 직접 확인했다. `Code`, query의 `Data\Mods/<ID>`, 분류별 필드 의미를 함께 보존해야 한다.

## 구조화 자료가 채우는 공백과 한계

[현재 RePoE 파일 목록](https://repoe-fork.github.io/poe2/)에 `stat_translations/`, `stats_by_file.min.json`, `stat_value_handlers.min.json`, `augments.min.json`이 실제로 연결되어 있다. 과거 flat `stat_translations.min.json`, `stats.min.json`, `essences.min.json`은 이 인덱스 목록에서 확인되지 않았다. README가 stats·essences를 설명한다는 이유로 현재 PoE2 export 파일이 존재한다고 판단하지 않는다.

- [stat_descriptions.min.json](https://repoe-fork.github.io/poe2/stat_translations/stat_descriptions.min.json): 실제 10,759개 번역 객체, 모두 English를 제공하고 Korean 키는 없다. `ids`, `condition`, `format`, `index_handlers`, `string`으로 내부 stat→영어 템플릿을 명시한다. additional_strength 대표를 원문 pointer와 저장했다. 일부 trade_stats(292객체)도 있으나 이를 mod ID로 취급하지 않는다.
- `stats_by_file.min.json`: 26,184개 템플릿 키, `files/generated_name/tokens` 구조. 숫자 토큰의 stat ID와 handler로 문구와 내부 stat를 연결한다. **stat ID 사전 stats.json의 대체품은 아니다.** generated_name은 mod ID가 아니다.
- `stat_value_handlers.min.json`: 74개 handler 정의. 단위 변환/배율/열거형을 구현할 때 필요하다. 이번에는 수치를 계산하거나 번역 엔진을 만들지 않았다.
- [augments.min.json](https://repoe-fork.github.io/poe2/augments.min.json): 313개 Metadata 항목(Rune 221, SoulCore 52, Idol 35, AbyssalEye 4, CongealedMist 1). item→category→target/stat를 직접 제공한다. 기존 283 baseline과 개수 차이를 신규/삭제로 읽지 않는다. 별도의 이름 사전 대조가 필요하며 한국어는 이 파일에서 확보되지 않는다.
- 실제 `parser/poe2/augments.py`는 SoulCores.dat64→BaseItemType 및 SoulCoreStats.dat64 관계를 읽는다. StatsValues/BondedStatsValues를 번역에 사용하지만 **export의 stats에는 id/local만 쓰고 원래 숫자 배열은 내보내지 않는다.** 따라서 표시 문구의 수치를 원본 stat 값으로 단정하거나 min/max를 새로 채우면 안 된다. 향후 원시 값이 필요한 경우 생성기/원본 테이블 출처 보강이 필요하다.
- 실제 stat 번역 생성기는 `self.language`를 사용한다. 한국어 생성 가능성의 코드 근거는 있지만, 이번에 확인한 공개 export에서 한국어 파일이나 한국어 생성 성공은 확인하지 못했다. 저장소의 오래된 문서 필드명과 현재 JSON의 단수 condition/format 차이도 있어 실제 스키마를 우선해야 한다.

따라서 **한국어 원문은 PoE2DB**, **내부 stat와 번역 규칙은 구조화 export**, **아이템→mod는 Essence의 명시 Code**, **Rune/Soul Core 아이템→stat는 augments**를 우선하는 조합이 적합하다. 모든 출처 사이에는 별도 버전·확정 상태가 필요하다.

## 전수 후보 생성 방법과 중복 범위

[candidates.json](candidates.json)은 Modifiers 원문에서 실제 `#ModifiersCalc` 링크를 추출한 **78개 요청 페이지 후보**와 출처 앵커 위치를 보존한다. 이번에는 Rings 한 분류만 대표 분석했다. 다른 class의 스키마·빈 목록·추출 성공률은 미확인이다.

1. 각 class 페이지의 언어 링크를 따르고 `ModsView` 원문을 별도 저장한다. class/category/언어/행 위치를 보존한 뒤 명시 ID를 해석한다. ID 없는 행은 candidate 상태로 남긴다. 같은 mod가 여러 class에 나타나는 것은 출처 관계 중복으로 유지한다.
2. Essence/Rune/Soul Core 색인의 **아이템 목록 컨테이너**를 먼저 구분하고 이미지/이름의 동일 href 요청만 중복 제거한다. 페이지 전체 링크를 아이템 목록으로 읽지 않는다. 실제 Type Metadata로 상세를 연결하고 동일 URL의 복수 팝업·조건을 남긴다.
3. Rune/Soul Core는 augments의 Metadata·category 및 일반/Bonded 관계를 기본으로 삼고 PoE2DB 언어 원문을 별도 연결한다. 슬롯 target이 문자열/배열 모두 가능함을 처리한다.
4. Corruption은 class별 corrupted 목록과 별도 corruption_upgrade 목록을 분리한다. 원본 0.5의 200행·127 ID 관계를 덮어쓰지 않는다. 목록 부재는 적용 불가가 아니다.

기존 mod의 영어/내부 stat와 새 자료의 일부 문구·ID는 중복된다. 이번에는 개별 확정 ID 및 대표 Metadata만 대조했으며 전수 일치율은 계산하지 않았다. 이름 유사도·같은 수치·같은 배열 순번은 후보 탐색에만 쓴다.

## 다음 구현 권고와 남길 공백

우선 별도 출처 레코드와 세 관계(언어 문구쌍, 문구↔stat, 아이템↔effect/mod)를 다른 타입으로 정규화하는 소규모 파일럿을 권고한다. 명시 ID가 있는 Essence·Corruption, Metadata가 있는 Rune/Soul Core를 먼저 처리하고, 일반 mod의 ID 미확정과 403 hover는 후속 확인 목록으로 유지한다. class별 필드 부재·접근 실패·파싱 미지원·연결 미확정을 구분해야 한다.

한국어 번역 전수표, 일반 mod의 ID 없는 한국어 행, 한국어 문장별 stat 대응, export와 사이트의 버전 동일성, augment 원시 숫자 배열, 제작 확률·인게임 적용 검증은 미완료다. 이번 조사에서 추정 번역이나 확률 계산은 추가하지 않았다.

## 실행과 원본 보존

실제 Python: `C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`.

대표 저장 명령(실제 실행, 종료 코드 0):

```powershell
& 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -X utf8 -B research/modifier_source_probe/probe.py https://poe2db.tw/kr/Modifiers https://repoe-fork.github.io/poe2/
```

추가 요청은 같은 fetch 함수로 명시한 대표 URL만 순차 실행했다. 모든 요청과 HTTP 결과는 manifest에 남겼다. HTTP 403은 함수가 기록하고 정상 종료하므로 Python 종료 코드 0을 수집 성공으로 집계하지 않는다. BeautifulSoup 탐색은 미설치로 종료 코드 1이었고, 패키지 설치 없이 표준 라이브러리로 분석했다.

최종 검산 명령:

```powershell
& 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -X utf8 -B research/modifier_source_probe/analyze.py
```

종료 코드 **0 / PASS**. 수신 35파일의 SHA-256·바이트 수, 대표 6개 Modifiers 행, 3개 아이템 양 언어의 실제 Metadata, 구조화 스키마 및 보호 해시를 검사했다. [validation.json](validation.json).

**기존 보호 파일 3,856개 SHA-256 전후 동일.** raw·baseline·DB·derived·collections·human_corpus·기존 research를 포함하고, 새 `research/modifier_source_probe/`만 제외했다. [작업 전](protected_before.json) · [작업 후](protected_after.json). 조회 코드·정규화·색인·기존 조회 산출물은 변경하지 않았다. 운영 코드를 변경하지 않아 기존 전체 validator는 이번 대표 조사에서 재실행하지 않았다.

변경은 STATUS.md와 이 별도 조사 디렉터리(원문·manifest·대표 분석·후보 목록·검산 스크립트·보고서)다.
