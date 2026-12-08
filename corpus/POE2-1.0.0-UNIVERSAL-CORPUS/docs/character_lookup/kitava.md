# Character System 저장 자료 조회



AUDITED_PARTIAL. 공식 commit_labeled_0.5.5와 PoE2DB version_unconfirmed를 분리합니다. 식별 문자열 일치는 효과·버전 동일성 및 인게임 검증이 아닙니다. override를 적용하지 않았습니다. baseline 0.5는 이번 조회에 포함하지 않습니다.



정상 연결된 검색 결과

전체 2 · 표시 2 · 생략 0



## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/16276

검색 일치 근거:

```json
[
  {
    "space": "poe2db_popup_name",
    "field": "name",
    "value": "키타바의 각인",
    "match": "exact",
    "matched_owner": "59d4393d41430b3d:page"
  },
  {
    "space": "poe2db_page_context",
    "field": "heading",
    "value": "키타바의 각인",
    "match": "exact",
    "matched_owner": "59d4393d41430b3d:page"
  },
  {
    "space": "poe2db_source_row",
    "field": "korean_title",
    "value": "키타바의 각인",
    "match": "exact",
    "matched_owner": "59d4393d41430b3d:page"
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
      "pointer": "/nodes/16276/ascendancyId",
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

이름: Kitavan Imprint (null은 원문 null, 빈 문자열·필드 부재와 구분)

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/16276",
    "pointer": "/nodes/16276",
    "source_key": "16276",
    "raw": {
      "id": "AscendancyWarrior3Notable6_2",
      "skill": 16276,
      "name": "Kitavan Imprint",
      "icon": "Art/2DArt/SkillIcons/passives/SmithofKitava/SmithOfKitavaNormalArmourBonus2.png",
      "isNotable": true,
      "hideConnection": true,
      "ascendancyId": "Warrior3",
      "stats": [
        "Body Armour grants 60% increased [Glory] generation"
      ],
      "group": 57,
      "orbit": 0,
      "orbitIndex": 0,
      "x": -20110.7,
      "y": 7558.75,
      "out": [],
      "in": [
        "9988"
      ],
      "edges": [
        59
      ]
    },
    "identifiers": {
      "skill": 16276,
      "id": "AscendancyWarrior3Notable6_2",
      "name": "Kitavan Imprint"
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
  "page_id": "59d4393d41430b3d:page",
  "source": {
    "request_url": "https://poe2db.tw/kr/Kitavan_Imprint",
    "status": "stored",
    "version_status": "version_unconfirmed",
    "source_row_ids": [
      "e8dc977a9b26fb9e:card:23"
    ],
    "role": "candidate_detail",
    "attempts": [
      {
        "collected_at": "2026-09-17T15:30:16.352817+00:00",
        "http_status": 200,
        "final_url": "https://poe2db.tw/kr/Kitavan_Imprint",
        "bytes": 45814,
        "sha256": "3808779706fe172c57c2db0619269410b573c1098a3fdafb808d947a73b1c437",
        "path": "responses/59d4393d41430b3da49e.1.html"
      }
    ],
    "final_url": "https://poe2db.tw/kr/Kitavan_Imprint",
    "collected_at": "2026-09-17T15:30:16.352817+00:00",
    "http_status": 200,
    "content_type": "text/html; charset=utf-8",
    "bytes": 45814,
    "sha256": "3808779706fe172c57c2db0619269410b573c1098a3fdafb808d947a73b1c437",
    "path": "html/59d4393d41430b3da49e.html",
    "structure_status": "detail_structure_observed"
  },
  "structure_status": "detail_structure_observed",
  "identifier_status": "identifier_table_observed",
  "official_links": [
    {
      "expression_id": "59d4393d41430b3d:table:26002",
      "ids": [
        "AscendancyWarrior3Notable6_2"
      ],
      "hashes": [
        "16276"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/16276",
          "pointer": "/nodes/16276",
          "object_key": "16276",
          "internal_id": "AscendancyWarrior3Notable6_2",
          "skill": 16276,
          "name": "Kitavan Imprint",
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
      "record_id": "59d4393d41430b3d:table:26002:official",
      "page_id": "59d4393d41430b3d:page",
      "source": {
        "page_id": "59d4393d41430b3d:page",
        "source_url": "https://poe2db.tw/kr/Kitavan_Imprint",
        "collected_at": "2026-09-17T15:30:16.352817+00:00",
        "sha256": "3808779706fe172c57c2db0619269410b573c1098a3fdafb808d947a73b1c437",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/23",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/59d4393d41430b3da49e.html",
        "source_row_ids": [
          "e8dc977a9b26fb9e:card:23"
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
    "record_id": "59d4393d41430b3d:popup:24123",
    "page_id": "59d4393d41430b3d:page",
    "order": 0,
    "raw": {
      "character_start": 24123,
      "character_end": 25445,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">키타바의 각인</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/e2866dc24ba2576e67e75fef88958ed06acc9644d37e4ac02b4abb48fa82d3e1\" href=\"/kr/Smith_of_Kitava\">스미스 오브 키타바</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/296179b6c089f9fa3157c51f1a0062563102a76fda14a9204d16c96752074a4c\" href=\"/kr/Warrior\">워리어</a></span></div><div class=\"separator\"></div><div class=\"implicitMod\">갑옷이 <a data-keyword=\"Glory\" href=\"Glory\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/45fafe5a647c0bcac2a3e168ad4b71713376abdb29f288aaf9981064ab002363\">영광</a> 생성 <span class='mod-value'>60</span>% 증가 효과 부여</div><div class=\"implicitMod\"><span class=\"secondary\">base physical damage reduction rating no display [200]</span></div>\n        </div>\n\n\n\n        <div>\n            Kitavan Imprint\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            키타바의 각인\n        \n    \n    \n        \n            전직: 스미스 오브 키타바캐릭터: 워리어갑옷이 영광 생성 60% 증가 효과 부여base physical damage reduction rating no display [200]\n        \n\n\n\n        \n            Kitavan Imprint\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "59d4393d41430b3d:table:26002"
    ],
    "names": [
      {
        "character_start": 24241,
        "character_end": 24331,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">키타바의 각인</span>\n        </div>",
        "text": "\n            키타바의 각인\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 24409,
        "character_end": 24672,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/e2866dc24ba2576e67e75fef88958ed06acc9644d37e4ac02b4abb48fa82d3e1\" href=\"/kr/Smith_of_Kitava\">스미스 오브 키타바</a></span></div>",
        "text": "전직: 스미스 오브 키타바",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 24463,
            "character_end": 24659,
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
        "character_start": 24672,
        "character_end": 24921,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/296179b6c089f9fa3157c51f1a0062563102a76fda14a9204d16c96752074a4c\" href=\"/kr/Warrior\">워리어</a></span></div>",
        "text": "캐릭터: 워리어",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 24727,
            "character_end": 24908,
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

- 갑옷이 영광 생성 60% 증가 효과 부여 · 59d4393d41430b3d:effects:24950

- base physical damage reduction rating no display \[200\] · 59d4393d41430b3d:effects:25236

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
      "record_id": "59d4393d41430b3d:language_links:16402",
      "page_id": "59d4393d41430b3d:page",
      "order": 0,
      "source": {
        "page_id": "59d4393d41430b3d:page",
        "source_url": "https://poe2db.tw/kr/Kitavan_Imprint",
        "collected_at": "2026-09-17T15:30:16.352817+00:00",
        "sha256": "3808779706fe172c57c2db0619269410b573c1098a3fdafb808d947a73b1c437",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/23",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/59d4393d41430b3da49e.html",
        "source_row_ids": [
          "e8dc977a9b26fb9e:card:23"
        ],
        "scope": "index_candidates"
      },
      "raw": {
        "character_start": 16402,
        "character_end": 16468,
        "html": "<a class=\"dropdown-item\" href=\"/us/Kitavan_Imprint\">US English</a>",
        "text": "US English",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/us/Kitavan_Imprint"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/us/Kitavan_Imprint",
      "hover_url": null
    },
    {
      "record_id": "59d4393d41430b3d:language_links:16498",
      "page_id": "59d4393d41430b3d:page",
      "order": 1,
      "source": {
        "page_id": "59d4393d41430b3d:page",
        "source_url": "https://poe2db.tw/kr/Kitavan_Imprint",
        "collected_at": "2026-09-17T15:30:16.352817+00:00",
        "sha256": "3808779706fe172c57c2db0619269410b573c1098a3fdafb808d947a73b1c437",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/23",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/59d4393d41430b3da49e.html",
        "source_row_ids": [
          "e8dc977a9b26fb9e:card:23"
        ],
        "scope": "index_candidates"
      },
      "raw": {
        "character_start": 16498,
        "character_end": 16560,
        "html": "<a class=\"dropdown-item\" href=\"/kr/Kitavan_Imprint\">KR 한국어</a>",
        "text": "KR 한국어",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/kr/Kitavan_Imprint"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/kr/Kitavan_Imprint",
      "hover_url": null
    }
  ],
  "english_candidates": [
    {
      "url": "https://poe2db.tw/us/Kitavan_Imprint",
      "source_page_id": "59d4393d41430b3d:page",
      "language_link_id": "59d4393d41430b3d:language_links:16402",
      "status": "not_collected",
      "previous_local_source": null
    }
  ],
  "followups": []
}
```

## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/60913

검색 일치 근거:

```json
[
  {
    "space": "poe2db_popup_name",
    "field": "name",
    "value": "키타바의 각인",
    "match": "exact",
    "matched_owner": "9b522147da092999:page"
  },
  {
    "space": "poe2db_page_context",
    "field": "heading",
    "value": "키타바의 각인",
    "match": "exact",
    "matched_owner": "9b522147da092999:page"
  },
  {
    "space": "poe2db_source_row",
    "field": "korean_title",
    "value": "키타바의 각인",
    "match": "exact",
    "matched_owner": "9b522147da092999:page"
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
      "pointer": "/nodes/60913/ascendancyId",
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

이름: Kitavan Engraving (null은 원문 null, 빈 문자열·필드 부재와 구분)

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/60913",
    "pointer": "/nodes/60913",
    "source_key": "60913",
    "raw": {
      "id": "AscendancyWarrior3Notable6_5",
      "skill": 60913,
      "name": "Kitavan Engraving",
      "icon": "Art/2DArt/SkillIcons/passives/SmithofKitava/SmithOfKitavaNormalArmourBonus5.png",
      "isNotable": true,
      "hideConnection": true,
      "ascendancyId": "Warrior3",
      "stats": [
        "Body Armour grants 15% increased maximum Life"
      ],
      "group": 52,
      "orbit": 0,
      "orbitIndex": 0,
      "x": -20401.3,
      "y": 7993.38,
      "out": [],
      "in": [
        "9988"
      ],
      "edges": [
        60
      ]
    },
    "identifiers": {
      "skill": 60913,
      "id": "AscendancyWarrior3Notable6_5",
      "name": "Kitavan Engraving"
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
  "page_id": "9b522147da092999:page",
  "source": {
    "request_url": "https://poe2db.tw/kr/Kitavan_Engraving",
    "status": "stored",
    "version_status": "version_unconfirmed",
    "source_row_ids": [
      "e8dc977a9b26fb9e:card:26"
    ],
    "role": "candidate_detail",
    "attempts": [
      {
        "collected_at": "2026-09-17T15:30:21.186947+00:00",
        "http_status": 200,
        "final_url": "https://poe2db.tw/kr/Kitavan_Engraving",
        "bytes": 45644,
        "sha256": "4559e49bd49737b4c20b25ffbc7d1730ec5513bdaf1bc8faf6b15b2a5e871d38",
        "path": "responses/9b522147da0929997549.1.html"
      }
    ],
    "final_url": "https://poe2db.tw/kr/Kitavan_Engraving",
    "collected_at": "2026-09-17T15:30:21.186947+00:00",
    "http_status": 200,
    "content_type": "text/html; charset=utf-8",
    "bytes": 45644,
    "sha256": "4559e49bd49737b4c20b25ffbc7d1730ec5513bdaf1bc8faf6b15b2a5e871d38",
    "path": "html/9b522147da0929997549.html",
    "structure_status": "detail_structure_observed"
  },
  "structure_status": "detail_structure_observed",
  "identifier_status": "identifier_table_observed",
  "official_links": [
    {
      "expression_id": "9b522147da092999:table:25826",
      "ids": [
        "AscendancyWarrior3Notable6_5"
      ],
      "hashes": [
        "60913"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/60913",
          "pointer": "/nodes/60913",
          "object_key": "60913",
          "internal_id": "AscendancyWarrior3Notable6_5",
          "skill": 60913,
          "name": "Kitavan Engraving",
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
      "record_id": "9b522147da092999:table:25826:official",
      "page_id": "9b522147da092999:page",
      "source": {
        "page_id": "9b522147da092999:page",
        "source_url": "https://poe2db.tw/kr/Kitavan_Engraving",
        "collected_at": "2026-09-17T15:30:21.186947+00:00",
        "sha256": "4559e49bd49737b4c20b25ffbc7d1730ec5513bdaf1bc8faf6b15b2a5e871d38",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/26",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/9b522147da0929997549.html",
        "source_row_ids": [
          "e8dc977a9b26fb9e:card:26"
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
    "record_id": "9b522147da092999:popup:24146",
    "page_id": "9b522147da092999:page",
    "order": 0,
    "raw": {
      "character_start": 24146,
      "character_end": 25269,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">키타바의 각인</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/e2866dc24ba2576e67e75fef88958ed06acc9644d37e4ac02b4abb48fa82d3e1\" href=\"/kr/Smith_of_Kitava\">스미스 오브 키타바</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/296179b6c089f9fa3157c51f1a0062563102a76fda14a9204d16c96752074a4c\" href=\"/kr/Warrior\">워리어</a></span></div><div class=\"separator\"></div><div class=\"implicitMod\">갑옷이 최대 생명력 <span class='mod-value'>15</span>% 증가 효과 부여</div><div class=\"implicitMod\"><span class=\"secondary\">base physical damage reduction rating no display [200]</span></div>\n        </div>\n\n\n\n        <div>\n            Kitavan Engraving\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            키타바의 각인\n        \n    \n    \n        \n            전직: 스미스 오브 키타바캐릭터: 워리어갑옷이 최대 생명력 15% 증가 효과 부여base physical damage reduction rating no display [200]\n        \n\n\n\n        \n            Kitavan Engraving\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "9b522147da092999:table:25826"
    ],
    "names": [
      {
        "character_start": 24264,
        "character_end": 24354,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">키타바의 각인</span>\n        </div>",
        "text": "\n            키타바의 각인\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 24432,
        "character_end": 24695,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/e2866dc24ba2576e67e75fef88958ed06acc9644d37e4ac02b4abb48fa82d3e1\" href=\"/kr/Smith_of_Kitava\">스미스 오브 키타바</a></span></div>",
        "text": "전직: 스미스 오브 키타바",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 24486,
            "character_end": 24682,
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
        "character_start": 24695,
        "character_end": 24944,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Warrior\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/296179b6c089f9fa3157c51f1a0062563102a76fda14a9204d16c96752074a4c\" href=\"/kr/Warrior\">워리어</a></span></div>",
        "text": "캐릭터: 워리어",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 24750,
            "character_end": 24931,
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

- 갑옷이 최대 생명력 15% 증가 효과 부여 · 9b522147da092999:effects:24973

- base physical damage reduction rating no display \[200\] · 9b522147da092999:effects:25058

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
      "record_id": "9b522147da092999:language_links:16407",
      "page_id": "9b522147da092999:page",
      "order": 0,
      "source": {
        "page_id": "9b522147da092999:page",
        "source_url": "https://poe2db.tw/kr/Kitavan_Engraving",
        "collected_at": "2026-09-17T15:30:21.186947+00:00",
        "sha256": "4559e49bd49737b4c20b25ffbc7d1730ec5513bdaf1bc8faf6b15b2a5e871d38",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/26",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/9b522147da0929997549.html",
        "source_row_ids": [
          "e8dc977a9b26fb9e:card:26"
        ],
        "scope": "index_candidates"
      },
      "raw": {
        "character_start": 16407,
        "character_end": 16475,
        "html": "<a class=\"dropdown-item\" href=\"/us/Kitavan_Engraving\">US English</a>",
        "text": "US English",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/us/Kitavan_Engraving"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/us/Kitavan_Engraving",
      "hover_url": null
    },
    {
      "record_id": "9b522147da092999:language_links:16505",
      "page_id": "9b522147da092999:page",
      "order": 1,
      "source": {
        "page_id": "9b522147da092999:page",
        "source_url": "https://poe2db.tw/kr/Kitavan_Engraving",
        "collected_at": "2026-09-17T15:30:21.186947+00:00",
        "sha256": "4559e49bd49737b4c20b25ffbc7d1730ec5513bdaf1bc8faf6b15b2a5e871d38",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/26",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/9b522147da0929997549.html",
        "source_row_ids": [
          "e8dc977a9b26fb9e:card:26"
        ],
        "scope": "index_candidates"
      },
      "raw": {
        "character_start": 16505,
        "character_end": 16569,
        "html": "<a class=\"dropdown-item\" href=\"/kr/Kitavan_Engraving\">KR 한국어</a>",
        "text": "KR 한국어",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/kr/Kitavan_Engraving"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/kr/Kitavan_Engraving",
      "hover_url": null
    }
  ],
  "english_candidates": [
    {
      "url": "https://poe2db.tw/us/Kitavan_Engraving",
      "source_page_id": "9b522147da092999:page",
      "language_link_id": "9b522147da092999:language_links:16407",
      "status": "not_collected",
      "previous_local_source": null
    }
  ],
  "followups": []
}
```

