# 저장 Base Items 조회

저장 Base Items 출처 조회 · AUDITED_PARTIAL · PoE2DB/RePoE version_unconfirmed. 목록→상세 URL 수준, Type Metadata 페이지 후보. 표현 귀속·계산 조건·버전·게임 적용 미확정. baseline 0.5 자동 보충·override·수치 환산 없음.
상태 found · 전체 1 / 표시 1 / 생략 0 페이지 묶음
목록 출처: \{"access": "각 list\_cards\.source에 원문 경로/시각/해시 제공"\}
RePoE 별도 출처: \{"ok": true, "url": "https://repoe\-fork\.github\.io/poe2/base\_items\.min\.json", "path": "raw\\\\repoe\\\\base\_items\.min\.json", "bytes": 3097514, "sha256": "c95315f5198e37c162b154c167a4c2c7deed98d751c628e7fd4327286e430a9f", "fetched\_at": "2026\-09\-08T04:55:06\.386702\+00:00", "version\_status": "version\_unconfirmed"\}

## https://poe2db\.tw/kr/Lesser\_Life\_Flask
- 1777a6c36e0d96b8:page · base_detail_observed
- 검색 근거: \[\{"kind": "exact\_url", "value": "https://poe2db\.tw/kr/Lesser\_Life\_Flask"\}\]
- 상세 출처: \{"request\_url": "https://poe2db\.tw/kr/Lesser\_Life\_Flask", "origin": "new", "collected\_at": "2026\-09\-19T03:32:10\.985581\+00:00", "version\_status": "version\_unconfirmed", "final\_url": "https://poe2db\.tw/kr/Lesser\_Life\_Flask", "http\_status": 200, "bytes": 31284, "sha256": "da900b0d7a7e2a19db7ffe7c198ec8d2b39e310cde33316db9dffa4965e0794a", "local\_path": "collections/poe2db\_base\_items/20260919/html/1777a6c36e0d96b8\.html", "status": "html\_observed"\}
- 출처 카드와 상세는 URL 수준. 표의 명시 Type는 페이지 후보이며 모든 팝업에 배정하지 않음.

### 목록 카드 base:bfab32a08a701d87:card:0 · base_list_card
\{"character\_start": 30855, "character\_end": 31845\}
하위 생명력 플라스크
- 표시 수치·분류: 
  - 3초 동안 50 생명력 회복
  - 사용 시 충전 60 중 10 소모
  - 현재 충전량: 60
- 착용 요구 원문: 원문 표기 없음(0/불가 아님)
- 고정·부가 효과: 원문 표기 없음(0/불가 아님)
- 부여 스킬: 원문 표기 없음(0/불가 아님)
- 미해석 블록: 원문 표기 없음(0/불가 아님)
- 계산 조건: unconfirmed; 품질·아이템레벨 등의 명시 문구가 있으면 원문 필드 그대로 읽음. 미표기를 0으로 바꾸지 않음
- 카드 전체 원문 텍스트: 하위 생명력 플라스크<br><br>3초 동안 50 생명력 회복<br><br>사용 시 충전 60 중 10 소모<br><br>현재 충전량: 60

### 상세 표현 1777a6c36e0d96b8:popup:0 · base_expression
하위 생명력 플라스크
- page_candidate_only; 표현 귀속 미확정
- 표시 수치·분류: 
  - 생명력 플라스크
  - 3초 동안 50 생명력 회복
  - 사용 시 충전 60 중 10 소모
  - 현재 충전량: 60
- 착용 요구 원문: 원문 표기 없음(0/불가 아님)
- 고정·부가 효과: 원문 표기 없음(0/불가 아님)
- 부여 스킬: 원문 표기 없음(0/불가 아님)
- 미해석 블록: 원문 표기 없음(0/불가 아님)
- 계산 조건: unconfirmed; 품질·아이템레벨 등의 명시 문구가 있으면 원문 필드 그대로 읽음. 미표기를 0으로 바꾸지 않음
- 표현 전체 원문 텍스트: 하위 생명력 플라스크<br>        <br><br>    <br><br>    <br><br>        <br><br>            <br>생명력 플라스크<br><br>3초 동안 50 생명력 회복<br><br>사용 시 충전 60 중 10 소모<br><br>현재 충전량: 60<br><br>        <br><br><br><br>        <br><br><br>        <br><br>            마시려면 우클릭하십시오\. 허리띠에 장착 중일 때만 충전이 유지됩니다\. 우물에서 충전하거나 몬스터를 처치해서 충전할 수 있습니다\.<br>        <br><br><br>        <br><br>            Lesser Life Flask

