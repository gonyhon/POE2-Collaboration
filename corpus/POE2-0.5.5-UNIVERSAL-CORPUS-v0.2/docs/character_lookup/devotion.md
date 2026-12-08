# Character System 저장 자료 조회



AUDITED_PARTIAL. 공식 commit_labeled_0.5.5와 PoE2DB version_unconfirmed를 분리합니다. 식별 문자열 일치는 효과·버전 동일성 및 인게임 검증이 아닙니다. override를 적용하지 않았습니다. baseline 0.5는 이번 조회에 포함하지 않습니다.



정상 연결된 검색 결과

전체 1 · 표시 1 · 생략 0



## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/38813

검색 일치 근거:

```json
[
  {
    "space": "poe2db_expression",
    "field": "PassiveSkillsHash",
    "value": "38813",
    "match": "exact",
    "matched_owner": "59d8dd8e66f51da2:page"
  },
  {
    "space": "nodes",
    "field": "record_id",
    "value": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/38813",
    "match": "substring",
    "matched_owner": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/38813"
  },
  {
    "space": "nodes",
    "field": "pointer",
    "value": "/nodes/38813",
    "match": "substring",
    "matched_owner": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/38813"
  },
  {
    "space": "nodes",
    "field": "object_key",
    "value": "38813",
    "match": "exact",
    "matched_owner": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/38813"
  },
  {
    "space": "nodes",
    "field": "skill",
    "value": "38813",
    "match": "exact",
    "matched_owner": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/38813"
  }
]
```

확인된 소속 근거:

```json
{
  "classes": [
    "/classes/8"
  ],
  "ascendancies": [
    "Huntress3"
  ],
  "evidence": [
    {
      "type": "node_ascendancyId",
      "pointer": "/nodes/38813/ascendancyId",
      "value": "Huntress3",
      "declaration_pointers": [
        "/classes/8/ascendancies/2"
      ],
      "status": "declared"
    }
  ]
}
```

### 공식 원문

