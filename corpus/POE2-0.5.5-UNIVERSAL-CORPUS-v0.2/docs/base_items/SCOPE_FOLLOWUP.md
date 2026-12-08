# scope_pending14 후속 범위 대조
AUDITED_PARTIAL. 새 수집 없음. RePoE base_items의 실제 item_class/tag 후보를 대조했으며 PoE2DB 페이지와 확정 연결하지 않았다.
|계통|분류|저장 후보 Metadata 수|근거|
|---|---|---:|---|
|중첩 가능 화폐 (Stackable_Currency)|저장 자료 읽기층 필요|868|['StackableCurrency']|
|징조 (Omen)|저장 자료 읽기층 필요|50|['Omen']|
|인큐베이터 (Incubators)|저장 자료 읽기층 필요|61|['Incubator', 'IncubatorStackable']|
|Splinter (/kr/Splinter)|저장 자료 읽기층 필요|12|tags 각 문자열을 소문자화한 뒤 splinter 부분 문자열 포함|
|기폭제 (/kr/Catalysts)|저장 자료 읽기층 필요|13|tags 배열의 정확 문자열 catalyst 포함|
|지도 조각 (Map_Fragments)|저장 자료 읽기층 필요|149|['MapFragment']|
|기타 지도 아이템 (Misc_Map_Items)|저장 자료 읽기층 필요|21|['MiscMapItem']|
|새겨진 결전 (Inscribed_Ultimatum)|저장 자료 읽기층 필요|5|['UltimatumKey']|
|시련 주화 (Trial_Coins)|저장 자료 읽기층 필요|5|['ItemisedSanctum']|
|최종 열쇠 (Pinnacle_Keys)|저장 자료 읽기층 필요|16|['PinnacleKeyStackable', 'PinnacleKey_OLD']|
|금고실 열쇠 (Vault_Keys)|저장 자료 읽기층 필요|26|['VaultKey']|
|은신처 (/kr/Hideout)|범위 결정 필요|미확인|대응 class 확인 불가|
|은신처 장식물 (Hideout_Doodads)|범위 결정 필요|미확인|대응 class 확인 불가|
|금고 (/kr/Strongbox)|범위 결정 필요|미확인|대응 class 확인 불가|

기존 조회로 계통 전체 충족을 확인한 항목은 없다. Omen은 기존 Base Items Ref4페이지만 부분 조회 가능하다. baseline bases의 itemClass는 장비·주얼27종이며 이14계통은 없다. Modifiers의 base 관계 조회는 연결된 mod 탐색이며 이 계통 아이템 상세 읽기층과 다르다. RePoE는 과거·미사용 가능 항목도 포함하므로 후보를 게임 유효 목록으로 삼지 않는다.
한국어 이름·용도·효과 상세까지 목적에 포함하면 저장 후보 계통도 신규 확보가 필요하다. 전체 외부 목록을 확인하지 않았으므로 신규 URL 수·누락 총수는 산출하지 않았다. 은신처·장식물·금고는 아이템과 월드 오브젝트의 목적 경계를 먼저 결정한다. 이 세 계통의 대응 원문 유무는 이번 확인에서 미확인이다.
[출처 URL·원문 위치·실제 Metadata 후보](scope_followup.json). 범위14는 해소 또는 제외 처리하지 않았다. baseline 무기스킬394키 읽기층은 대기이며 이번 실행 대상이 아니다.
계통 간 후보 Metadata가 중복되므로 분류별 수를 단순 합산할 수 없다. 위 문구는 기존 선정 규칙 설명만 보완했으며 scope_followup.json의 후보 집합·범위를 변경하지 않았다.