### 명시 Metadata와 RePoE 별도 원문
\[\{"metadata": "Metadata/Items/Flasks/FourFlaskLife1", "table\_id": "1777a6c36e0d96b8:table:0", "row\_index": 6, "location": \{"character\_start": 26269, "character\_end": 26336\}, "tab\_context": null, "basis": "explicit\_Type\_Metadata", "level": "page\_candidate", "repoe\_match": true\}\]
- \{"metadata": "Metadata/Items/Flasks/FourFlaskLife1", "status": "explicit\_metadata\_string\_match\_page\_level", "pointer": "/Metadata\~1Items\~1Flasks\~1FourFlaskLife1", "raw\_value": \{"domain": "flask", "drop\_level": 1, "implicits": \[\], "inventory\_height": 2, "inventory\_width": 1, "inherits\_from": "Metadata/Items/Flasks/AbstractLifeFlask", "item\_class": "LifeFlask", "name": "Lesser Life Flask", "properties": \{"charges\_max": 60, "charges\_per\_use": 10, "duration": 30, "life\_per\_use": 50\}, "release\_state": "released", "tags": \["life\_flask", "flask", "default"\], "visual\_identity": \{"dds\_file": "Art/2DItems/Flasks/Basetypes/FlaskLife01\.dds", "id": "FourFlaskLife1"\}\}\}

### 상속 파라미터·mod 요구레벨 등 별도 표(착용 요구와 혼합하지 않음)
- 1777a6c36e0d96b8:table:0 · identity_table
  - 이름 \| 상세 설명 표시
  - DropLevel \| 1
  - BaseType \| Lesser Life Flask
  - BaseType \| 하위 생명력 플라스크
  - Class \| 생명력 플라스크
  - Flags \| CanBeCorrupted, CanHaveAspects
  - Type \| Metadata/Items/Flasks/FourFlaskLife1
  - Tags \| life\_flask, flask
  - Icon \| Art/2DItems/Flasks/Basetypes/FlaskLife01
- 1777a6c36e0d96b8:table:1 · inheritance_parameters
  - key \| val
  - Base\.base\_level \| 1
  - Base\.tag \| default, flask, life\_flask
  - Base\.x\_size \| 1
  - Base\.y\_size \| 2
  - Base\.description\_text \| ItemDescriptionFlask
  - Quality\.max\_quality \| 20
  - Charges\.max\_charges \| 2
  - Mods\.stat\_description\_list \| Data/StatDescriptions/stat\_descriptions\.csd
  - Mods\.enable\_rarity \| normal, magic, unique
  - Mods\.disable\_rarity \| rare
  - Mods\.inventory\_type \| Flask
  - Usable\.use\_type \| Usable
  - Usable\.action \| flask
저장 출처 검색 결과
### utilityMod 효과 (발동 조건과 구분)
해당 효과 블록 미표기
- 목록 출처 \{"id": "base:bfab32a08a701d87:card:0", "role": "base\_list\_card", "source": \{"request\_url": "https://poe2db\.tw/kr/Life\_Flasks", "final\_url": "https://poe2db\.tw/kr/Life\_Flasks", "http\_status": 200, "collected\_at": "2026\-09\-14T12:20:48\.995023\+00:00", "bytes": 1241276, "sha256": "c5ca4f63d9edc4be2c04549e1c0c771b38240ac85206d52be6138fed0442f1f1", "local\_path": "collections/poe2db\_modifier\_pages/html/bfab32a08a701d87\.html", "origin": "reused", "original\_manifest": "collections/poe2db\_modifier\_pages/manifest\.json", "version\_status": "version\_unconfirmed", "status": "html\_observed"\}, "container\_context": \{"id": "생명력플라스크아이템", "location": \{"character\_start": 30680, "character\_end": 40697\}\}\}
### 원문 사용 안내·조건 (다른 수치에 합산하지 않음)
- 1777a6c36e0d96b8:popup:0 · 마시려면 우클릭하십시오\. 허리띠에 장착 중일 때만 충전이 유지됩니다\. 우물에서 충전하거나 몬스터를 처치해서 충전할 수 있습니다\.
