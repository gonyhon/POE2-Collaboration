# Character System 저장 자료 조회



AUDITED_PARTIAL. 공식 commit_labeled_0.5.5와 PoE2DB version_unconfirmed를 분리합니다. 식별 문자열 일치는 효과·버전 동일성 및 인게임 검증이 아닙니다. override를 적용하지 않았습니다. baseline 0.5는 이번 조회에 포함하지 않습니다.



정상 연결된 검색 결과

전체 1 · 표시 1 · 생략 0



## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/60634

검색 일치 근거:

```json
[
  {
    "space": "poe2db_popup_name",
    "field": "name",
    "value": "엄청난 역량",
    "match": "exact",
    "matched_owner": "38389652e0982ab5:page"
  },
  {
    "space": "poe2db_page_context",
    "field": "heading",
    "value": "엄청난 역량",
    "match": "exact",
    "matched_owner": "38389652e0982ab5:page"
  },
  {
    "space": "poe2db_source_row",
    "field": "korean_title",
    "value": "엄청난 역량",
    "match": "exact",
    "matched_owner": "38389652e0982ab5:page"
  }
]
```

확인된 소속 근거:

```json
{
  "classes": [
    "/classes/6"
  ],
  "ascendancies": [
    "Warrior1"
  ],
  "evidence": [
    {
      "type": "node_ascendancyId",
      "pointer": "/nodes/60634/ascendancyId",
      "value": "Warrior1",
      "declaration_pointers": [
        "/classes/6/ascendancies/0"
      ],
      "status": "declared"
    }
  ]
}
```

### 공식 원문