이름:  (null은 원문 null, 빈 문자열·필드 부재와 구분)

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/38813",
    "pointer": "/nodes/38813",
    "source_key": "38813",
    "raw": {
      "id": null,
      "skill": 38813,
      "name": "",
      "icon": "",
      "stats": [],
      "ascendancyId": "Huntress3",
      "group": 1614,
      "orbit": 0,
      "orbitIndex": 0,
      "x": 21042.4,
      "y": 6772.6,
      "out": [],
      "in": [
        "30100"
      ],
      "edges": [
        6070
      ]
    },
    "identifiers": {
      "skill": 38813,
      "id": null,
      "name": ""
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
  "page_id": "59d8dd8e66f51da2:page",
  "source": {
    "request_url": "https://poe2db.tw/kr/Devotion_to_the_King",
    "status": "stored",
    "version_status": "version_unconfirmed",
    "source_row_ids": [
      "e8dc977a9b26fb9e:card:75"
    ],
    "role": "candidate_detail",
    "attempts": [
      {
        "collected_at": "2026-09-17T15:31:39.808884+00:00",
        "http_status": 200,
        "final_url": "https://poe2db.tw/kr/Devotion_to_the_King",
        "bytes": 41510,
        "sha256": "9bcac4b379e64db99e638200fc8fc430a023d07f39053d8bae85fe01ac08a5c0",
        "path": "responses/59d8dd8e66f51da2903f.1.html"
      }
    ],
    "final_url": "https://poe2db.tw/kr/Devotion_to_the_King",
    "collected_at": "2026-09-17T15:31:39.808884+00:00",
    "http_status": 200,
    "content_type": "text/html; charset=utf-8",
    "bytes": 41510,
    "sha256": "9bcac4b379e64db99e638200fc8fc430a023d07f39053d8bae85fe01ac08a5c0",
    "path": "html/59d8dd8e66f51da2903f.html",
    "structure_status": "detail_structure_observed"
  },
  "structure_status": "detail_structure_observed",
  "identifier_status": "identifier_table_observed",
  "official_links": [
    {
      "expression_id": "59d8dd8e66f51da2:table:25934",
      "ids": [
        "AscendancyHuntress3Notable8"
      ],
      "hashes": [
        "38813"
      ],
      "status": "hash_only_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/38813",
          "pointer": "/nodes/38813",
          "object_key": "38813",
          "internal_id": null,
          "skill": 38813,
          "name": "",
          "id_match": false,
          "hash_match": true,
          "key_string_also_matches": true
        }
      ],
      "site_listed": true,
      "identifier_match_only": true,
      "effect_version_equivalence": "unconfirmed",
      "in_game_verification": "unverified",
      "hash_semantics": "공식 skill 숫자의 문자열과 관측 비교; 의미 동일성/게임 적용 확정 아님",
      "record_id": "59d8dd8e66f51da2:table:25934:official",
      "page_id": "59d8dd8e66f51da2:page",
      "source": {
        "page_id": "59d8dd8e66f51da2:page",
        "source_url": "https://poe2db.tw/kr/Devotion_to_the_King",
        "collected_at": "2026-09-17T15:31:39.808884+00:00",
        "sha256": "9bcac4b379e64db99e638200fc8fc430a023d07f39053d8bae85fe01ac08a5c0",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/75",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/59d8dd8e66f51da2903f.html",
        "source_row_ids": [
          "e8dc977a9b26fb9e:card:75"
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
    "record_id": "59d8dd8e66f51da2:popup:24105",
    "page_id": "59d8dd8e66f51da2:page",
    "order": 0,
    "raw": {
      "character_start": 24105,
      "character_end": 25389,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">왕에 대한 헌신</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Huntress\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/1f348df50d7072cb129fa0c1b466f735d1567a29e353ca27c8690f44ff29b5aa\" href=\"/kr/Ritualist\">리추얼리스트</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Huntress\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/d7df74a13f284c18bee2f802b76c6e46af9417478705251d84faa60de70167fd\" href=\"/kr/Huntress\">헌트리스</a></span></div><div class=\"separator\"></div><div class=\"implicitMod\"><img loading=\"lazy\" src=\"https://cdn.poe2db.tw/image/Art/2DArt/SkillIcons/RitualistQueenInTheMistsSkill.webp\" class=\"grantsSkill\"/> 스킬 부여: <a class=\"gemitem\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_GemEffects_hover/2de97676676ef1d9a14b9d7dd0ce7c7b5da4d01a2e16539b7c002721bc50b8f2\" href=\"/kr/Queens_Procession\">여왕의 행진</a></div>\n        </div>\n\n\n\n        <div>\n            Devotion to the King\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            왕에 대한 헌신\n        \n    \n    \n        \n            전직: 리추얼리스트캐릭터: 헌트리스 스킬 부여: 여왕의 행진\n        \n\n\n\n        \n            Devotion to the King\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "59d8dd8e66f51da2:table:25934"
    ],
    "names": [
      {
        "character_start": 24223,
        "character_end": 24314,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">왕에 대한 헌신</span>\n        </div>",
        "text": "\n            왕에 대한 헌신\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 24392,
        "character_end": 24646,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Huntress\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/1f348df50d7072cb129fa0c1b466f735d1567a29e353ca27c8690f44ff29b5aa\" href=\"/kr/Ritualist\">리추얼리스트</a></span></div>",
        "text": "전직: 리추얼리스트",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 24446,
            "character_end": 24633,
            "html": "<a class=\"Huntress\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/1f348df50d7072cb129fa0c1b466f735d1567a29e353ca27c8690f44ff29b5aa\" href=\"/kr/Ritualist\">리추얼리스트</a>",
            "text": "리추얼리스트",
            "attrs": {
              "class": "Huntress",
              "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/1f348df50d7072cb129fa0c1b466f735d1567a29e353ca27c8690f44ff29b5aa",
              "href": "/kr/Ritualist"
            },
            "url": "https://poe2db.tw/kr/Ritualist"
          }
        ]
      },
      {
        "character_start": 24646,
        "character_end": 24898,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Huntress\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/d7df74a13f284c18bee2f802b76c6e46af9417478705251d84faa60de70167fd\" href=\"/kr/Huntress\">헌트리스</a></span></div>",
        "text": "캐릭터: 헌트리스",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 24701,
            "character_end": 24885,
            "html": "<a class=\"Huntress\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/d7df74a13f284c18bee2f802b76c6e46af9417478705251d84faa60de70167fd\" href=\"/kr/Huntress\">헌트리스</a>",
            "text": "헌트리스",
            "attrs": {
              "class": "Huntress",
              "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/d7df74a13f284c18bee2f802b76c6e46af9417478705251d84faa60de70167fd",
              "href": "/kr/Huntress"
            },
            "url": "https://poe2db.tw/kr/Huntress"
          }
        ]
      }
    ]
  }
]
```

본 전직 효과:

-  스킬 부여: 여왕의 행진 · 59d8dd8e66f51da2:effects:24927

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
      "record_id": "59d8dd8e66f51da2:language_links:16339",
      "page_id": "59d8dd8e66f51da2:page",
      "order": 0,
      "source": {
        "page_id": "59d8dd8e66f51da2:page",
        "source_url": "https://poe2db.tw/kr/Devotion_to_the_King",
        "collected_at": "2026-09-17T15:31:39.808884+00:00",
        "sha256": "9bcac4b379e64db99e638200fc8fc430a023d07f39053d8bae85fe01ac08a5c0",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/75",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/59d8dd8e66f51da2903f.html",
        "source_row_ids": [
          "e8dc977a9b26fb9e:card:75"
        ],
        "scope": "index_candidates"
      },
      "raw": {
        "character_start": 16339,
        "character_end": 16410,
        "html": "<a class=\"dropdown-item\" href=\"/us/Devotion_to_the_King\">US English</a>",
        "text": "US English",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/us/Devotion_to_the_King"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/us/Devotion_to_the_King",
      "hover_url": null
    },
    {
      "record_id": "59d8dd8e66f51da2:language_links:16440",
      "page_id": "59d8dd8e66f51da2:page",
      "order": 1,
      "source": {
        "page_id": "59d8dd8e66f51da2:page",
        "source_url": "https://poe2db.tw/kr/Devotion_to_the_King",
        "collected_at": "2026-09-17T15:31:39.808884+00:00",
        "sha256": "9bcac4b379e64db99e638200fc8fc430a023d07f39053d8bae85fe01ac08a5c0",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/75",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/59d8dd8e66f51da2903f.html",
        "source_row_ids": [
          "e8dc977a9b26fb9e:card:75"
        ],
        "scope": "index_candidates"
      },
      "raw": {
        "character_start": 16440,
        "character_end": 16507,
        "html": "<a class=\"dropdown-item\" href=\"/kr/Devotion_to_the_King\">KR 한국어</a>",
        "text": "KR 한국어",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/kr/Devotion_to_the_King"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/kr/Devotion_to_the_King",
      "hover_url": null
    }
  ],
  "english_candidates": [
    {
      "url": "https://poe2db.tw/us/Devotion_to_the_King",
      "source_page_id": "59d8dd8e66f51da2:page",
      "language_link_id": "59d8dd8e66f51da2:language_links:16339",
      "status": "not_collected",
      "previous_local_source": null
    }
  ],
  "followups": [
    {
      "kind": "link_unconfirmed",
      "page_id": "59d8dd8e66f51da2:page",
      "expression_id": "59d8dd8e66f51da2:table:25934",
      "status": "hash_only_match"
    }
  ]
}
```

