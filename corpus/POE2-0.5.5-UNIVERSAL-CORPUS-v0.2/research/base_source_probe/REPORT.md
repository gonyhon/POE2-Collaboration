# Base Items 한국어 기초 자료 확보 경로 조사

2026-09-19 · **대표 조사 완료·수집/구현 범위 제안 · AUDITED_PARTIAL**

## 결론과 출처별 제공 필드

전체 베이스의 한국어 이름·수치·요구사항·Metadata를 한 번에 제공하는 공개 JSON은 **이번 확인 범위에서 확보하지 못했다**. 사이트가 실제 참조하는 한국어 자동완성 JSON은 확인했지만 HTTP403이며, 소비 코드상 검색 label/value/class/desc 자료이지 전체 상세 export임을 보여주지는 않는다. 이를 전체 공개 자료 부재로 단정하지 않는다. 현재 확보 가능한 방식은 **분류 HTML의 카드 묶음 + 후보별 상세의 Type Metadata**다. 첫 실행은 한손 철퇴 한 분류를 권고한다.

|출처|이름·분류·식별 근거|수치·범위·요구사항|고정 속성·스킬·표시 조건|상세 링크·확보 범위|
|---|---|---|---|---|
|RePoE raw/repoe/base_items.min.json|영문 name, Metadata key, item_class, inherits_from, release_state, tags|properties의 피해 min/max·attack_time·critical_strike_chance·range 등과 requirements의 level/능력치, 별도 drop_level. 원시 단위를 UI와 자동 동치 처리하지 않음|implicits ID, 상속 경로·visual_identity. 속성이 없다고 게임 기능 부재로 보지 않음|5,496 Metadata 원본. 한국어 이름·PoE2DB URL 전수 연결 없음. version_unconfirmed|
|baseline raw/gemling_table/bases.json|영문 이름·slot/category/itemClass. 대표 items에는 Metadata 없음|requirements·weaponStats·baseQuality·socketLimit 등. 예시 무기에는 baseQuality20 기록|기본 품질 필드와 최종 표시 수치를 별개로 보존해야 함. 다른 snapshot 보충 금지|실제 items1,715행, version0.5. --dataset bases는 이 경로의 기존 조회|
|한국어 Items 인덱스|분류명·분류 URL. 개별 Metadata 아님|개별 수치 없음|Community Wiki 설명/예시를 전체 베이스 수나 기본 수치로 쓰지 않음|기존 raw/poe2db_kr/items.html 재사용 가능. 이번 최신 Items도 별도 저장|
|한국어 class HTML|카드에 한국어 이름·class CSS·결과 URL·hover. 카드 링크는 Metadata가 아님|한손 철퇴 피해/공속/치명타/범위·레벨/힘, 갑옷 방어도/이동속도, 목걸이 요구레벨·고정 속성 등. 미표기 필드는 미표기 유지|속성·부가 효과를 카드 원문으로 확보. 일부 숨은 영어 stat 문구도 존재. 품질/아이템레벨/계산 조건 미기재는 미확정|기존 Modifiers HTML에 목록도 저장되어 있음. 대표 한손 철퇴44출처 카드/36URL. 분류 안 고유 목록·스킬·mod 목록은 제외해야 함|
|한국어 베이스 상세 대표3|NormalPopup 한국어 이름과 영문 표기, Attr의 BaseType·Class·Type Metadata|목재 곤봉6–10 물리/5%/초당1.45/범위1.3; 녹슨 흉갑 방어도45·Base Movement Speed -0.05; 별의 목걸이 요구레벨25|별의 목걸이 모든 능력치+(5–7) 고정 속성. 품질/아이템레벨이 명시되지 않은 표시값을 품질0·계산 전 기본값으로 단정하지 않음|Wooden_Club/Rusted_Cuirass/Stellar_Amulet 새 KR 원문 확보. 3개 Type가 RePoE와 정확 문자열 일치. 언어 전환 링크 있음|
|기존 영문 베이스8페이지|Type Metadata 8개 모두 로컬 RePoE key에 존재. 영문 페이지 이름/분류|무기·방어구·목걸이·플라스크·주얼 대표의 NormalPopup·원문 표|고유 팝업/예시와 별도. 기존 고유 보충에서 확보했다고 고유 내부 ID가 되는 것은 아님|unique_detail_probe의 원본/시각 유지. 상세8페이지는 영문이고 한국어 전수 자료 아님|
|사이트 JS 및 자동완성 JSON|실제 script src의 host 분기·hashed autocompletecb_kr 경로 확인. 이름/URL 검색 index 소비 필드만 확인|자동완성 응답403으로 본문 데이터 미확보. 수치·Metadata export 여부 미확인|JS는 텍스트로 읽었으며 실행/eval 안 함|JS3파일 HTTP200, JSON 요청은403 오류 HTML 보존. 다른 host/cb 경로로 우회하지 않음|

