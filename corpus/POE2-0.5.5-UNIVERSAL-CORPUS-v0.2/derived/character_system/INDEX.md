# 공식 Character System 공통 정규화

AUDITED_PARTIAL · commit_labeled_0.5.5

공식 원본의 출처 레코드 수이며 게임 내 사용 가능 수가 아니다. 대체 레이어는 적용하지 않았다.

- classes: 12 출처 레코드
- ascendancies: 25 출처 레코드
- nodes: 5,153 출처 레코드
- groups: 1,623 출처 레코드
- edges: 6,076 출처 레코드
- skillOverrides: 80 출처 레코드
- jewelSlots: 31 출처 레코드

## 클래스·전직 색인

- `/classes/0` Marauder: 
- `/classes/1` Witch: Infernalist (`Witch1`), Blood Mage (`Witch2`), Lich (`Witch3`), Abyssal Lich (`Witch3b`)
- `/classes/2` Ranger: Deadeye (`Ranger1`), None (`Ranger2`), Pathfinder (`Ranger3`)
- `/classes/3` Duelist: 
- `/classes/4` Shadow: 
- `/classes/5` Templar: 
- `/classes/6` Warrior: Titan (`Warrior1`), Warbringer (`Warrior2`), Smith of Kitava (`Warrior3`)
- `/classes/7` Sorceress: Stormweaver (`Sorceress1`), Chronomancer (`Sorceress2`), Disciple of Varashta (`Sorceress3`)
- `/classes/8` Huntress: Amazon (`Huntress1`), Spirit Walker (`Huntress2`), Ritualist (`Huntress3`)
- `/classes/9` Mercenary: Tactician (`Mercenary1`), Witchhunter (`Mercenary2`), Gemling Legionnaire (`Mercenary3`)
- `/classes/10` Monk: Martial Artist (`Monk1`), Invoker (`Monk2`), Acolyte of Chayula (`Monk3`)
- `/classes/11` Druid: Oracle (`Druid1`), Shaman (`Druid2`), None (`Druid3`)

## 일반 노드

4,483개. 이름 중복·빈 이름·null id를 제거하지 않았다. 전체 위치는 normalized.json의 records에 있다.

- `/nodes/58058` · 내부 ID `oracle_bow_mastery1` · 이름 Bow Mastery
- `/nodes/21218` · 내부 ID `oracle_bow_movement1` · 이름 Bow Damage
- `/nodes/60708` · 내부 ID `oracle_bow_movement2` · 이름 Bow Damage

## 전직 노드

669개. 이름 중복·빈 이름·null id를 제거하지 않았다. 전체 위치는 normalized.json의 records에 있다.

- `/nodes/42761` · 내부 ID `AscendancyDruid1Start` · 이름 Oracle
- `/nodes/25092` · 내부 ID `AscendancyDruid1Small7` · 이름 Critical Damage Bonus on You
- `/nodes/41311` · 내부 ID `None` · 이름 

## 대체 레코드

80개. 이름 중복·빈 이름·null id를 제거하지 않았다. 전체 위치는 normalized.json의 records에 있다.

- `/skillOverrides/26297` · 내부 ID `generic_attribute_strength` · 이름 Strength
- `/skillOverrides/14927` · 내부 ID `generic_attribute_dexterity` · 이름 Dexterity
- `/skillOverrides/57022` · 내부 ID `generic_attribute_intelligence_` · 이름 Intelligence

## override 소유 범위

- `/classes/1/overridePairs`: 23쌍, 원문 dict
- `/classes/1/ascendancies/0/overridePairs`: 0쌍, 원문 list
- `/classes/1/ascendancies/1/overridePairs`: 0쌍, 원문 list
- `/classes/1/ascendancies/2/overridePairs`: 0쌍, 원문 list
- `/classes/1/ascendancies/3/overridePairs`: 13쌍, 원문 dict
- `/classes/2/overridePairs`: 0쌍, 원문 list
- `/classes/2/ascendancies/0/overridePairs`: 0쌍, 원문 list
- `/classes/2/ascendancies/1/overridePairs`: 0쌍, 원문 list
- `/classes/2/ascendancies/2/overridePairs`: 0쌍, 원문 list
- `/classes/6/overridePairs`: 0쌍, 원문 list
- `/classes/6/ascendancies/0/overridePairs`: 0쌍, 원문 list
- `/classes/6/ascendancies/1/overridePairs`: 0쌍, 원문 list
- `/classes/6/ascendancies/2/overridePairs`: 0쌍, 원문 list
- `/classes/7/overridePairs`: 0쌍, 원문 list
- `/classes/7/ascendancies/0/overridePairs`: 0쌍, 원문 list
- `/classes/7/ascendancies/1/overridePairs`: 0쌍, 원문 list
- `/classes/7/ascendancies/2/overridePairs`: 0쌍, 원문 list
- `/classes/8/overridePairs`: 18쌍, 원문 dict
- `/classes/8/ascendancies/0/overridePairs`: 0쌍, 원문 list
- `/classes/8/ascendancies/1/overridePairs`: 0쌍, 원문 list
- `/classes/8/ascendancies/2/overridePairs`: 0쌍, 원문 list
- `/classes/9/overridePairs`: 0쌍, 원문 list
- `/classes/9/ascendancies/0/overridePairs`: 0쌍, 원문 list
- `/classes/9/ascendancies/1/overridePairs`: 0쌍, 원문 list
- `/classes/9/ascendancies/2/overridePairs`: 0쌍, 원문 list
- `/classes/10/overridePairs`: 0쌍, 원문 list
- `/classes/10/ascendancies/0/overridePairs`: 0쌍, 원문 list
- `/classes/10/ascendancies/1/overridePairs`: 0쌍, 원문 list
- `/classes/10/ascendancies/2/overridePairs`: 0쌍, 원문 list
- `/classes/11/overridePairs`: 20쌍, 원문 dict
- `/classes/11/ascendancies/0/overridePairs`: 0쌍, 원문 list
- `/classes/11/ascendancies/1/overridePairs`: 0쌍, 원문 list
- `/classes/11/ascendancies/2/overridePairs`: 0쌍, 원문 list

미해결 참조·root 예외·self-loop·미참조 대체 레코드는 unresolved.json에 정확한 위치로 보존한다.
stats는 표시 문자열이다. 한국어 전수 대응·조회 연결·대체 적용·게임 규칙 검증은 후속 작업이다.
