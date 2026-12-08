# Character System 저장 자료 조회



AUDITED_PARTIAL. 공식 commit_labeled_0.5.5와 PoE2DB version_unconfirmed를 분리합니다. 식별 문자열 일치는 효과·버전 동일성 및 인게임 검증이 아닙니다. override를 적용하지 않았습니다. baseline 0.5는 이번 조회에 포함하지 않습니다.



정상 연결된 검색 결과

전체 1 · 표시 1 · 생략 0



## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/22541

검색 일치 근거:

```json
[
  {
    "space": "nodes",
    "field": "name",
    "value": "Heat of the Forge",
    "match": "exact",
    "matched_owner": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/22541"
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
    "Warrior3"
  ],
  "evidence": [
    {
      "type": "node_ascendancyId",
      "pointer": "/nodes/22541/ascendancyId",
      "value": "Warrior3",
      "declaration_pointers": [
        "/classes/6/ascendancies/2"
      ],
      "status": "declared"
    }
  ]
}
```

### 공식 원문

이름: Heat of the Forge (null은 원문 null, 빈 문자열·필드 부재와 구분)

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/22541",
    "pointer": "/nodes/22541",
    "source_key": "22541",
    "raw": {
      "id": "AscendancyWarrior3Notable1",
      "skill": 22541,
      "name": "Heat of the Forge",
      "icon": "Art/2DArt/SkillIcons/passives/SmithofKitava/SmithofKitavaTriggerFireSpellsMeleeWeapon.png",
      "isNotable": true,
      "ascendancyId": "Warrior3",
      "grantedSkill": {
        "realm": "poe2",
        "verified": false,
        "w": 1,
        "h": 1,
        "icon": "https://web.poecdn.com/gen/image/WzI1LDE0LHsiZiI6IjJESXRlbXMvR2Vtcy9OZXcvQmxhbmtHZW0iLCJ3IjoxLCJoIjoxLCJzY2FsZSI6MSwicmVhbG0iOiJwb2UyIn1d/250ec3ed08/BlankGem.png",
        "support": false,
        "league": null,
        "name": "",
        "typeLine": "Fire Spell on Hit",
        "baseType": "Fire Spell on Hit",
        "ilvl": 0,
        "identified": true,
        "properties": [
          {
            "name": "[Buff], [Persistent], [Trigger], [Fire], [Meta]",
            "values": [],
            "displayMode": 0
          },
          {
            "name": "Level",
            "values": [
              [
                "1",
                0
              ]
            ],
            "displayMode": 0,
            "type": 5
          }
        ],
        "secDescrText": "While active, gains [Energy|Energy] when you [Hit] enemies with [Melee] [Attack|Attacks] and triggers socketed [Fire] spells on reaching maximum [Energy|Energy].",
        "gemTabs": [
          {
            "name": null,
            "pages": [
              {
                "stats": [
                  "Gains 3 [Energy] per [Power] of enemies you [Hit] with [Melee] [Attack|Attacks], modified by the percentage of the enemy's [AilmentThreshold|Ailment Threshold] the [Hit] will deal",
                  "Can only socket [Fire] [Spell|Spells]\nTriggers all Socketed [Spell|Spells] and loses all [Energy|Energy] on reaching maximum [Energy|Energy]"
                ],
                "skillName": "Fire Spell on Melee Hit"
              }
            ]
          },
          {
            "name": null,
            "pages": [
              {
                "properties": [],
                "stats": [
                  "Supported Skills Cost nothing",
                  "Socketed Skills deal 10% increased damage",
                  "Has 10 maximum Energy per 0.1 seconds of base cast time of Socketed [Spell|Spells]"
                ],
                "skillName": ""
              }
            ]
          }
        ],
        "gemSkill": "https://web.poecdn.com/gen/image/WzIxLDE0LHsiayI6IjJEQXJ0L1NraWxsSWNvbnMvU21pdGhPZktpdGF2YVRyaWdnZXJGaXJlYmFsbHNTa2lsbEljb24iLCJyZWFsbSI6InBvZTIifV0/a1ca8da3fd/SmithOfKitavaTriggerFireballsSkillIcon.png",
        "descrText": "Place one or more Skill Gems into this Meta Gem's sockets in the Skills Panel. The socketed Skills will be incorporated into the Meta Gem's effect.",
        "frameType": 4,
        "frameTypeId": "Gem"
      },
      "stats": [
        "Grants Skill: <underline>{Fire Spell on Hit}"
      ],
      "group": 5,
      "orbit": 0,
      "orbitIndex": 0,
      "x": -22167.2,
      "y": 6439.13,
      "out": [],
      "in": [
        "5386"
      ],
      "edges": [
        30
      ]
    },
    "identifiers": {
      "skill": 22541,
      "id": "AscendancyWarrior3Notable1",
      "name": "Heat of the Forge"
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
  "page_id": "e69ecd06e3dd9f7b:page",
  "source": {
    "request_url": "https://poe2db.tw/kr/Heat_of_the_Forge",
    "status": "stored",
    "version_status": "version_unconfirmed",
    "source_row_ids": [
      "e8dc977a9b26fb9e:card:16"
    ],
    "role": "candidate_detail",
    "attempts": [
      {
        "collected_at": "2026-09-17T15:30:05.262479+00:00",
        "http_status": 200,
        "final_url": "https://poe2db.tw/kr/Heat_of_the_Forge",
        "bytes": 45784,
        "sha256": "a122e6fb788fa21202b7e12cfee3b03420f216643dff32bda41f21f240eb242c",
        "path": "responses/e69ecd06e3dd9f7b459f.1.html"
      }
    ],
    "final_url": "https://poe2db.tw/kr/Heat_of_the_Forge",
    "collected_at": "2026-09-17T15:30:05.262479+00:00",
    "http_status": 200,
    "content_type": "text/html; charset=utf-8",
    "bytes": 45784,
    "sha256": "a122e6fb788fa21202b7e12cfee3b03420f216643dff32bda41f21f240eb242c",
    "path": "html/e69ecd06e3dd9f7b459f.html",
    "structure_status": "detail_structure_observed"
  },
  "structure_status": "detail_structure_observed",
  "identifier_status": "identifier_table_observed",
  "official_links": [
    {
      "expression_id": "e69ecd06e3dd9f7b:table:25960",
      "ids": [
        "AscendancyWarrior3Notable1"
      ],
      "hashes": [
        "22541"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/22541",
          "pointer": "/nodes/22541",
          "object_key": "22541",
          "internal_id": "AscendancyWarrior3Notable1",
          "skill": 22541,
          "name": "Heat of the Forge",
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
      "record_id": "e69ecd06e3dd9f7b:table:25960:official",
      "page_id": "e69ecd06e3dd9f7b:page",
      "source": {
        "page_id": "e69ecd06e3dd9f7b:page",
        "source_url": "https://poe2db.tw/kr/Heat_of_the_Forge",
        "collected_at": "2026-09-17T15:30:05.262479+00:00",
        "sha256": "a122e6fb788fa21202b7e12cfee3b03420f216643dff32bda41f21f240eb242c",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/16",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/e69ecd06e3dd9f7b459f.html",
        "source_row_ids": [
          "e8dc977a9b26fb9e:card:16"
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
    "record_id": "e69ecd06e3dd9f7b:popup:24096",
    "page_id": "e69ecd06e3dd9f7b:page",
    "order": 0,
    "raw": {
      "character_start": 24096,
      "character_end": 25395,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">대장간의 열기</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/e2866dc24ba2576e67e75fef88958ed06acc9644d37e4ac02b4abb48fa82d3e1\" href=\"/kr/Smith_of_Kitava\">스미스 오브 키타바</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/296179b6c089f9fa3157c51f1a0062563102a76fda14a9204d16c96752074a4c\" href=\"/kr/Warrior\">워리어</a></span></div><div class=\"separator\"></div><div class=\"implicitMod\"><img loading=\"lazy\" src=\"https://cdn.poe2db.tw/image/Art/2DArt/SkillIcons/SmithOfKitavaTriggerFireballsSkillIcon.webp\" class=\"grantsSkill\"/> 스킬 부여: <a class=\"gemitem\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/f68965d38fa68775b95c541b482ba624d9b84ad191020231f1920ffca004ce84\" href=\"/kr/Fire_Spell_on_Hit\">명중 시 화염 주문</a></div>\n        </div>\n\n\n\n        <div>\n            Heat of the Forge\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            대장간의 열기\n        \n    \n    \n        \n            전직: 스미스 오브 키타바캐릭터: 워리어 스킬 부여: 명중 시 화염 주문\n        \n\n\n\n        \n            Heat of the Forge\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "e69ecd06e3dd9f7b:table:25960"
    ],
    "names": [
      {
        "character_start": 24214,
        "character_end": 24304,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">대장간의 열기</span>\n        </div>",
        "text": "\n            대장간의 열기\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 24382,
        "character_end": 24645,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/e2866dc24ba2576e67e75fef88958ed06acc9644d37e4ac02b4abb48fa82d3e1\" href=\"/kr/Smith_of_Kitava\">스미스 오브 키타바</a></span></div>",
        "text": "전직: 스미스 오브 키타바",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 24436,
            "character_end": 24632,
            "html": "<a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/e2866dc24ba2576e67e75fef88958ed06acc9644d37e4ac02b4abb48fa82d3e1\" href=\"/kr/Smith_of_Kitava\">스미스 오브 키타바</a>",
            "text": "스미스 오브 키타바",
            "attrs": {
              "class": "Warrior",
              "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/e2866dc24ba2576e67e75fef88958ed06acc9644d37e4ac02b4abb48fa82d3e1",
              "href": "/kr/Smith_of_Kitava"
            },
            "url": "https://poe2db.tw/kr/Smith_of_Kitava"
          }
        ]
      },
      {
        "character_start": 24645,
        "character_end": 24894,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/296179b6c089f9fa3157c51f1a0062563102a76fda14a9204d16c96752074a4c\" href=\"/kr/Warrior\">워리어</a></span></div>",
        "text": "캐릭터: 워리어",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 24700,
            "character_end": 24881,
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

-  스킬 부여: 명중 시 화염 주문 · e69ecd06e3dd9f7b:effects:24923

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
      "record_id": "e69ecd06e3dd9f7b:language_links:16357",
      "page_id": "e69ecd06e3dd9f7b:page",
      "order": 0,
      "source": {
        "page_id": "e69ecd06e3dd9f7b:page",
        "source_url": "https://poe2db.tw/kr/Heat_of_the_Forge",
        "collected_at": "2026-09-17T15:30:05.262479+00:00",
        "sha256": "a122e6fb788fa21202b7e12cfee3b03420f216643dff32bda41f21f240eb242c",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/16",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/e69ecd06e3dd9f7b459f.html",
        "source_row_ids": [
          "e8dc977a9b26fb9e:card:16"
        ],
        "scope": "index_candidates"
      },
      "raw": {
        "character_start": 16357,
        "character_end": 16425,
        "html": "<a class=\"dropdown-item\" href=\"/us/Heat_of_the_Forge\">US English</a>",
        "text": "US English",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/us/Heat_of_the_Forge"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/us/Heat_of_the_Forge",
      "hover_url": null
    },
    {
      "record_id": "e69ecd06e3dd9f7b:language_links:16455",
      "page_id": "e69ecd06e3dd9f7b:page",
      "order": 1,
      "source": {
        "page_id": "e69ecd06e3dd9f7b:page",
        "source_url": "https://poe2db.tw/kr/Heat_of_the_Forge",
        "collected_at": "2026-09-17T15:30:05.262479+00:00",
        "sha256": "a122e6fb788fa21202b7e12cfee3b03420f216643dff32bda41f21f240eb242c",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/16",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/e69ecd06e3dd9f7b459f.html",
        "source_row_ids": [
          "e8dc977a9b26fb9e:card:16"
        ],
        "scope": "index_candidates"
      },
      "raw": {
        "character_start": 16455,
        "character_end": 16519,
        "html": "<a class=\"dropdown-item\" href=\"/kr/Heat_of_the_Forge\">KR 한국어</a>",
        "text": "KR 한국어",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/kr/Heat_of_the_Forge"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/kr/Heat_of_the_Forge",
      "hover_url": null
    }
  ],
  "english_candidates": [
    {
      "url": "https://poe2db.tw/us/Heat_of_the_Forge",
      "source_page_id": "e69ecd06e3dd9f7b:page",
      "language_link_id": "e69ecd06e3dd9f7b:language_links:16357",
      "status": "not_collected",
      "previous_local_source": null
    }
  ],
  "followups": []
}
```

