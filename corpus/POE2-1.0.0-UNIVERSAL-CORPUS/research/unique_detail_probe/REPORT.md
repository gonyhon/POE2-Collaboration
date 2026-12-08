# 고유 아이템 상세 정보 보강 출처 조사

**AUDITED_PARTIAL · 대표 조사 완료. 전수 수집·DB 병합·기존 조회 자료 변경은 하지 않았다.** 새 live는 기존 snapshot 및 0.5.5와 동일하다고 가정하지 않는다.

## 실제 조사 범위와 저장

STATUS, 사전 고유 조사 보고서, 필드 복원 보고서 및 기존 목록 HTML·정규화 JSON·0.5 baseline·로컬 RePoE 베이스 자료를 확인했다. 기존 목록에는 493개 출처 행(445 일반+48 Cultivated), 445개 페이지 후보가 있다.

추가 확보는 **PoE2DB 15페이지**다: 고유 대표 6개 영문 페이지, 그 베이스 8개 페이지, Grand Spectrum 한국어 페이지 1개. 공식 패치노트 1개 URL의 직접 요청은 **403**으로 실패했고 오류 본문도 저장했다. 공식 문서의 영문명 일부는 브라우저에서 별도 확인했다.

응답 시각 범위는 **2026-09-09T11:22:43.744218+00:00 ~ 2026-09-09T11:25:19.169339+00:00**이다. 각 요청의 URL·최종 URL·수집 시각·상태·SHA-256은 [manifest.json](manifest.json)에 있다. 성공 HTML 15개와 오류 응답 1개를 `html/`에 분리 저장했다. 개별 팝업·표의 원문과 행 위치는 [evidence.json](evidence.json), 상세 추출은 `inspection/<요청 URL SHA-256>.json`에 있다. URL로 manifest를 찾으면 실제 HTML 경로와 SHA-256을 따라갈 수 있다.

## 필드별 확보 상태

| 필요한 필드 | 기존 자료에서 확보 가능 | 추가 페이지에서 확보 가능 | 추출·연결 미확정 / 조사 출처에서 확인 불가 |
|---|---|---|---|
| 기본 무기 수치 | 별도 0.5 bases의 weaponStats, RePoE 베이스 원문. 고유 목록에는 전용 기본 수치 없음 | 베이스 NormalPopup의 피해·치명타·공속·거리와 Type Metadata 경로 | 고유 표시 수치와 베이스 수치를 분리해야 함. 내부 raw key의 단위/상속값을 UI 수치와 자동 동치 처리 불가 |
| 기본 방어 수치 | 별도 베이스 자료의 원문. 고유 목록에는 증가 옵션만 있음 | Rusted/Vaal Cuirass 베이스 표시 방어도, 고유 표시 방어도 | 품질이 표기되지 않은 팝업을 품질 0으로 단정하지 않음. 표시값이 어떤 조건까지 반영하는지는 필드별 검증 필요 |
| 고유 내부 ID | baseline 고유와 현재 목록 정규화에는 없음 | 조사한 고유 상세에도 명시적인 Id/UniqueId/ItemType 행 없음 | **조사한 고유 페이지에서는 확인 불가**. DOM의 이름 기반 ID, icon 경로, CDN 해시를 게임 내부 ID로 바꾸지 않음 |
| 베이스 식별자 | 로컬 `raw/repoe/base_items.min.json`에 Metadata 키 존재 | 고유 Attr의 BaseType 링크 → 베이스 Type Metadata. 조사한 8개 베이스 경로는 로컬 RePoE 키에도 존재 | 정확한 문자열 연결은 가능하나 동일 버전·동일 수치 보장은 별개. 고유 레코드 ID는 이 경로로 대체 불가 |
| 영문명 | 0.5 baseline 영문명은 후보로 확보 | PoE2DB 영문 팝업 itemName/typeLine에서 확보 | PoE2DB 영문명과 공식 명칭 확인은 별도. GGG 문서에서 Brynhand's Mark/Bramblejack 확인; 나머지 4개 공식 독립 대조는 미완료 |
| 일반/Cultivated | 기존 페이지·hover 동일, 별도 행·추가 옵션 187개 보존 | Greed's Embrace 상세의 일반 팝업과 Cultivated 카드/`mutatedMod` 구분 | 동일 출처 엔트리의 관련 표현이라는 근거는 있으나 별도 게임 변형 ID와 적용 규칙은 미확정 |
| 기타 복수 표현 | baseline Grand Spectrum 3개 베이스, 기존 live 목록은 Ruby 대표 표현 | Grand Spectrum 상세 3개 팝업, 각각 Ruby/Emerald/Sapphire. 한국어 페이지에도 3개 | 원문 표현 분리 가능. 고유 내부 ID가 없어 이름+베이스 후보 이상의 baseline 확정 연결은 보류 |
| 품질·레벨 조건 | 목록의 요구 레벨, baseline 원문 범위 | 팝업 요구 레벨; 별도 아이템 예시 JSON에 ilvl·품질·구체적 roll | 요구 레벨/아이템 레벨/Quality는 서로 다름. 거래 형태 예시를 canonical 수치나 데이터 버전으로 승격하지 않음 |