## 재사용 가능한 기존 범위와 주의할 연결

RePoE는 실제5,496 key, 사용 item_class91이다. 이 중 StackableCurrency868, Support Skill Gem642, Active Skill Gem505, QuestItem375, SoulCore313, HiddenItem74 등 장비 외 분류도 포함한다. release_state는 released5482 / unique_only9 / unreleased3 / legacy2로 관측됐다. 이는 **출처 필드**이며 released를 현재 획득 가능 인증으로 확대하지 않는다. 5,496은 게임 장비 베이스 총수나 수집 목표가 아니다.

기존 영문8페이지는 Wooden Club, Rusted Cuirass, Vaal Cuirass, Stellar Amulet, Ultimate Mana Flask, Ruby, Emerald, Sapphire다. `research/unique_detail_probe/manifest.json`의 2026-09-09 수집 시각·원본 경로·해시를 evidence.json/reused_base_pages에서 참조한다. collections/poe2db_unique_details에는 이 자료가 재사용 보충으로 포함됐지만 후보 고유445페이지의 상세 확보와 베이스 상세 확보는 다른 단위다. 기존 파일을 재복사·재수집하거나 시각을 변경하지 않았다.

한국어 Modifiers의 `collections/poe2db_modifier_pages/html/`에는 mod JSON뿐 아니라 class별 BaseItem/아이템 카드 목록도 있다. 방어구 대표 `2f9931d879feeb7e.html#BodyArmourBaseItem`, 한손 철퇴 `be67c1622fad95fc.html#한손철퇴아이템`, 목걸이 `dba5d83b841c772c.html`을 읽었다. **기존 derived/modifier_pages의 행은 mod 출처 행**이므로 베이스 카드를 정리한 JSON으로 오인하지 않는다.

mods_by_base는 기존 원본에 class/tag_group/bases/mod tree가 있고, 현재 Modifier의 --base-id/--item-class는 그 저장 관계를 조회한다. 베이스 자체의 한국어 수치 조회는 아니다. item_class 키/표시명은 item_classes 사전과 구분한다. 관계 미관측을 적용 불가로 해석하지 않으며 여기서 계산식·게임 적용성을 재검증하지 않았다. 기존 DB 스키마 repoe_base_items는 base_id/name/item_class/drop_level/tags/raw_json을 갖는다. 이번 DB 접근·변경은 없다.

## 대표 원문의 수치 경계

목재 곤봉 Type는 `Metadata/Items/Weapons/OneHandWeapons/OneHandMaces/FourOneHandMace1`. RePoE에는 attack_time690/critical_strike_chance500/range13이고 페이지 표시에는 초당1.45/5%/1.3이 있다. 이번에는 환산 공식을 확정하거나 다른 베이스로 일반화하지 않았다. 더욱이 상세의 상속 keyval에는 AttributeRequirements.strength_requirement100이 보이지만 RePoE requirements.strength는0이고 팝업에 힘 요구가 없다. 상속/계산 전 파라미터를 최종 착용 요구100으로 복사하면 안 된다. 이 불일치와 원문 모두 evidence.json에 보존했다.

별의 목걸이는 팝업 요구레벨25/DropLevel25와 별도로 고정 속성 mod 표에 Req. level31(Effective24)가 있다. 같은 ‘레벨’이라고 합치지 않는다. 녹슨 흉갑의 표시 방어도45와 내부 Quality.max_quality20도 현재 표시 품질20이라는 근거가 아니다. Flags의 CanHaveInfluence 등도 저장된 엔진 표기이며 실제 PoE2 지원 인증이 아니다.