이름: Colossal Capacity (null은 원문 null, 빈 문자열·필드 부재와 구분)

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/60634",
    "pointer": "/nodes/60634",
    "source_key": "60634",
    "raw": {
      "id": "AscendancyWarrior1Notable6",
      "skill": 60634,
      "name": "Colossal Capacity",
      "icon": "Art/2DArt/SkillIcons/passives/Titan/TitanAdditionalInventory.png",
      "isNotable": true,
      "ascendancyId": "Warrior1",
      "stats": [
        "Carry a Chest which adds 20 Inventory Slots"
      ],
      "group": 77,
      "orbit": 5,
      "orbitIndex": 48,
      "x": -18392.8,
      "y": 4012.69,
      "out": [
        "27418"
      ],
      "in": [
        "19424"
      ],
      "edges": [
        114,
        111
      ]
    },
    "identifiers": {
      "skill": 60634,
      "id": "AscendancyWarrior1Notable6",
      "name": "Colossal Capacity"
    }
  },
  "source": {
    "commit": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36",
    "version_status": "commit_labeled_0.5.5",
    "sha256": "b52be9c4f17e4114064255ef1b8c58292e9db0e395d95af235a8d3fef0d44642",
    "git_blob_sha1": "04f67f6704c9076ddd4ae6ca67174224dfb72899",
    "bytes": 5140821,
    "local_path": "research/character_source_probe/sources/cb2bea1941d74198815c.bin",
    "manifest": {
      "request_url": "https://raw.githubusercontent.com/grindinggear/poe2-skilltree-export/bd87e6512c92b868542eddfb1ba4ea8b6dc2da36/data.json",
      "final_url": "https://raw.githubusercontent.com/grindinggear/poe2-skilltree-export/bd87e6512c92b868542eddfb1ba4ea8b6dc2da36/data.json",
      "collected_at": "2026-09-16T22:51:32.370314+00:00",
      "http_status": 200,
      "content_type": "text/plain; charset=utf-8",
      "bytes": 5140821,
      "sha256": "b52be9c4f17e4114064255ef1b8c58292e9db0e395d95af235a8d3fef0d44642",
      "path": "sources/cb2bea1941d74198815c.bin",
      "source_kind": "official_repository",
      "version_status": "commit_labeled_0.5.5"
    }
  },
  "nested_ascendancies": [],
  "members": [],
  "owned_override_pairs": [],
  "referencing_override_pairs": [],
  "exceptions": []
}
```

### PoE2DB 한국어 상세

```json
{
  "page_id": "38389652e0982ab5:page",
  "source": {
    "request_url": "https://poe2db.tw/kr/Colossal_Capacity",
    "status": "stored",
    "version_status": "version_unconfirmed",
    "source_row_ids": [
      "e8dc977a9b26fb9e:card:5"
    ],
    "role": "candidate_detail",
    "attempts": [],
    "final_url": "https://poe2db.tw/kr/Colossal_Capacity",
    "collected_at": "2026-09-16T22:53:48.314011+00:00",
    "http_status": 200,
    "content_type": "text/html; charset=utf-8",
    "bytes": 40050,
    "sha256": "a28ade360f5cd3cb6f43eece2164c05fe5aa4fd2efb3d5bad10ee9f69e707ad6",
    "reused_from": "research/character_source_probe/sources/38389652e0982ab55f12.bin",
    "path": "html/38389652e0982ab55f12.html",
    "structure_status": "detail_structure_observed"
  },
  "structure_status": "detail_structure_observed",
  "identifier_status": "identifier_table_observed",
  "official_links": [
    {
      "expression_id": "38389652e0982ab5:table:25561",
      "ids": [
        "AscendancyWarrior1Notable6"
      ],
      "hashes": [
        "60634"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/60634",
          "pointer": "/nodes/60634",
          "object_key": "60634",
          "internal_id": "AscendancyWarrior1Notable6",
          "skill": 60634,
          "name": "Colossal Capacity",
          "id_match": true,
          "hash_match": true,
          "key_string_also_matches": true
        }
      ],
      "site_listed": true,
      "identifier_match_only": true,
      "effect_version_equivalence": "unconfirmed",
      "in_game_verification": "unverified",
      "hash_semantics": "공식 skill 숫자의 문자열과 관측 비교; 의미 동일성/게임 적용 확정 아님",
      "record_id": "38389652e0982ab5:table:25561:official",
      "page_id": "38389652e0982ab5:page",
      "source": {
        "page_id": "38389652e0982ab5:page",
        "source_url": "https://poe2db.tw/kr/Colossal_Capacity",
        "collected_at": "2026-09-16T22:53:48.314011+00:00",
        "sha256": "a28ade360f5cd3cb6f43eece2164c05fe5aa4fd2efb3d5bad10ee9f69e707ad6",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/5",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/38389652e0982ab55f12.html",
        "source_row_ids": [
          "e8dc977a9b26fb9e:card:5"
        ],
        "scope": "index_candidates"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": []
    }
  ]
}
```

본 전직 팝업:

```json
[
  {
    "record_id": "38389652e0982ab5:popup:24069",
    "page_id": "38389652e0982ab5:page",
    "order": 0,
    "raw": {
      "character_start": 24069,
      "character_end": 25022,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">엄청난 역량</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/fbab7841e06ea44460619a2f597280214a1593bafbf2d0bb2dfd43616d2785c1\" href=\"/kr/Titan\">타이탄</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/296179b6c089f9fa3157c51f1a0062563102a76fda14a9204d16c96752074a4c\" href=\"/kr/Warrior\">워리어</a></span></div><div class=\"separator\"></div><div class=\"implicitMod\">소지품 슬롯이 20개인 상자 장착</div>\n        </div>\n\n\n\n        <div>\n            Colossal Capacity\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            엄청난 역량\n        \n    \n    \n        \n            전직: 타이탄캐릭터: 워리어소지품 슬롯이 20개인 상자 장착\n        \n\n\n\n        \n            Colossal Capacity\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "38389652e0982ab5:table:25561"
    ],
    "names": [
      {
        "character_start": 24187,
        "character_end": 24276,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">엄청난 역량</span>\n        </div>",
        "text": "\n            엄청난 역량\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 24354,
        "character_end": 24600,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/fbab7841e06ea44460619a2f597280214a1593bafbf2d0bb2dfd43616d2785c1\" href=\"/kr/Titan\">타이탄</a></span></div>",
        "text": "전직: 타이탄",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 24408,
            "character_end": 24587,
            "html": "<a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/fbab7841e06ea44460619a2f597280214a1593bafbf2d0bb2dfd43616d2785c1\" href=\"/kr/Titan\">타이탄</a>",
            "text": "타이탄",
            "attrs": {
              "class": "Warrior",
              "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/fbab7841e06ea44460619a2f597280214a1593bafbf2d0bb2dfd43616d2785c1",
              "href": "/kr/Titan"
            },
            "url": "https://poe2db.tw/kr/Titan"
          }
        ]
      },
      {
        "character_start": 24600,
        "character_end": 24849,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/296179b6c089f9fa3157c51f1a0062563102a76fda14a9204d16c96752074a4c\" href=\"/kr/Warrior\">워리어</a></span></div>",
        "text": "캐릭터: 워리어",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 24655,
            "character_end": 24836,
            "html": "<a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/296179b6c089f9fa3157c51f1a0062563102a76fda14a9204d16c96752074a4c\" href=\"/kr/Warrior\">워리어</a>",
            "text": "워리어",
            "attrs": {
              "class": "Warrior",
              "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/296179b6c089f9fa3157c51f1a0062563102a76fda14a9204d16c96752074a4c",
              "href": "/kr/Warrior"
            },
            "url": "https://poe2db.tw/kr/Warrior"
          }
        ]
      }
    ]
  }
]
```

본 전직 효과:

- 소지품 슬롯이 20개인 상자 장착 · 38389652e0982ab5:effects:24878

추가 팝업: 전체 0 · 표시 0 · 생략 0

```json
{
  "total": 0,
  "shown": 0,
  "omitted": 0,
  "items": [],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\ascendancy_details\\normalized.json"
}
```

추가 팝업 효과: 전체 0 · 표시 0 · 생략 0

```json
{
  "total": 0,
  "shown": 0,
  "omitted": 0,
  "items": [],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\ascendancy_details\\normalized.json"
}
```

페이지 맥락: 전체 0 · 표시 0 · 생략 0

```json
{
  "total": 0,
  "shown": 0,
  "omitted": 0,
  "items": [],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\ascendancy_details\\normalized.json"
}
```

언어·후속 확인:

```json
{
  "language_links": [
    {
      "record_id": "38389652e0982ab5:language_links:16330",
      "page_id": "38389652e0982ab5:page",
      "order": 0,
      "source": {
        "page_id": "38389652e0982ab5:page",
        "source_url": "https://poe2db.tw/kr/Colossal_Capacity",
        "collected_at": "2026-09-16T22:53:48.314011+00:00",
        "sha256": "a28ade360f5cd3cb6f43eece2164c05fe5aa4fd2efb3d5bad10ee9f69e707ad6",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/5",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/38389652e0982ab55f12.html",
        "source_row_ids": [
          "e8dc977a9b26fb9e:card:5"
        ],
        "scope": "index_candidates"
      },
      "raw": {
        "character_start": 16330,
        "character_end": 16398,
        "html": "<a class=\"dropdown-item\" href=\"/us/Colossal_Capacity\">US English</a>",
        "text": "US English",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/us/Colossal_Capacity"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/us/Colossal_Capacity",
      "hover_url": null
    },
    {
      "record_id": "38389652e0982ab5:language_links:16428",
      "page_id": "38389652e0982ab5:page",
      "order": 1,
      "source": {
        "page_id": "38389652e0982ab5:page",
        "source_url": "https://poe2db.tw/kr/Colossal_Capacity",
        "collected_at": "2026-09-16T22:53:48.314011+00:00",
        "sha256": "a28ade360f5cd3cb6f43eece2164c05fe5aa4fd2efb3d5bad10ee9f69e707ad6",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/5",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/38389652e0982ab55f12.html",
        "source_row_ids": [
          "e8dc977a9b26fb9e:card:5"
        ],
        "scope": "index_candidates"
      },
      "raw": {
        "character_start": 16428,
        "character_end": 16492,
        "html": "<a class=\"dropdown-item\" href=\"/kr/Colossal_Capacity\">KR 한국어</a>",
        "text": "KR 한국어",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/kr/Colossal_Capacity"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/kr/Colossal_Capacity",
      "hover_url": null
    }
  ],
  "english_candidates": [
    {
      "url": "https://poe2db.tw/us/Colossal_Capacity",
      "source_page_id": "38389652e0982ab5:page",
      "language_link_id": "38389652e0982ab5:language_links:16330",
      "status": "not_collected",
      "previous_local_source": {
        "request_url": "https://poe2db.tw/us/Colossal_Capacity",
        "final_url": "https://poe2db.tw/us/Colossal_Capacity",
        "collected_at": "2026-09-16T22:53:48.726319+00:00",
        "http_status": 200,
        "content_type": "text/html; charset=utf-8",
        "bytes": 40083,
        "sha256": "f4ab46775a34171cb5e2bd9f24647367e87f6da064a4be8a3d4b7f63a1ec55d1",
        "path": "sources/06aafaf35d9df598f34d.bin",
        "source_kind": "poe2db_representative",
        "version_status": "version_unconfirmed"
      }
    }
  ],
  "followups": []
}
```