## 대표 사례와 수치의 의미

### 무기 — Brynhand's Mark

[고유 상세](https://poe2db.tw/us/Brynhands_Mark)의 UniquePopup(저장 HTML 217행, property 230행)은 피해 `(16-20) to (26-30)`, 공속 `1.16`, 치명타 `5%`, 요구 레벨 1을 표시한다. [Wooden Club 베이스](https://poe2db.tw/us/Wooden_Club)의 NormalPopup은 피해 `6-10`, 공속 `1.45`다.

**근거에 따른 추론:** 베이스 피해에 고유의 추가 피해 범위를 더하면 고유 표시 범위가 되고, `1.45 × 0.8 = 1.16`도 고유 공속 감소 옵션과 맞는다. 따라서 이 고유 팝업의 피해·공속은 옵션 반영 표시값으로 분류할 근거가 있다. 품질 조건은 별도 표기가 없으므로 미확정으로 남긴다.

베이스 Type은 `Metadata/Items/Weapons/OneHandWeapons/OneHandMaces/FourOneHandMace1`이다. 같은 페이지의 내부 key 표에는 minimum_damage=5, maximum_damage=10, weapon_speed=833도 있어 표시값과 그대로 같지 않다. 내부 단위·상속/계산 규칙을 해명하기 전 UI 수치로 대입하지 않는다.

고유 페이지에 붙은 Runeforged/Runemastered 수치는 별도 제작 결과다. 원래 고유의 기본 수치로 혼입시키지 않는다.

### 방어구 — Bramblejack 및 Greed's Embrace

[Bramblejack](https://poe2db.tw/us/Bramblejack)은 Armour 45를 표시하고 [Rusted Cuirass](https://poe2db.tw/us/Rusted_Cuirass)도 45다. 동일한 표시값을 확인한 것이며 품질·최종 계산 전체가 검증된 것은 아니다. 베이스 Type은 `Metadata/Items/Armours/BodyArmours/FourBodyStr1`이다.

[Greed's Embrace](https://poe2db.tw/us/Greeds_Embrace)의 일반 팝업은 Armour `(596-745)`와 힘 요구 90을 표시한다. [Vaal Cuirass](https://poe2db.tw/us/Vaal_Cuirass)는 Armour 298, 힘 요구 60이다. 고유 방어도 증가 100–150%와 힘 요구 증가 50%를 적용하면 각각 해당 표시값과 일치한다. **옵션 반영 표시값이라는 추론 근거**이며, 표기 없는 품질 조건까지 확정하지 않는다.

Cultivated 카드는 일반 팝업과 별도로 257행에 있고, 기존 목록과 같은 추가 옵션 구조를 보존한다. 같은 페이지·hover 연결은 출처 관계의 근거이며, 게임 변형 동일성·변환 결과 확정 근거는 부족하다. Runemastered Vaal Cuirass는 또 다른 제작 결과로 분리해야 한다.

### 장신구 — Astramentis

[Astramentis](https://poe2db.tw/us/Astramentis)의 214행 팝업은 Stellar Amulet, 요구 레벨 24, Implicit과 고유 옵션을 분리한다. [Stellar Amulet](https://poe2db.tw/us/Stellar_Amulet)의 Type은 `Metadata/Items/Amulets/FourAmulet8`이다. 무기 피해나 방어도 표기는 이 사례에서 확인되지 않았으며 0으로 채우지 않는다. itemName의 영문명은 확보되지만 공식 원문과 독립 대조는 미완료다.

### 주얼·복수 표현 — Grand Spectrum

[영문 상세](https://poe2db.tw/us/Grand_Spectrum)와 [한국어 상세](https://poe2db.tw/kr/Grand_Spectrum)에 각각 **3개 UniquePopup**이 있다. 영문 popup ordinal 0/1/2는 Ruby/Emerald/Sapphire이며 서로 다른 효과 원문을 갖는다. `/us/Grand_Spectrum`의 popup 0은 214행, 각 팝업은 개별 위치와 내용을 보존했다.

세 베이스의 Type은 [Ruby](https://poe2db.tw/us/Ruby)의 `Metadata/Items/Jewels/JewelStr`, [Emerald](https://poe2db.tw/us/Emerald)의 `Metadata/Items/Jewels/JewelDex`, [Sapphire](https://poe2db.tw/us/Sapphire)의 `Metadata/Items/Jewels/JewelInt`다. **주의:** 고유 페이지의 단일 Attr BaseType 링크는 Ruby만 가리킨다. Emerald/Sapphire는 팝업 typeLine에 표시된 이름을 바탕으로 베이스 페이지를 별도 조사한 것으로, 각 고유 팝업에서 해당 Metadata로 연결되는 직접 링크와 동일하지 않다.

페이지 제목·단일 Attr 표·마지막 거래 예시 JSON을 페이지 전체에 적용하면 세 표현을 잘못 합칠 수 있다. 특히 예시 JSON은 Sapphire 1개뿐이다. `source URL + popup ordinal + typeLine + 원문 해시`로 표현을 분리하되 이 조합은 출처 표현 식별자다. baseline의 같은 이름 세 레코드는 베이스까지 대조한 후보로만 남긴다. 별도 고유 ID는 조사 출처에서 확인하지 못했다.

베이스 주얼 페이지에는 `craftPopup`도 있으므로 첫 popup이라는 이유로 베이스 수치로 읽으면 안 된다.

### 플라스크 — Melting Maelstrom

[고유 상세](https://poe2db.tw/us/Melting_Maelstrom)의 UniquePopup은 마나 310/3초, 충전 10/75, 요구 레벨 60을 표시한다. [Ultimate Mana Flask 베이스](https://poe2db.tw/us/Ultimate_Mana_Flask)도 같은 회복 표시를 가진다. Type은 `Metadata/Items/Flasks/FourFlaskMana9`다.

고유 옵션에는 지속시간 200–250% 증가가 있지만 그 팝업 시간은 3초 그대로다. 반면 288행의 별도 아이템 예시 JSON에는 품질 +6%, ilvl 79, 지속시간 증가 225%, 회복 329/9.80초가 있다. 따라서 이 페이지에서는 **베이스성 표시와 옵션/품질이 포함된 구체적 아이템 예시가 공존**한다. 고유 팝업의 모든 property가 최종 옵션 반영값이라고 가정하면 안 된다. 예시의 ilvl 79도 요구 레벨 60과 다르다.

## 출처 버전과 공식 영문명

조사한 고유 Attr의 `Release Version 0.1.0`은 도입 버전이고, Version history는 과거 변경 기록이다. 둘 다 현재 페이지 데이터가 0.5.5라는 인증 근거가 아니다. 별도 JSON의 `league: Runes of Aldur`와 `ilvl`도 해당 예시의 맥락이며 페이지 전체의 인증 버전이 아니다. 모든 새 live 자료는 **version_unconfirmed**로 유지했다.

[GGG 공식 0.1.1 패치노트](https://www.pathofexile.com/forum/view-thread/3696353)에서 Brynhand's Mark 및 Bramblejack 영문 사용을 브라우저로 확인했다. 이는 영문 표기의 공식 사용 근거이며 새 live 레코드의 내부 ID·현행 효과·버전 인증과 다르다. 직접 HTML 수집은 403이므로 [확인 한계](official_english_note.md)를 별도로 기록했다. 나머지 명칭은 PoE2DB 표기를 확보한 상태이며 공식 독립 대조는 남아 있다.

## 전수 수집 후보와 중복 기준

[collection_candidates.json](collection_candidates.json)에 **445개 기존 한국어 페이지 URL**, 493개 출처 행, hover 및 표현 연결을 저장했다. 이 후보 목록은 전수 요청 결과가 아니다. 영어까지 전수 병행하면 별도 언어 요청 집합이 필요하며, 베이스 페이지는 고유 상세의 실제 링크를 확인한 뒤 별도 후보로 산출해야 한다. 이번 대표 8개 베이스를 전체 개수로 외삽하지 않는다.

- 요청 중복 제거: 같은 언어의 정확한 URL. 최종 URL·응답 SHA·수집 시각은 별도 기록한다.
- 표현 보존: 일반/추가 카드, popup ordinal, typeLine, hover, 문맥 및 원문 해시. 이름·공유 URL·icon만으로 게임 항목을 합치지 않는다.
- Cultivated: 같은 원문 URL/hover에 연결되더라도 추가 옵션 카드와 행을 별도 보존한다.
- Grand Spectrum: 팝업별 베이스와 효과를 보존하고 단일 Attr의 값을 모든 팝업에 상속하지 않는다.
- 언어: 같은 슬러그의 한국어/영어 응답은 서로 다른 수집본. 내부 근거가 없는 효과 동일성은 미확정이다.

예상 공백은 고유 내부 ID, 일부 베이스 링크의 팝업별 소속, 일반/Cultivated 변환 규칙, Quality·레벨·roll 조건, 내부 raw 수치의 단위/계산, 페이지/거래 예시의 버전 인증이다. 403·404·빈 목록·미파싱도 자료 부재와 구분해야 한다.

## 다음 수집·정규화 구현안

1. 대표 조사 HTML을 fixture로 먼저 검증한다. UniquePopup/NormalPopup/craftPopup, Runeforging, Cultivated, Attr, modifier stats, 아이템 예시 JSON을 분리하고 각자 문맥·원문 위치를 가진 레코드로 만든다.
2. 수치에 `base_display`, `unique_display`, `embedded_item_example`, `internal_raw`, `context_unconfirmed` 등의 출처 성격을 붙인다. 옵션 반영 여부는 필드별 근거를 기록하고 품질·레벨·roll 조건은 독립 필드로 둔다. 계산값은 원문값과 섞지 않는다.
3. 검증 후 후보 445페이지를 낮은 빈도로 순차 수집하고 성공 캐시를 재사용한다. 언어별 응답은 분리하고 공통 오류가 반복되면 중단한다. 베이스 링크 수집은 실제 링크에서 확장하며 이 작업의 승인과는 별도 단계다.
4. 베이스 Type 문자열의 로컬 키 일치는 연결 근거로 사용하되 버전/수치 동일성은 추가 대조한다. 고유 ID는 확보되지 않으면 계속 미확정이다. 현 조회에 연결하기 전에 별도 산출물로 검증한다.

## 검증·보존 및 변경 파일

- 신규 조사 파일은 `research/unique_detail_probe/`에만 생성했다. HTML 15개 성공·403 응답 1개, manifest, 원문 검사 JSON, 근거 모음, 후보 목록, 보호 해시, 도움말 검증 결과를 포함한다.
- 새 조사 도구: `scripts/probe_unique_details.py`(명시 URL 대표 요청만), `scripts/analyze_unique_probe.py`(오프라인 근거·해시·도움말 검사). 전수 수집기는 구현하지 않았다.
- 기존 코드 변경은 `scripts/search_corpus.py`의 도움말 2문구뿐이다: `--json 조회 결과 JSON 출력`, `--output 조회 결과를 UTF-8 파일로 저장`.
- 실제 `search_corpus.py --help` 종료 코드 **0**. [cli_help.txt](cli_help.txt)에 출력을 저장했고 두 문구를 자동 검사했다.
- 최종 `analyze_unique_probe.py` 종료 코드 **0**. [validation.json](validation.json)의 후보 행 연결·URL 중복·응답 해시·보호 해시 검사는 PASS다. 초기 분석 스크립트 문법 오류를 수정한 후 재실행했다.
- **3,341개 보호 파일의 전후 SHA-256 동일**. 기존 raw·baseline·운영 DB 본체·정규화·조회 문서·Supported By 산출물은 변경하지 않았다. SQLite 임시 sidecar는 제외한다.

실행 Python은 `C:\Users\gonyh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe`다. 대표 요청은 위 Python으로 `scripts/probe_unique_details.py <명시 URL들>`을, 최종 오프라인 검증은 `scripts/analyze_unique_probe.py`를 실행했다. `manifest.json`의 16개 요청 URL이 실제 범위다.