대표3에서 부여 스킬의 실제 표기는 확인하지 못했다. 다른 분류가 스킬을 제공할 수 있다는 일반 설명만으로 각 베이스에 부여 스킬을 채우지 않는다. 후속 원문에 있으면 부여 스킬 링크/레벨과 요구사항·아이템레벨을 별도 보존해야 한다. 고유 아이템의 증가 옵션 반영 수치나 개별 trade 예시를 일반 베이스 값으로 가져오지 않는다.

## 일괄 경로와 접근 한계

현재 Items/한손 철퇴/목걸이 HTML 및 저장 갑옷 페이지의 직접 .json 링크를 탐색하고 실제 참조된 ModsView·header·footer JS를 확인했다. 목록은 이미 HTML에 렌더링되어 있으며 `new ModsView` 데이터는 modifier 분류 데이터다. 이를 전체 베이스 상세 JSON으로 보지 않는다.

header의 isBeta는 host=poe2db.tw에서 true, getCdnDir은 cdn.poe2db.tw를 선택하고 autocompletecb_kr의 해시 파일을 요청한다. 그 **실제 경로** `https://cdn.poe2db.tw/json/autocompletecb_kr.21cb6cb7c9709816.json`은403이었다. PoE1 쪽 cdn.poedb.tw의 non-cb JSON으로 바꾸지 않았다. 접근 제한 우회·추측 경로 나열·재시도 없음. 검색 index가 성공하더라도 수치·요구사항·Metadata가 모두 있다는 근거는 없으므로 전체 일괄 상세 확보 계획을 확정할 수 없다. 모든 스크립트/공개 API를 조사한 것은 아니며 다른 일괄 경로의 존재 여부는 미확인이다.

새 응답10건: **HTML6건·JS3건 정상200, 자동완성 JSON 요청1건403(오류 HTML)**. [manifest.json](manifest.json)에 URL/최종URL/UTC/상태/바이트/해시/Content-Type을 기록했다. 합계3,665,847바이트(오류 포함), 새10파일 모두 바이트·SHA-256 일치. 200 HTML은 제목·목록/NormalPopup/Type 표를 실제 확인했고 JS는 코드 텍스트였다. 403을 JSON 확보로 세지 않는다. [대표 근거](evidence.json).

실제 실행은 번들 Python `C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe -X utf8 -B -`로 저장 자료 읽기·명시 URL 요청·조사 JSON/문서 기록이다. 기존 probe.py를 import하여 ROOT를 메모리에서 이번 디렉터리로 지정했으며 코드 파일은 수정하지 않았다. 요청/기록 명령 exit0은 HTTP403 성공을 뜻하지 않는다. 기존 검증기 재실행·전체 감사·조회 구현·정규화 재생성은 하지 않았다.

## 권장 수집 방식과 첫 실행 범위

**한손 철퇴 목록의44출처 카드·36서로 다른 상세URL** 한 분류를 권고한다. 무기 피해·속도·레벨/힘과 숨은 고정 문구, 동일 URL의 복수 표현을 작은 범위에서 함께 다룰 수 있고 Wooden Club 양언어·Metadata 근거를 재사용할 수 있다. 실제 목록에서 Runemastered_Torment_Club은6카드, Runeforged_Kalguuran_Forgehammer는4카드다. 다른8개 초과 표현을 중복 오염으로 버리거나36URL을36게임 베이스로 확정하지 않는다. RePoE 한손 철퇴도44 Metadata지만 **숫자가 같다는 이유로 일대일 연결하지 않는다**.

[candidates.json](candidates.json)은 해당 grid의 제목 직접 링크에서 생성한44행과36URL·hover·DOM위치·카드 원문을 보존한다. 이미지/이름 중복은 요청 URL에서만 제거했고 원래 카드 행은 남겼다. 이번 새 상세는 이 후보 중 Wooden Club1개만 확보했다. 나머지35URL은 이 조사 경로에서 상세 미수집이며 다른 기존 collection 전체의 보유 여부는 미조사다. 전역 누락 수나 전체 확보율이 아니다.

