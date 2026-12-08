# 저장 한국어 Modifiers 조회



저장 한국어 페이지 조회 · AUDITED_PARTIAL · version_unconfirmed. 효과/버전 동일성·레벨 의미·인게임 적용 미확정. 가중치는 제작 확률이 아닙니다. 영어 미수집, 문장별 stat 대응 미확정.



정상 연결된 검색 결과

전체 정상 결과 1 / 표시 1 / 생략 0

검색 일치 1 / 필터 안 일치 1 / 연결 오류 0 (진단 생략 0)



## 출처 행

dba5d83b841c772c:view:0:/perfect\_essence/8

원문 이름: 룬 합금

효과: 최대 룬 수호 \(6—10\)% 증가

원래 category: perfect\_essence / 효과 채널: 원래 분류 유지

명시 ID 및 근거 (Name과 구분):

```json
{
  "evidence": [
    {
      "kind": "mod_id",
      "field": "Code",
      "value": "AlloyMaximumRunicWardPercent1",
      "basis": "explicit_code"
    }
  ],
  "mod_id": "AlloyMaximumRunicWardPercent1",
  "status": "explicit_id",
  "name_role": "crafting_item_markup",
  "name_raw": "<a class=\"item_currency StackableCurrency\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_BaseItemTypes_hover/50236e913ed90f77f68392d9ad0ffd8b67b31360f83306dabad9adc5d83779c7\" href=\"Runic_Alloy\"><img loading=\"lazy\" src=\"https://cdn.poe2db.tw/image/Art/2DItems/Currency/Expedition2/ScrapVerisium.webp\" alt=\"ScrapVerisium\" height=\"16\" />룬 합금</a>",
  "name_links": [
    {
      "href": "Runic_Alloy",
      "url": "https://poe2db.tw/kr/Runic_Alloy",
      "text": "룬 합금",
      "html": "<a class=\"item_currency StackableCurrency\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_BaseItemTypes_hover/50236e913ed90f77f68392d9ad0ffd8b67b31360f83306dabad9adc5d83779c7\" href=\"Runic_Alloy\"><img loading=\"lazy\" src=\"https://cdn.poe2db.tw/image/Art/2DItems/Currency/Expedition2/ScrapVerisium.webp\" alt=\"ScrapVerisium\" height=\"16\" />룬 합금</a>",
      "character_start": 0,
      "character_end": 349
    }
  ]
}
```

같은 ID의 출처 행 후보 그룹 (표현 동일성 미확정):

```json
[
  {
    "mod_id": "AlloyMaximumRunicWardPercent1",
    "source_row_ids": [
      "dba5d83b841c772c:view:0:/perfect_essence/8"
    ],
    "status": "single_source_row",
    "identity_status": "id_string_only"
  }
]
```

원래 Level (의미 미확정):

```json
"13"
```

원래 reqlvl (의미 미확정):

```json
10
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
  "json_pointer": "/perfect_essence/8",
  "character_start": 139668,
  "character_end": 421747
}
```

원문 필드 전체 (빈 값/원문 순서 유지):

```json
{
  "type": "essence",
  "Level": "13",
  "DropChance": 0,
  "ModGenerationTypeID": "1",
  "mod_no": [],
  "fossil_no": [
    "runic_ward"
  ],
  "Name": "<a class=\"item_currency StackableCurrency\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_BaseItemTypes_hover/50236e913ed90f77f68392d9ad0ffd8b67b31360f83306dabad9adc5d83779c7\" href=\"Runic_Alloy\"><img loading=\"lazy\" src=\"https://cdn.poe2db.tw/image/Art/2DItems/Currency/Expedition2/ScrapVerisium.webp\" alt=\"ScrapVerisium\" height=\"16\" />룬 합금</a>",
  "Code": "AlloyMaximumRunicWardPercent1",
  "ModFamilyList": [
    "RunicWardPercent"
  ],
  "str": "최대 <a data-keyword=\"Ward\" href=\"Runic_Ward\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/0a60396f0975fd715cd6897cf5cc4719dc23ffd0b0842a0c006907649bd845b5\">룬 수호</a> <span class='mod-value'>(6<span class=\"ndash\">—</span>10)</span>% 증가",
  "adds_no": [],
  "spawn_no": [
    "default"
  ],
  "reqlvl": 10,
  "IsPerfect": "0",
  "IsAlloy": true,
  "Removes": true
}
```

관계 타입과 원문 근거 (단순 링크는 부여 확정 아님):

```json
[
  {
    "relation_id": "relation:38",
    "type": "alloy_item_class_mod",
    "source_row_id": "dba5d83b841c772c:view:0:/perfect_essence/8",
    "source": {
      "source_id": "dba5d83b841c772c",
      "local_path": "collections/poe2db_modifier_pages/html/dba5d83b841c772c.html",
      "view_index": 0,
      "json_pointer": "/perfect_essence/8",
      "character_start": 139668,
      "character_end": 421747
    },
    "page_id": "dba5d83b841c772c:view:0",
    "category": "perfect_essence",
    "version_status": "version_unconfirmed",
    "effect_equivalence": "unconfirmed",
    "in_game_validation": "unverified",
    "status": "source_listed",
    "item_urls": [
      "https://poe2db.tw/kr/Runic_Alloy"
    ],
    "item_link_evidence": [
      {
        "href": "Runic_Alloy",
        "url": "https://poe2db.tw/kr/Runic_Alloy",
        "text": "룬 합금",
        "html": "<a class=\"item_currency StackableCurrency\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_BaseItemTypes_hover/50236e913ed90f77f68392d9ad0ffd8b67b31360f83306dabad9adc5d83779c7\" href=\"Runic_Alloy\"><img loading=\"lazy\" src=\"https://cdn.poe2db.tw/image/Art/2DItems/Currency/Expedition2/ScrapVerisium.webp\" alt=\"ScrapVerisium\" height=\"16\" />룬 합금</a>",
        "character_start": 0,
        "character_end": 349
      }
    ],
    "explicit_evidence": [
      {
        "kind": "mod_id",
        "field": "Code",
        "value": "AlloyMaximumRunicWardPercent1",
        "basis": "explicit_code"
      }
    ],
    "mod_id": "AlloyMaximumRunicWardPercent1",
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

