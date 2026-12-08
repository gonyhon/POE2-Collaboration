# Enchantments 범위·출처 대표 조사

2026-09-19 · **범위 제안·대표 출처 조사 완료 / 독립 검토 미실시 / AUDITED_PARTIAL**

이번 결과는 분류 제안이다. 프로젝트 전체 완료 기준을 바꾸거나 새 독립 데이터 분야를 확정하지 않는다. 전수 수집·조회 구현·정규화 재생성·DB 작업은 수행하지 않았다.

## 초기 용어와 조사 근거

현재 README의 목적은 젬·아이템·고유·속성 부여·소켓 아이템의 오프라인 Fact/Human 자료다. 초기 전체 범위에는 Items의 Corruptions 및 Rune/Soul Core, Modifiers의 modifier/stat/Essence 등이 명시되지만, Enchantments를 독립적으로 정의한 규칙은 찾지 못했다. README.md, SCHEMA.md, SOURCE_AUDIT.md, README_PATCH.md와 현재 STATUS/SOURCE_INDEX에서 확인한 한계이며, 과거 사용자 의도를 복원했다고 주장하지 않는다. 한국어 ‘속성 부여’와 Enchantments를 동의어로 정하지 않는다.

기존 Modifiers 스키마·대표 조사 및 현재 normalized.json, RePoE mods.min.json, augment 보고, 한국어 패시브 스키마/records.json을 읽었다. 해당 category·원문 맥락만 집계했으며 마감된 감사와 검증기는 재실행하지 않았다. 위치·대표 행·config·공개 원문 검색 위치는 [evidence.json](evidence.json)에 남겼다.

## 출처별 사실과 포함 제안

아래 ‘포함’은 **원문 분류를 안내하는 교차 색인에 포함하자는 제안**이다. 서로 다른 generation/category를 Enchantment라는 한 타입으로 변환하는 제안이 아니다.

