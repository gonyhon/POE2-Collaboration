# Character System 저장 자료 조회



AUDITED_PARTIAL. 공식 commit_labeled_0.5.5와 PoE2DB version_unconfirmed를 분리합니다. 식별 문자열 일치는 효과·버전 동일성 및 인게임 검증이 아닙니다. override를 적용하지 않았습니다. baseline 0.5는 이번 조회에 포함하지 않습니다.



정상 연결된 검색 결과

전체 2 · 표시 2 · 생략 0



## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/6/ascendancies/0

검색 일치 근거:

```json
[
  {
    "space": "ascendancies",
    "field": "name",
    "value": "Titan",
    "match": "exact",
    "matched_owner": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/6/ascendancies/0"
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
      "type": "nested_ascendancy",
      "pointer": "/classes/6/ascendancies/0",
      "owner": "/classes/6"
    }
  ]
}
```

### 공식 원문

이름: Titan (null은 원문 null, 빈 문자열·필드 부재와 구분)

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/6/ascendancies/0",
    "pointer": "/classes/6/ascendancies/0",
    "source_key": 0,
    "raw": {
      "id": "Warrior1",
      "name": "Titan",
      "image": "Art/2DArt/BaseClassIllustrations/TitanAscendancy.png",
      "offsetX": 1153.55,
      "offsetY": -666,
      "flavourText": "Incredible might has always laid buried within you. Now is the time to rise.",
      "flavourTextColour": "f6b88a",
      "flavourTextSize": 135,
      "flavourTextRect": {
        "x": 0,
        "y": -600,
        "width": 1000,
        "height": 500
      },
      "overridePairs": []
    },
    "identifiers": {
      "id": "Warrior1",
      "name": "Titan"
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
  "members": [
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/24807",
      "pointer": "/nodes/24807",
      "area": "nodes",
      "name": "Stone Skin",
      "id": "AscendancyWarrior1Notable8",
      "skill": 24807,
      "evidence": [
        {
          "type": "node_ascendancyId",
          "pointer": "/nodes/24807/ascendancyId",
          "value": "Warrior1",
          "declaration_pointers": [
            "/classes/6/ascendancies/0"
          ],
          "status": "declared"
        }
      ]
    },
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/38014",
      "pointer": "/nodes/38014",
      "area": "nodes",
      "name": "Slam Area of Effect",
      "id": "AscendancyWarrior1Small2",
      "skill": 38014,
      "evidence": [
        {
          "type": "node_ascendancyId",
          "pointer": "/nodes/38014/ascendancyId",
          "value": "Warrior1",
          "declaration_pointers": [
            "/classes/6/ascendancies/0"
          ],
          "status": "declared"
        }
      ]
    },
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/42275",
      "pointer": "/nodes/42275",
      "area": "nodes",
      "name": "Earthbreaker",
      "id": "AscendancyWarrior1Notable1",
      "skill": 42275,
      "evidence": [
        {
          "type": "node_ascendancyId",
          "pointer": "/nodes/42275/ascendancyId",
          "value": "Warrior1",
          "declaration_pointers": [
            "/classes/6/ascendancies/0"
          ],
          "status": "declared"
        }
      ]
    },
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/3762",
      "pointer": "/nodes/3762",
      "area": "nodes",
      "name": "Ancestral Empowerment",
      "id": "AscendancyWarrior1Notable2",
      "skill": 3762,
      "evidence": [
        {
          "type": "node_ascendancyId",
          "pointer": "/nodes/3762/ascendancyId",
          "value": "Warrior1",
          "declaration_pointers": [
            "/classes/6/ascendancies/0"
          ],
          "status": "declared"
        }
      ]
    },
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/59540",
      "pointer": "/nodes/59540",
      "area": "nodes",
      "name": "Mountain Splitter",
      "id": "AscendancyWarrior1Notable3",
      "skill": 59540,
      "evidence": [
        {
          "type": "node_ascendancyId",
          "pointer": "/nodes/59540/ascendancyId",
          "value": "Warrior1",
          "declaration_pointers": [
            "/classes/6/ascendancies/0"
          ],
          "status": "declared"
        }
      ]
    },
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/30115",
      "pointer": "/nodes/30115",
      "area": "nodes",
      "name": "Hulking Form",
      "id": "AscendancyWarrior1Notable5",
      "skill": 30115,
      "evidence": [
        {
          "type": "node_ascendancyId",
          "pointer": "/nodes/30115/ascendancyId",
          "value": "Warrior1",
          "declaration_pointers": [
            "/classes/6/ascendancies/0"
          ],
          "status": "declared"
        }
      ]
    },
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/60634",
      "pointer": "/nodes/60634",
      "area": "nodes",
      "name": "Colossal Capacity",
      "id": "AscendancyWarrior1Notable6",
      "skill": 60634,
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
    },
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/35453",
      "pointer": "/nodes/35453",
      "area": "nodes",
      "name": "Slam Area of Effect",
      "id": "AscendancyWarrior1Small1",
      "skill": 35453,
      "evidence": [
        {
          "type": "node_ascendancyId",
          "pointer": "/nodes/35453/ascendancyId",
          "value": "Warrior1",
          "declaration_pointers": [
            "/classes/6/ascendancies/0"
          ],
          "status": "declared"
        }
      ]
    },
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/13715",
      "pointer": "/nodes/13715",
      "area": "nodes",
      "name": "Stun Buildup",
      "id": "AscendancyWarrior1Small3",
      "skill": 13715,
      "evidence": [
        {
          "type": "node_ascendancyId",
          "pointer": "/nodes/13715/ascendancyId",
          "value": "Warrior1",
          "declaration_pointers": [
            "/classes/6/ascendancies/0"
          ],
          "status": "declared"
        }
      ]
    },
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/19424",
      "pointer": "/nodes/19424",
      "area": "nodes",
      "name": "Strength",
      "id": "AscendancyWarrior1Small5",
      "skill": 19424,
      "evidence": [
        {
          "type": "node_ascendancyId",
          "pointer": "/nodes/19424/ascendancyId",
          "value": "Warrior1",
          "declaration_pointers": [
            "/classes/6/ascendancies/0"
          ],
          "status": "declared"
        }
      ]
    },
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/27418",
      "pointer": "/nodes/27418",
      "area": "nodes",
      "name": "Strength",
      "id": "AscendancyWarrior1Small6",
      "skill": 27418,
      "evidence": [
        {
          "type": "node_ascendancyId",
          "pointer": "/nodes/27418/ascendancyId",
          "value": "Warrior1",
          "declaration_pointers": [
            "/classes/6/ascendancies/0"
          ],
          "status": "declared"
        }
      ]
    },
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/51690",
      "pointer": "/nodes/51690",
      "area": "nodes",
      "name": "Life Regeneration",
      "id": "AscendancyWarrior1Small7",
      "skill": 51690,
      "evidence": [
        {
          "type": "node_ascendancyId",
          "pointer": "/nodes/51690/ascendancyId",
          "value": "Warrior1",
          "declaration_pointers": [
            "/classes/6/ascendancies/0"
          ],
          "status": "declared"
        }
      ]
    },
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/29323",
      "pointer": "/nodes/29323",
      "area": "nodes",
      "name": "Armour",
      "id": "AscendancyWarrior1Small8",
      "skill": 29323,
      "evidence": [
        {
          "type": "node_ascendancyId",
          "pointer": "/nodes/29323/ascendancyId",
          "value": "Warrior1",
          "declaration_pointers": [
            "/classes/6/ascendancies/0"
          ],
          "status": "declared"
        }
      ]
    },
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/32534",
      "pointer": "/nodes/32534",
      "area": "nodes",
      "name": "Titan",
      "id": "AscendancyWarrior1Start",
      "skill": 32534,
      "evidence": [
        {
          "type": "node_ascendancyId",
          "pointer": "/nodes/32534/ascendancyId",
          "value": "Warrior1",
          "declaration_pointers": [
            "/classes/6/ascendancies/0"
          ],
          "status": "declared"
        }
      ]
    },
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/12000",
      "pointer": "/nodes/12000",
      "area": "nodes",
      "name": "Mysterious Lineage",
      "id": "AscendancyWarrior1Notable7",
      "skill": 12000,
      "evidence": [
        {
          "type": "node_ascendancyId",
          "pointer": "/nodes/12000/ascendancyId",
          "value": "Warrior1",
          "declaration_pointers": [
            "/classes/6/ascendancies/0"
          ],
          "status": "declared"
        }
      ]
    },
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/59372",
      "pointer": "/nodes/59372",
      "area": "nodes",
      "name": "Crushing Impacts",
      "id": "AscendancyWarrior1Notable4",
      "skill": 59372,
      "evidence": [
        {
          "type": "node_ascendancyId",
          "pointer": "/nodes/59372/ascendancyId",
          "value": "Warrior1",
          "declaration_pointers": [
            "/classes/6/ascendancies/0"
          ],
          "status": "declared"
        }
      ]
    },
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/56842",
      "pointer": "/nodes/56842",
      "area": "nodes",
      "name": "Stun Buildup",
      "id": "AscendancyWarrior1Small4",
      "skill": 56842,
      "evidence": [
        {
          "type": "node_ascendancyId",
          "pointer": "/nodes/56842/ascendancyId",
          "value": "Warrior1",
          "declaration_pointers": [
            "/classes/6/ascendancies/0"
          ],
          "status": "declared"
        }
      ]
    }
  ],
  "owned_override_pairs": [],
  "referencing_override_pairs": [],
  "exceptions": []
}
```

한국어 상세: not_observed_for_official_record (기능 부재나 값 0을 뜻하지 않음)

## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/32534

검색 일치 근거:

```json
[
  {
    "space": "poe2db_page",
    "field": "URL",
    "value": "https://poe2db.tw/kr/Titan",
    "match": "substring",
    "matched_owner": "bceaeed8c1f2c446:page"
  },
  {
    "space": "poe2db_page",
    "field": "URL_slug",
    "value": "Titan",
    "match": "exact",
    "matched_owner": "bceaeed8c1f2c446:page"
  },
  {
    "space": "nodes",
    "field": "name",
    "value": "Titan",
    "match": "exact",
    "matched_owner": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/32534"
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
      "pointer": "/nodes/32534/ascendancyId",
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

이름: Titan (null은 원문 null, 빈 문자열·필드 부재와 구분)

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/32534",
    "pointer": "/nodes/32534",
    "source_key": "32534",
    "raw": {
      "id": "AscendancyWarrior1Start",
      "skill": 32534,
      "name": "Titan",
      "icon": "Art/2DArt/SkillIcons/passives/damage.png",
      "ascendancyId": "Warrior1",
      "isAscendancyStart": true,
      "stats": [],
      "group": 77,
      "orbit": 9,
      "orbitIndex": 96,
      "x": -18967,
      "y": 4344.19,
      "out": [
        "35453",
        "19424",
        "13715",
        "51690",
        "29323"
      ],
      "in": [
        "47175"
      ],
      "edges": [
        2820,
        118,
        119,
        120,
        121,
        122
      ]
    },
    "identifiers": {
      "skill": 32534,
      "id": "AscendancyWarrior1Start",
      "name": "Titan"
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
  "page_id": "bceaeed8c1f2c446:page",
  "source": {
    "request_url": "https://poe2db.tw/kr/Titan",
    "status": "stored",
    "version_status": "version_unconfirmed",
    "source_row_ids": [],
    "role": "representative_start",
    "attempts": [],
    "final_url": "https://poe2db.tw/kr/Titan",
    "collected_at": "2026-09-16T22:52:43.947436+00:00",
    "http_status": 200,
    "content_type": "text/html; charset=utf-8",
    "bytes": 76832,
    "sha256": "c2bd2d8ff25886028a8296ef450399872589bd9d704575c7b186b117a8f1cba3",
    "reused_from": "research/character_source_probe/sources/bceaeed8c1f2c446d71b.bin",
    "path": "html/bceaeed8c1f2c446d71b.html",
    "structure_status": "detail_structure_observed"
  },
  "structure_status": "detail_structure_observed",
  "identifier_status": "identifier_table_observed",
  "official_links": [
    {
      "expression_id": "bceaeed8c1f2c446:table:61450",
      "ids": [
        "AscendancyWarrior1Start"
      ],
      "hashes": [
        "32534"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/32534",
          "pointer": "/nodes/32534",
          "object_key": "32534",
          "internal_id": "AscendancyWarrior1Start",
          "skill": 32534,
          "name": "Titan",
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
      "record_id": "bceaeed8c1f2c446:table:61450:official",
      "page_id": "bceaeed8c1f2c446:page",
      "source": {
        "page_id": "bceaeed8c1f2c446:page",
        "source_url": "https://poe2db.tw/kr/Titan",
        "collected_at": "2026-09-16T22:52:43.947436+00:00",
        "sha256": "c2bd2d8ff25886028a8296ef450399872589bd9d704575c7b186b117a8f1cba3",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/209",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/bceaeed8c1f2c446d71b.html",
        "source_row_ids": [],
        "scope": "representative_extras"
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
    "record_id": "bceaeed8c1f2c446:popup:60083",
    "page_id": "bceaeed8c1f2c446:page",
    "order": 1,
    "raw": {
      "character_start": 60083,
      "character_end": 60943,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">타이탄</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/fbab7841e06ea44460619a2f597280214a1593bafbf2d0bb2dfd43616d2785c1\" href=\"/kr/Titan\">타이탄</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/296179b6c089f9fa3157c51f1a0062563102a76fda14a9204d16c96752074a4c\" href=\"/kr/Warrior\">워리어</a></span></div>\n        </div>\n\n\n\n        <div>\n            Titan\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            타이탄\n        \n    \n    \n        \n            전직: 타이탄캐릭터: 워리어\n        \n\n\n\n        \n            Titan\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "bceaeed8c1f2c446:table:61450"
    ],
    "names": [
      {
        "character_start": 60201,
        "character_end": 60287,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">타이탄</span>\n        </div>",
        "text": "\n            타이탄\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 60365,
        "character_end": 60611,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/fbab7841e06ea44460619a2f597280214a1593bafbf2d0bb2dfd43616d2785c1\" href=\"/kr/Titan\">타이탄</a></span></div>",
        "text": "전직: 타이탄",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 60419,
            "character_end": 60598,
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
        "character_start": 60611,
        "character_end": 60860,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/296179b6c089f9fa3157c51f1a0062563102a76fda14a9204d16c96752074a4c\" href=\"/kr/Warrior\">워리어</a></span></div>",
        "text": "캐릭터: 워리어",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 60666,
            "character_end": 60847,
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

추가 팝업: 전체 1 · 표시 1 · 생략 0

```json
{
  "total": 1,
  "shown": 1,
  "omitted": 0,
  "items": [
    {
      "record_id": "bceaeed8c1f2c446:popup:34939",
      "page_id": "bceaeed8c1f2c446:page",
      "order": 0,
      "raw": {
        "character_start": 34939,
        "character_end": 35689,
        "html": "<div class=\"newItemPopup NormalItemPopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">타이탄</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/296179b6c089f9fa3157c51f1a0062563102a76fda14a9204d16c96752074a4c\" href=\"/kr/Warrior\">워리어</a></span></div>\n        </div>\n\n        <div class=\"separator\"></div>\n        <div class=\"FlavourText\">\n            네 안에는 언제나 경이로운 힘이 잠들어 있었다. 지금이 바로 깨어날 시간이다.\n        </div>\n\n\n        <div>\n            Titan\n        </div>\n    </div>\n</div>",
        "text": "\n    \n\n        \n            타이탄\n        \n    \n    \n        \n            캐릭터: 워리어\n        \n\n        \n        \n            네 안에는 언제나 경이로운 힘이 잠들어 있었다. 지금이 바로 깨어날 시간이다.\n        \n\n\n        \n            Titan\n        \n    \n",
        "tag": "div",
        "attrs": {
          "class": "newItemPopup NormalItemPopup item-popup--poe2 "
        }
      },
      "popup_type": "NormalItemPopup",
      "popup_id": null,
      "role": "embedded_additional_popup",
      "expression_ids": [],
      "names": [
        {
          "character_start": 35050,
          "character_end": 35136,
          "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">타이탄</span>\n        </div>",
          "text": "\n            타이탄\n        ",
          "tag": "div",
          "attrs": {
            "class": "itemName typeLine"
          }
        }
      ],
      "properties": [
        {
          "character_start": 35214,
          "character_end": 35463,
          "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/296179b6c089f9fa3157c51f1a0062563102a76fda14a9204d16c96752074a4c\" href=\"/kr/Warrior\">워리어</a></span></div>",
          "text": "캐릭터: 워리어",
          "tag": "div",
          "attrs": {
            "class": "property"
          },
          "links": [
            {
              "character_start": 35269,
              "character_end": 35450,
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
  ],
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

페이지 맥락: 전체 15 · 표시 1 · 생략 14

```json
{
  "total": 15,
  "shown": 1,
  "omitted": 14,
  "items": [
    {
      "record_id": "bceaeed8c1f2c446:effects:38603",
      "page_id": "bceaeed8c1f2c446:page",
      "order": 0,
      "raw": {
        "character_start": 38603,
        "character_end": 38884,
        "html": "<div class=\"implicitMod\"><a data-keyword=\"Slam\" href=\"Slams\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/b571bae569e3835d7f72ff910b2aeea6f9490b7c5d7a07100b322f9d296d76f5\">강타</a> 스킬의 효과 범위 <span class='mod-value'>8</span>% 증가</div>",
        "text": "강타 스킬의 효과 범위 8% 증가",
        "tag": "div",
        "attrs": {
          "class": "implicitMod"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context"
    }
  ],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\ascendancy_details\\normalized.json"
}
```

언어·후속 확인:

```json
{
  "language_links": [
    {
      "record_id": "bceaeed8c1f2c446:language_links:16212",
      "page_id": "bceaeed8c1f2c446:page",
      "order": 0,
      "source": {
        "page_id": "bceaeed8c1f2c446:page",
        "source_url": "https://poe2db.tw/kr/Titan",
        "collected_at": "2026-09-16T22:52:43.947436+00:00",
        "sha256": "c2bd2d8ff25886028a8296ef450399872589bd9d704575c7b186b117a8f1cba3",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/209",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/bceaeed8c1f2c446d71b.html",
        "source_row_ids": [],
        "scope": "representative_extras"
      },
      "raw": {
        "character_start": 16212,
        "character_end": 16268,
        "html": "<a class=\"dropdown-item\" href=\"/us/Titan\">US English</a>",
        "text": "US English",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/us/Titan"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/us/Titan",
      "hover_url": null
    },
    {
      "record_id": "bceaeed8c1f2c446:language_links:16298",
      "page_id": "bceaeed8c1f2c446:page",
      "order": 1,
      "source": {
        "page_id": "bceaeed8c1f2c446:page",
        "source_url": "https://poe2db.tw/kr/Titan",
        "collected_at": "2026-09-16T22:52:43.947436+00:00",
        "sha256": "c2bd2d8ff25886028a8296ef450399872589bd9d704575c7b186b117a8f1cba3",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/209",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/bceaeed8c1f2c446d71b.html",
        "source_row_ids": [],
        "scope": "representative_extras"
      },
      "raw": {
        "character_start": 16298,
        "character_end": 16350,
        "html": "<a class=\"dropdown-item\" href=\"/kr/Titan\">KR 한국어</a>",
        "text": "KR 한국어",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/kr/Titan"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/kr/Titan",
      "hover_url": null
    }
  ],
  "english_candidates": [
    {
      "url": "https://poe2db.tw/us/Titan",
      "source_page_id": "bceaeed8c1f2c446:page",
      "language_link_id": "bceaeed8c1f2c446:language_links:16212",
      "status": "not_collected",
      "previous_local_source": {
        "request_url": "https://poe2db.tw/us/Titan",
        "final_url": "https://poe2db.tw/us/Titan",
        "collected_at": "2026-09-16T22:53:27.265697+00:00",
        "http_status": 200,
        "content_type": "text/html; charset=utf-8",
        "bytes": 78367,
        "sha256": "5f1f71d5057232e05a67b398bb59668112207b00b144a817450ee6fdb5526209",
        "path": "sources/ac3518c02c36e6f73423.bin",
        "source_kind": "poe2db_representative",
        "version_status": "version_unconfirmed"
      }
    }
  ],
  "followups": []
}
```