후속 작업은 별도 snapshot에 목록/상세를 순차 저장하고 기존 동일 URL 자료를 재사용할 때 원래 시각·해시를 유지한다. 성공·접근 실패·오류 페이지·표현 미해석을 나누고 Type Metadata의 명시 문자열로 RePoE 후보만 연결한다. 동일 페이지의 복수 팝업은 모두 유지한다. 필요한 필드를 원문/표시값/조건/미확정으로 분리하고 이름·Metadata·출처 행의 최소 조회를 제공하면 **그 선택 범위**를 마감할 수 있다. 추가 상세 전수 수집이나 조회 구현은 이번에는 시작하지 않았다.

RePoE/PoE2DB는 version_unconfirmed, baseline은0.5로 분리한다. live나 파일명에서0.5.5를 소급하지 않는다. source_time·snapshot 경로를 바꾸며 추가하고 기존 원문·수치·과거 마감 기록을 덮어쓰지 않는다. 전체 AUDITED_PARTIAL·기존 완료 기준은 유지한다.

### 제안 후보 URL 목록

- 목재 곤봉 — https://poe2db.tw/kr/Wooden_Club
- 대장장이 망치 — https://poe2db.tw/kr/Smithing_Hammer
- 좁은 철퇴 — https://poe2db.tw/kr/Slim_Mace
- 가시 박힌 곤봉 — https://poe2db.tw/kr/Spiked_Club
- 전쟁곡괭이 — https://poe2db.tw/kr/Warpick
- 판금 철퇴 — https://poe2db.tw/kr/Plated_Mace
- 도둑 철퇴 — https://poe2db.tw/kr/Brigand_Mace
- 구조물 망치 — https://poe2db.tw/kr/Construct_Hammer
- 모닝스타 — https://poe2db.tw/kr/Morning_Star
- 비취 곤봉 — https://poe2db.tw/kr/Jade_Club
- 루멘 철퇴 — https://poe2db.tw/kr/Lumen_Mace
- 혐오받는 망치 — https://poe2db.tw/kr/Execratus_Hammer
- 고통 곤봉 — https://poe2db.tw/kr/Torment_Club
- 룬숙련 고통 곤봉 — https://poe2db.tw/kr/Runemastered_Torment_Club
- 칼구르 대장망치 — https://poe2db.tw/kr/Kalguuran_Forgehammer
- 열기 증가 망치 — https://poe2db.tw/kr/Calescent_Hammer
- 번쩍이는 철퇴 — https://poe2db.tw/kr/Flared_Mace
- 전투 곡괭이 — https://poe2db.tw/kr/Battle_Pick
- 행진 철퇴 — https://poe2db.tw/kr/Marching_Mace
- 룬벼림 행진 철퇴 — https://poe2db.tw/kr/Runeforged_Marching_Mace
- 도적 철퇴 — https://poe2db.tw/kr/Bandit_Mace
- 구조화된 망치 — https://poe2db.tw/kr/Structured_Hammer
- 룬벼림 목재 곤봉 — https://poe2db.tw/kr/Runeforged_Wooden_Club
- 룬숙련 목재 곤봉 — https://poe2db.tw/kr/Runemastered_Wooden_Club
- 룬벼림 좁은 철퇴 — https://poe2db.tw/kr/Runeforged_Slim_Mace
- 룬벼림 가시 박힌 곤봉 — https://poe2db.tw/kr/Runeforged_Spiked_Club
- 룬벼림 전쟁곡괭이 — https://poe2db.tw/kr/Runeforged_Warpick
- 룬벼림 칼구르 대장망치 — https://poe2db.tw/kr/Runeforged_Kalguuran_Forgehammer
- 룬벼림 모닝스타 — https://poe2db.tw/kr/Runeforged_Morning_Star
- 테두리 철퇴 — https://poe2db.tw/kr/Flanged_Mace
- 왕관 철퇴 — https://poe2db.tw/kr/Crown_Mace
- 녹아내린 망치 — https://poe2db.tw/kr/Molten_Hammer
- 투쟁 곡괭이 — https://poe2db.tw/kr/Strife_Pick
- 견고한 망치 — https://poe2db.tw/kr/Fortified_Hammer
- 약탈하는 철퇴 — https://poe2db.tw/kr/Marauding_Mace
- 아코야의 곤봉 — https://poe2db.tw/kr/Akoyan_Club