|후보 계통|원문 명칭·분류와 근거|대표 항목·출처|기존 확보 위치·범위|Modifiers·augment와 중복/차이|추가 수집 필요|제안|
|---|---|---|---|---|---|---|
|장비 타락 결과|공식 PoE2 0.2.0 패치에 장갑의 corruption enchantment 용례. PoE2DB 대표 목록 제목은 Vaal Orb Corrupted Enchantment. 과거 0.3.0 패치는 Corruption Implicit 용어도 사용|[공식 0.2.0](https://www.pathofexile.com/forum/view-thread/3740562/filter-account-type/staff), [대표 목록](https://poe2db.tw/us/Sacrifice_of_the_Vaal), CorruptionIncreasedMana1|derived/modifier_pages/normalized.json corrupted 610출처 행. raw/repoe/mods.min.json의 대표 ID는 generation=corrupted/domain=item. baseline raw/gemling_table/corruptions.json은 기존 200행/127ID 보고(이번 재감사 안 함)|이미 Corruptions/Modifiers가 저장한 결과와 중복. 부여 수단 Vaal Orb 자체와 결과 mod는 별개|기존 class 행 재수집 불필요. 적용 수단·결과 연결에 필요한 상세만 후속 후보|**포함 제안**: 기존 타락 자료의 별칭·출처 색인|
|타락 결과 강화|기존 config의 corruption_upgrade 제목 Orb of Sacrifice. CSS enchantMod는 표시 분류이며 단독 의미 확정 근거 아님|기존 class별 corruption_upgrade 행·대표 목록 원문|derived/modifier_pages/normalized.json 1,040출처 행|기본 corrupted와 분리돼 있으며 두 효과의 전후 대응은 자동 확정되지 않음|개별 Orb의 적용 대상·변환 규칙 상세는 이번 미조사. 전수 신규 수집 제안 안 함|**판단 미완료**: 관련 계통으로 참조, 타락 기본 효과와 합치지 않음|
|목걸이 주요 패시브 주입|공식 0.2.0에 목걸이 instil 및 제외되는 시작 지역 패시브에 대한 당시 설명. 현 PoE2DB는 Instilled Modifiers/주입으로 표기하며 이번 영어·한국어 Liquid 페이지에서 Enchantment 직접 명칭은 확인하지 못함|[KR Liquid Emotions](https://poe2db.tw/kr/Liquid_Emotions), 대표 원소 조종(Harness_the_Elements) 카드|기존 한국어 트리 records.json에는 이름·stats·식별자 존재. node raw의 oil/recipe/instill/enchant 이름 필드는 이번 확인에서 없음. 이번 대표 목록 원문에는 재료 링크 조합·패시브 링크·효과 함께 존재|효과 문구는 패시브와 중복, **재료 조합→결과 패시브** 관계는 별도 공백. 공식 노드 연결은 ID 근거 추가 필요|목록 원문 EN/KR는 이번 확보. 우선 이를 재사용하고 명시 ID 부족 사례에만 상세 후속 확인|**관련 포함 제안**: 주입 하위 색인. Enchantment와 동의어 확정은 보류|
|지도/Waystone 주입|RePoE generation=instilled/domain=area. Liquid 목록에서 지도에 별도 효과 부여 설명|InstilledMapDelirium1, [EN Liquid Emotions](https://poe2db.tw/us/Liquid_Emotions)|raw/repoe/mods.min.json 및 기존 Modifier 조회에 instilled 10레코드|목걸이 패시브 주입과 같은 결과가 아님. 숫자·효과·버전 일치만으로 아이템과 mod를 연결하지 않음|재료 Metadata→지도 효과의 명시 연결 근거는 후속. 원문 숫자 비교로 연결하지 않음|**관련 포함 제안**: area 주입 별도 분류; Enchantment 직접 분류는 미확정|
|Liquid를 이용한 주얼 제작|대표 상세는 Crafted modifier와 Ruby/Sapphire/Emerald/Diamond Suffix로 표기. 저장 Code=CraftedJewelMaximumChaosResistance는 generation=suffix/domain=misc|[Concentrated Liquid Isolation](https://poe2db.tw/us/Concentrated_Liquid_Isolation), Metadata/Items/Currency/DistilledEmotion10|KR liquid 96출처 행, 기본/Time-Lost Diamond·Emerald·Ruby·Sapphire의 8페이지. Code·한국어 문구·아이템 링크 존재|‘액체’라는 재료명이 같아도 목걸이 주입·area instilled와 다른 결과. 이름의 Crafted나 CSS로 Enchantment 확정 안 함|기존96행 재수집 불필요. 대표 상세 이번 확보, 전체 item별 설명/버전 연결은 미확인|**핵심 범위 제외 제안**, 관련 제작 링크는 유지|
|Rune/Soul Core 등 Augment|기존 socketable 제목 증강물, CSS enchantMod. 일반/Bonded·target/stat를 제공하지만 CSS만으로 의미 통합 안 함|Iron Rune·퀴폴라틀의 흐름, 기존 modifier_source_probe 및 augment_reference 보고|derived/augment_reference/reference.json 313 Metadata 전체 조회 마감. KR socketable5,051/bonded3,907출처 행|이미 아이템→대상→효과 조회 가능. mod ID와 stat ID는 다른 관계|이번 목적의 중복 수집 불필요. 기존 한국어311미연결 공백은 별도 유지|**독립 분야 중복 제외 제안**, 관련 색인 참조|
|Essence·Alloy|원래 essence/perfect_essence와 IsAlloy 근거. 아이템 링크·Code·class 관계|하위 육신의 에센스 명시 Code, 기존 modifier_source_probe|KR essence1,935/perfect_essence516출처 행. 일반 Essence/Alloy 관계 타입 이미 분리|아이템·제작 방식·결과 mod가 별도이며 이 조사에서 Enchantment 명시 근거 없음|기존 분야 자료 재사용. 전체 상세 확보율은 이번 미판정|**제외 제안**: 기존 제작/Modifiers 분류 유지|
|빈 enchant category 및 이름에 Enchant가 있는 ID|enchant는 78개 배열·0행. RePoE generation=enchantment 0레코드. keyword·표시용 class만으로 게임 분류 판정 불가|현재 저장78페이지 ModsView config/enchant|derived/modifier_pages/normalized.json, raw/repoe/mods.min.json|corrupted/socketable는 다른 배열에 실제 행 존재. 빈 enchant가 이를 부정하지 않음|독립 분류의 외부 전체 목록·전체 항목 수는 미확인|**판단 미완료**. 게임상 부재/완료로 해석하지 않음|
|PoE1 Labyrinth·성유·Instilling Orb 등|PoE1과 PoE2는 별도 게임 범위. 검색에 나타난 PoE1 게시물은 PoE2 분류 근거로 사용하지 않음|이번 채택 출처는 poe2db.tw 및 제목에 Path of Exile 2가 명시된 공식 패치|해당 PoE1 계통 확보를 이번 코퍼스 요건으로 추가하지 않음|명칭 유사성이 동일 시스템의 근거가 아님|이번 수집 대상 아님|**제외 제안**|

행 수는 페이지별 출처 표현 수로 중복이 있으며 서로 다른 게임 효과 수가 아니다. 78 enchant 빈 배열과 0 enchantment generation은 **저장 입력의 관측**뿐이다. 새 대표 목록 제목의 126 같은 사이트 숫자도 전수 확보율·누락 총수로 사용하지 않았다.

## 대표 원문에서 확인한 구분

- 공식 0.2.0 문서에는 타락을 enchantment로 부르는 용례가 있다. 공식 0.3.0은 Distilled Emotions→Liquid Emotions 명칭 변경을 기록한다. 이는 해당 패치 문서의 역사적 사실이며 현재 효과의 버전 인증이 아니다.
- 농축된 액체 고립은 아이템의 Type Metadata가 존재한다. 별도 주얼 제작 설명·주얼별 suffix와 지도 효과가 같이 보인다. 아이템 자체, 사용 설명, 각 결과 modifier를 하나의 레코드로 합칠 근거는 아니다.
- 한국어 Liquid 목록의 원소 조종 카드에 재료 링크가 `Liquid_Disgust`, `Liquid_Disgust`, `Concentrated_Liquid_Isolation` 순서로 있다. 동일 재료의 중복과 순서를 보존해야 한다. 이는 사이트에 기재된 대표 레시피이며 실제 게임 적용 확인이나 공식 노드 확정 연결이 아니다. DOM 위치·원문은 evidence.json/representative_recipe에 보존했다.
- 초기 용어의 의도는 확인 불가다. 우선 타락 결과를 확실한 핵심 사례로 삼고 주입을 관련 계통으로 분리하는 제안이면 조사 목적을 달성할 수 있어, 사용자 의도를 임의 확정하거나 조사 진행의 선행 조건으로 요구하지 않는다.

## 수집·버전·실행 기록

새 요청은 **6 URL, HTTP 200 6건**, 원본 합계 **5,425,956바이트**다. 요청 실패·접근 거부 0건이며 우회·재시도 없음. 저장 HTML의 제목과 관련 본문을 확인했으며 HTTP 200만으로 유효성을 판단하지 않았다. [manifest.json](manifest.json)에 요청/최종 URL·UTC·HTTP·바이트·SHA-256·Content-Type·원본 경로를 보존했다. 수집 구간은 2026-09-19T01:23:57–01:25:19 UTC다.

채택한 6응답은 EN/KR Liquid 목록, EN 농축된 액체 고립 상세, EN Sacrifice 대표 목록, 공식 0.2.0·0.3.0 패치다. 목록 페이지를 통째로 저장했지만 개별 연결 페이지를 전수 수집하거나 모든 카드의 의미를 검토한 것은 아니다. 추가 상세·영어/한국어 전수 대응·외부 전체 목록은 미확인/미수집으로 남긴다.

PoE2DB는 모두 version_unconfirmed다. 공식 문서의 표제 0.2.0/0.3.0은 evidence.document_version_label에 별도 기록했으며 원본 저장 manifest의 version_unconfirmed는 현재 데이터 버전 미인증을 뜻한다. 기존 공식 고정 커밋의 commit_labeled_0.5.5 및 baseline0.5와 합치지 않는다. 현재 페이지의 릴리스 표기·페이지 푸터를 개별 항목 버전 인증으로 쓰지 않았다.

실제 Python은 `C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`, 모든 Python 실행은 `-X utf8 -B -` 표준입력 조사 명령이었다. 기존 `research/modifier_source_probe/probe.py`를 import한 후 ROOT만 메모리에서 이번 조사 경로로 지정하여 명시 URL을 순차 요청했다. 기존 스크립트 파일과 기존 manifest는 변경하지 않았다. 수집 두 배치 및 새 응답 바이트/해시 확인은 각각 exit 0. 대표 원문·로컬 입력 읽기와 evidence 기록도 exit 0.

새 원본 6파일의 바이트·SHA-256은 manifest와 일치했다. 이는 새 수집분 보존 확인이며 기존 분야 추가 감사가 아니다. 기존 raw·DB·정규화·조회 코드·과거 증거·전체 완료 기준은 쓰기 대상이 아니었다. DB 연결·전체 해시 재감사·기존 검증기 실행은 하지 않았다.

## 다음 작업 한 가지

**저장 한국어 Liquid Emotions의 목걸이 주입 레시피 관계를 최소 정리**하는 것을 권고한다. 이번 확보 목록의 카드 컨테이너를 입력으로, 재료 링크의 순서·중복→결과 패시브 URL/hover→같은 카드의 한국어 효과를 출처 행으로 보존하면 ‘이 주요 패시브를 주입하려면 어떤 재료가 기재돼 있는가?’에 답할 수 있다.

기존 한국어 패시브의 이름·효과·공식 후보를 재사용하되 명시 ID가 없는 카드는 페이지 수준 미확정으로 유지한다. 이름이나 URL slug만으로 공식 노드를 확정하지 않는다. 이번 목록 전체와 정리 행의 보존 대조, 대표 재료/결과 원문 확인, 검색 가능한 작은 색인을 갖추면 그 작업을 마감할 수 있다. 새로운 전수 상세 수집이나 게임 검증은 마감 전제가 아니다. **현재는 제안만이며 정리·조회 구현을 시작하지 않았다.**

별도 Enchantments DB/조회 앱보다는 기존 Modifiers·Corruptions·Augment·Passive를 참조하는 출처 색인이 충분하다. 주입 레시피만 새 관계 단위가 필요하다. 최초 의도·독립 외부 분류의 전체 외연·강화 타락의 정확 변환·버전 및 게임 동작은 남은 판단 공백이다.
