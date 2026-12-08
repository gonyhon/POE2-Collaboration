# 저장 한국어 Modifiers 조회



저장 한국어 페이지 조회 · AUDITED_PARTIAL · version_unconfirmed. 효과/버전 동일성·레벨 의미·인게임 적용 미확정. 가중치는 제작 확률이 아닙니다. 영어 미수집, 문장별 stat 대응 미확정.



정상 연결된 검색 결과

전체 정상 결과 33 / 표시 1 / 생략 32

검색 일치 33 / 필터 안 일치 33 / 연결 오류 0 (진단 생략 0)



## 출처 행

dba5d83b841c772c:view:0:/essence/0

원문 이름: 하위 육신의 에센스

효과: 생명력 최대치 \+\(20—29\)

원래 category: essence / 효과 채널: 원래 분류 유지

명시 ID 및 근거 (Name과 구분):

```json
{
  "evidence": [
    {
      "kind": "mod_id",
      "field": "Code",
      "value": "IncreasedLife2",
      "basis": "explicit_code"
    }
  ],
  "mod_id": "IncreasedLife2",
  "status": "explicit_id",
  "name_role": "crafting_item_markup",
  "name_raw": "<a class=\"item_currency StackableCurrency\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_BaseItemTypes_hover/8d377c9decadf2bffd4001cc8e64cfb7d03a2b4e89b683926d7983e6a0adeec2\" href=\"Lesser_Essence_of_the_Body\"><img loading=\"lazy\" src=\"https://cdn.poe2db.tw/image/Art/2DItems/Currency/Essence/LifeEssenceLesser.webp\" alt=\"LifeEssenceLesser\" height=\"16\" />하위 육신의 에센스</a>",
  "name_links": [
    {
      "href": "Lesser_Essence_of_the_Body",
      "url": "https://poe2db.tw/kr/Lesser_Essence_of_the_Body",
      "text": "하위 육신의 에센스",
      "html": "<a class=\"item_currency StackableCurrency\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_BaseItemTypes_hover/8d377c9decadf2bffd4001cc8e64cfb7d03a2b4e89b683926d7983e6a0adeec2\" href=\"Lesser_Essence_of_the_Body\"><img loading=\"lazy\" src=\"https://cdn.poe2db.tw/image/Art/2DItems/Currency/Essence/LifeEssenceLesser.webp\" alt=\"LifeEssenceLesser\" height=\"16\" />하위 육신의 에센스</a>",
      "character_start": 0,
      "character_end": 374
    }
  ]
}
```

같은 ID의 출처 행 후보 그룹 (표현 동일성 미확정):

```json
[
  {
    "mod_id": "IncreasedLife2",
    "source_row_ids": [
      "dba5d83b841c772c:view:0:/essence/0",
      "03b9f1b29baf1673:view:0:/essence/0"
    ],
    "status": "multiple_source_rows",
    "identity_status": "multiple_candidates"
  }
]
```

원래 Level (의미 미확정):

```json
"6"
```

원래 reqlvl (의미 미확정):

```json
4
```

class/attr/tags 맥락 (전체 context는 JSON에 보존):

```json
{
  "baseitem": {
    "href": "Amulets",
    "cn": "Amulet",
    "name": 4,
    "link_name": "<a class=\"ItemClasses \" href=\"Amulets\">목걸이</a>",
    "attr": []
  },
  "opt": {
    "ModDomainsID": 1,
    "ids": [
      0,
      3
    ],
    "attr": [],
    "ItemClassesCode": "Amulet",
    "ItemClassesID": 4,
    "tags": null
  }
}
```

출처 URL: https://poe2db\.tw/kr/Amulets

최종 URL: https://poe2db\.tw/kr/Amulets

수집 시각: 2026\-09\-14T12:19:43\.337347\+00:00

버전: version_unconfirmed · 효과 동일성 미확정 · 인게임 적용 미검증

로컬 원문 위치:

