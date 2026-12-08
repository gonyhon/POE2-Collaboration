# Character System 저장 자료 조회



AUDITED_PARTIAL. 공식 commit_labeled_0.5.5와 PoE2DB version_unconfirmed를 분리합니다. 식별 문자열 일치는 효과·버전 동일성 및 인게임 검증이 아닙니다. override를 적용하지 않았습니다. baseline 0.5는 이번 조회에 포함하지 않습니다.



정상 연결된 검색 결과

전체 1 · 표시 1 · 생략 0



## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/390

검색 일치 근거:

```json
[
  {
    "space": "skillOverrides",
    "field": "record_id",
    "value": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/390",
    "match": "substring",
    "matched_owner": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/390"
  },
  {
    "space": "skillOverrides",
    "field": "pointer",
    "value": "/skillOverrides/390",
    "match": "exact",
    "matched_owner": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/390"
  }
]
```

확인된 소속 근거:

```json
{
  "classes": [
    "/classes/1"
  ],
  "ascendancies": [
    "Witch3b"
  ],
  "evidence": [
    {
      "type": "node_ascendancyId",
      "pointer": "/skillOverrides/390/ascendancyId",
      "value": "Witch3b",
      "declaration_pointers": [
        "/classes/1/ascendancies/3"
      ],
      "status": "declared"
    },
    {
      "type": "override_owner",
      "owner": "/classes/1/ascendancies/3",
      "class_pointer": "/classes/1",
      "ascendancy_id": "Witch3b",
      "pair_pointer": "/classes/1/ascendancies/3/overridePairs/23352",
      "side": "replacement"
    }
  ]
}
```

### 공식 원문