```json
{
  "source_id": "dba5d83b841c772c",
  "local_path": "collections/poe2db_modifier_pages/html/dba5d83b841c772c.html",
  "view_index": 0,
  "json_pointer": "/essence/0",
  "character_start": 139668,
  "character_end": 421747
}
```

원문 필드 전체 (빈 값/원문 순서 유지):

```json
{
  "type": "essence",
  "Level": "6",
  "DropChance": 0,
  "ModGenerationTypeID": "1",
  "mod_no": [
    "<span class=\"badge bg-primary craftinglife\" data-tag=\"life\">생명력</span>"
  ],
  "fossil_no": [
    "resource",
    "life"
  ],
  "Name": "<a class=\"item_currency StackableCurrency\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_BaseItemTypes_hover/8d377c9decadf2bffd4001cc8e64cfb7d03a2b4e89b683926d7983e6a0adeec2\" href=\"Lesser_Essence_of_the_Body\"><img loading=\"lazy\" src=\"https://cdn.poe2db.tw/image/Art/2DItems/Currency/Essence/LifeEssenceLesser.webp\" alt=\"LifeEssenceLesser\" height=\"16\" />하위 육신의 에센스</a>",
  "Code": "IncreasedLife2",
  "ModFamilyList": [
    "IncreasedLife"
  ],
  "str": "생명력 최대치 <span class='mod-value'>+(20<span class=\"ndash\">—</span>29)</span>",
  "adds_no": [],
  "spawn_no": [
    "body_armour",
    "shield",
    "helmet",
    "gloves",
    "boots",
    "belt",
    "amulet",
    "ring",
    "default"
  ],
  "reqlvl": 4,
  "IsPerfect": "0",
  "IsAlloy": false,
  "Removes": false
}
```

관계 타입과 원문 근거 (단순 링크는 부여 확정 아님):

```json
[
  {
    "relation_id": "relation:0",
    "type": "essence_item_class_mod",
    "source_row_id": "dba5d83b841c772c:view:0:/essence/0",
    "source": {
      "source_id": "dba5d83b841c772c",
      "local_path": "collections/poe2db_modifier_pages/html/dba5d83b841c772c.html",
      "view_index": 0,
      "json_pointer": "/essence/0",
      "character_start": 139668,
      "character_end": 421747
    },
    "page_id": "dba5d83b841c772c:view:0",
    "category": "essence",
    "version_status": "version_unconfirmed",
    "effect_equivalence": "unconfirmed",
    "in_game_validation": "unverified",
    "status": "source_listed",
    "item_urls": [
      "https://poe2db.tw/kr/Lesser_Essence_of_the_Body"
    ],
    "item_link_evidence": [
      {
        "href": "Lesser_Essence_of_the_Body",
        "url": "https://poe2db.tw/kr/Lesser_Essence_of_the_Body",
        "text": "하위 육신의 에센스",
        "html": "<a class=\"item_currency StackableCurrency\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_BaseItemTypes_hover/8d377c9decadf2bffd4001cc8e64cfb7d03a2b4e89b683926d7983e6a0adeec2\" href=\"Lesser_Essence_of_the_Body\"><img loading=\"lazy\" src=\"https://cdn.poe2db.tw/image/Art/2DItems/Currency/Essence/LifeEssenceLesser.webp\" alt=\"LifeEssenceLesser\" height=\"16\" />하위 육신의 에센스</a>",
        "character_start": 0,
        "character_end": 374
      }
    ],
    "explicit_evidence": [
      {
        "kind": "mod_id",
        "field": "Code",
        "value": "IncreasedLife2",
        "basis": "explicit_code"
      }
    ],
    "mod_id": "IncreasedLife2",
    "class_context": {
      "href": "Amulets",
      "cn": "Amulet",
      "name": 4,
      "link_name": "<a class=\"ItemClasses \" href=\"Amulets\">목걸이</a>",
      "attr": []
    },
    "basis": "같은 출처 행의 제작 아이템 링크·명시 ID·해당 페이지 class 맥락"
  }
]
```

해석 미확정 상태:

```json
[]
```