이름: Rupture the Flesh (null은 원문 null, 빈 문자열·필드 부재와 구분)

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/390",
    "pointer": "/skillOverrides/390",
    "source_key": "390",
    "raw": {
      "id": "AscendancyAltWitch1Notable1",
      "skill": 390,
      "name": "Rupture the Flesh",
      "icon": "Art/2DArt/SkillIcons/passives/Lich/LichCursedEnemiesExplodeChaos.png",
      "isNotable": true,
      "ascendancyId": "Witch3b",
      "stats": [
        "[Curse|Cursed] Enemies Killed by you, or by [Allies] in your [Presence], have a 33% chance to Explode, dealing a quarter of their maximum Life as [Physical] Damage"
      ]
    },
    "identifiers": {
      "skill": 390,
      "id": "AscendancyAltWitch1Notable1",
      "name": "Rupture the Flesh"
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
  "referencing_override_pairs": [
    {
      "side": "replacement",
      "relationship": {
        "relation_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3/overridePairs/23352:override",
        "kind": "override",
        "owner_pointer": "/classes/1/ascendancies/3",
        "owner_record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3",
        "pointer": "/classes/1/ascendancies/3/overridePairs/23352",
        "order": 0,
        "original": {
          "reference_value": "23352",
          "searched_areas": [
            "nodes",
            "skillOverrides"
          ],
          "candidates": [
            {
              "pointer": "/nodes/23352",
              "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/23352",
              "area": "nodes"
            }
          ],
          "status": "resolved_reference"
        },
        "replacement": {
          "reference_value": 390,
          "searched_areas": [
            "nodes",
            "skillOverrides"
          ],
          "candidates": [
            {
              "pointer": "/skillOverrides/390",
              "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/390",
              "area": "skillOverrides"
            }
          ],
          "status": "resolved_reference"
        }
      }
    }
  ],
  "exceptions": []
}
```

### PoE2DB 한국어 상세

```json
{
  "page_id": "e5abcc729e0f7d37:page",
  "source": {
    "request_url": "https://poe2db.tw/kr/Rupture_the_Flesh",
    "status": "stored",
    "version_status": "version_unconfirmed",
    "source_row_ids": [],
    "role": "representative_override",
    "discovery_links": [
      {
        "local_path": "collections/poe2db_ascendancy_details/html/0e0c2c1f5957ab3e09be.html",
        "source_url": "https://poe2db.tw/kr/Abyssal_Lich",
        "link": {
          "character_start": 48180,
          "character_end": 48491,
          "html": "<a href=\"/kr/Rupture_the_Flesh\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_PassiveSkills_hover/38d47a6659134d00594453324a7d198f500510e50659e9f37ac60849d3aa08e0\">\n      <img loading=\"lazy\" src=\"https://cdn.poe2db.tw/image/Art/2DArt/SkillIcons/passives/Lich/LichCursedEnemiesExplodeChaos.webp\">\n    </a>",
          "text": "\n      \n    ",
          "attrs": {
            "href": "/kr/Rupture_the_Flesh",
            "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_PassiveSkills_hover/38d47a6659134d00594453324a7d198f500510e50659e9f37ac60849d3aa08e0"
          },
          "url": "https://poe2db.tw/kr/Rupture_the_Flesh"
        }
      },
      {
        "local_path": "collections/poe2db_ascendancy_details/html/0e0c2c1f5957ab3e09be.html",
        "source_url": "https://poe2db.tw/kr/Abyssal_Lich",
        "link": {
          "character_start": 48541,
          "character_end": 48739,
          "html": "<a class=\"PassiveSkills\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_PassiveSkills_hover/38d47a6659134d00594453324a7d198f500510e50659e9f37ac60849d3aa08e0\" href=\"Rupture_the_Flesh\">살점 파열</a>",
          "text": "살점 파열",
          "attrs": {
            "class": "PassiveSkills",
            "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_PassiveSkills_hover/38d47a6659134d00594453324a7d198f500510e50659e9f37ac60849d3aa08e0",
            "href": "Rupture_the_Flesh"
          },
          "url": "https://poe2db.tw/kr/Rupture_the_Flesh"
        }
      }
    ],
    "attempts": [
      {
        "collected_at": "2026-09-17T15:36:30.086212+00:00",
        "http_status": 200,
        "final_url": "https://poe2db.tw/kr/Rupture_the_Flesh",
        "bytes": 30867,
        "sha256": "673114f29c8097cd1c48ac1b45d6b3c397b9ae42270273dd0b7cb082a016462a",
        "path": "responses/e5abcc729e0f7d37b74f.1.html"
      }
    ],
    "final_url": "https://poe2db.tw/kr/Rupture_the_Flesh",
    "collected_at": "2026-09-17T15:36:30.086212+00:00",
    "http_status": 200,
    "content_type": "text/html; charset=utf-8",
    "bytes": 30867,
    "sha256": "673114f29c8097cd1c48ac1b45d6b3c397b9ae42270273dd0b7cb082a016462a",
    "path": "html/e5abcc729e0f7d37b74f.html",
    "structure_status": "detail_structure_observed"
  },
  "structure_status": "detail_structure_observed",
  "identifier_status": "identifier_table_observed",
  "official_links": [
    {
      "expression_id": "e5abcc729e0f7d37:table:26532",
      "ids": [
        "AscendancyAltWitch1Notable1"
      ],
      "hashes": [
        "390"
      ],
      "status": "id_hash_match",
      "candidate_space": "skillOverrides_candidate",
      "candidates": [
        {
          "area": "skillOverrides",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/390",
          "pointer": "/skillOverrides/390",
          "object_key": "390",
          "internal_id": "AscendancyAltWitch1Notable1",
          "skill": 390,
          "name": "Rupture the Flesh",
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
      "record_id": "e5abcc729e0f7d37:table:26532:official",
      "page_id": "e5abcc729e0f7d37:page",
      "source": {
        "page_id": "e5abcc729e0f7d37:page",
        "source_url": "https://poe2db.tw/kr/Rupture_the_Flesh",
        "collected_at": "2026-09-17T15:36:30.086212+00:00",
        "sha256": "673114f29c8097cd1c48ac1b45d6b3c397b9ae42270273dd0b7cb082a016462a",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/211",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/e5abcc729e0f7d37b74f.html",
        "source_row_ids": [],
        "scope": "representative_extras"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": [
        {
          "relation_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3/overridePairs/23352:override",
          "kind": "override",
          "owner_pointer": "/classes/1/ascendancies/3",
          "owner_record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3",
          "pointer": "/classes/1/ascendancies/3/overridePairs/23352",
          "order": 0,
          "original": {
            "reference_value": "23352",
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/nodes/23352",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/23352",
                "area": "nodes"
              }
            ],
            "status": "resolved_reference"
          },
          "replacement": {
            "reference_value": 390,
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/skillOverrides/390",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/390",
                "area": "skillOverrides"
              }
            ],
            "status": "resolved_reference"
          }
        }
      ]
    }
  ]
}
```

본 전직 팝업:

```json
[
  {
    "record_id": "e5abcc729e0f7d37:popup:24122",
    "page_id": "e5abcc729e0f7d37:page",
    "order": 0,
    "raw": {
      "character_start": 24122,
      "character_end": 25989,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">살점 파열</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/95e90e28374cfca8ddc1357d429cac55b00b5dcd2fe3d07cc6b9417af93e21a8\" href=\"/kr/Abyssal_Lich\">심연의 리치</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div><div class=\"separator\"></div><div class=\"implicitMod\">플레이어 또는 <a data-keyword=\"Presence\" href=\"Presence\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/78faf3639aba03bfa086142ee296d476d866824a5ad67b95f0c08f714243307c\">접근</a>해 있는 <a data-keyword=\"Allies\" href=\"Allies\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/eaae2ee81731f490f4503d1741d9012427b296dd8151e87c877e5b9203d1bf52\">동료들</a>이 처치한 <a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>받은 적이 <span class='mod-value'>33</span>%의 확률로 폭발하여, 생명력 최대치의 1/4을 <a data-keyword=\"Physical\" href=\"Physical_Damage\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/d25f7df2ee8b7becfbff177402e14a4121b97bba3bb7215099c04f58588080bf\">물리</a> 피해로 줌</div>\n        </div>\n\n\n\n        <div>\n            Rupture the Flesh\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            살점 파열\n        \n    \n    \n        \n            전직: 심연의 리치캐릭터: 위치플레이어 또는 접근해 있는 동료들이 처치한 저주받은 적이 33%의 확률로 폭발하여, 생명력 최대치의 1/4을 물리 피해로 줌\n        \n\n\n\n        \n            Rupture the Flesh\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "e5abcc729e0f7d37:table:26532"
    ],
    "names": [
      {
        "character_start": 24240,
        "character_end": 24328,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">살점 파열</span>\n        </div>",
        "text": "\n            살점 파열\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 24406,
        "character_end": 24660,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/95e90e28374cfca8ddc1357d429cac55b00b5dcd2fe3d07cc6b9417af93e21a8\" href=\"/kr/Abyssal_Lich\">심연의 리치</a></span></div>",
        "text": "전직: 심연의 리치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 24460,
            "character_end": 24647,
            "html": "<a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/95e90e28374cfca8ddc1357d429cac55b00b5dcd2fe3d07cc6b9417af93e21a8\" href=\"/kr/Abyssal_Lich\">심연의 리치</a>",
            "text": "심연의 리치",
            "attrs": {
              "class": "Witch",
              "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/95e90e28374cfca8ddc1357d429cac55b00b5dcd2fe3d07cc6b9417af93e21a8",
              "href": "/kr/Abyssal_Lich"
            },
            "url": "https://poe2db.tw/kr/Abyssal_Lich"
          }
        ]
      },
      {
        "character_start": 24660,
        "character_end": 24904,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div>",
        "text": "캐릭터: 위치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 24715,
            "character_end": 24891,
            "html": "<a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a>",
            "text": "위치",
            "attrs": {
              "class": "Witch",
              "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7",
              "href": "/kr/Witch"
            },
            "url": "https://poe2db.tw/kr/Witch"
          }
        ]
      }
    ]
  }
]
```

본 전직 효과:

- 플레이어 또는 접근해 있는 동료들이 처치한 저주받은 적이 33%의 확률로 폭발하여, 생명력 최대치의 1/4을 물리 피해로 줌 · e5abcc729e0f7d37:effects:24933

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
      "record_id": "e5abcc729e0f7d37:language_links:16383",
      "page_id": "e5abcc729e0f7d37:page",
      "order": 0,
      "source": {
        "page_id": "e5abcc729e0f7d37:page",
        "source_url": "https://poe2db.tw/kr/Rupture_the_Flesh",
        "collected_at": "2026-09-17T15:36:30.086212+00:00",
        "sha256": "673114f29c8097cd1c48ac1b45d6b3c397b9ae42270273dd0b7cb082a016462a",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/211",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/e5abcc729e0f7d37b74f.html",
        "source_row_ids": [],
        "scope": "representative_extras"
      },
      "raw": {
        "character_start": 16383,
        "character_end": 16451,
        "html": "<a class=\"dropdown-item\" href=\"/us/Rupture_the_Flesh\">US English</a>",
        "text": "US English",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/us/Rupture_the_Flesh"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/us/Rupture_the_Flesh",
      "hover_url": null
    },
    {
      "record_id": "e5abcc729e0f7d37:language_links:16481",
      "page_id": "e5abcc729e0f7d37:page",
      "order": 1,
      "source": {
        "page_id": "e5abcc729e0f7d37:page",
        "source_url": "https://poe2db.tw/kr/Rupture_the_Flesh",
        "collected_at": "2026-09-17T15:36:30.086212+00:00",
        "sha256": "673114f29c8097cd1c48ac1b45d6b3c397b9ae42270273dd0b7cb082a016462a",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/211",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/e5abcc729e0f7d37b74f.html",
        "source_row_ids": [],
        "scope": "representative_extras"
      },
      "raw": {
        "character_start": 16481,
        "character_end": 16545,
        "html": "<a class=\"dropdown-item\" href=\"/kr/Rupture_the_Flesh\">KR 한국어</a>",
        "text": "KR 한국어",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/kr/Rupture_the_Flesh"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/kr/Rupture_the_Flesh",
      "hover_url": null
    }
  ],
  "english_candidates": [
    {
      "url": "https://poe2db.tw/us/Rupture_the_Flesh",
      "source_page_id": "e5abcc729e0f7d37:page",
      "language_link_id": "e5abcc729e0f7d37:language_links:16383",
      "status": "not_collected",
      "previous_local_source": null
    }
  ],
  "followups": [
    {
      "kind": "representative_scope",
      "page_id": "e5abcc729e0f7d37:page",
      "expression_id": "e5abcc729e0f7d37:table:26532",
      "status": "id_hash_match",
      "reason": "정상 대체 레코드 후보; 적용/버전은 후속 확인, 연결 실패 아님"
    }
  ]
}
```

