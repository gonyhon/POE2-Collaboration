# Character System 저장 자료 조회



AUDITED_PARTIAL. 공식 commit_labeled_0.5.5와 PoE2DB version_unconfirmed를 분리합니다. 식별 문자열 일치는 효과·버전 동일성 및 인게임 검증이 아닙니다. override를 적용하지 않았습니다. baseline 0.5는 이번 조회에 포함하지 않습니다.



정상 연결된 검색 결과

전체 5 · 표시 5 · 생략 0



## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/28229

검색 일치 근거:

```json
[
  {
    "space": "poe2db_page",
    "field": "URL",
    "value": "https://poe2db.tw/kr/Curse_Area",
    "match": "exact",
    "relation_scope": "페이지 후보; 개별 효과 귀속 미확정",
    "matched_owner": "be6b82d429386fce:page"
  }
]
```

확인된 소속 근거:

```json
{
  "classes": [],
  "ascendancies": [],
  "evidence": []
}
```

### 공식 원문

이름: Curse Area

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/28229",
    "pointer": "/nodes/28229",
    "source_key": "28229",
    "raw": {
      "id": "curses7",
      "skill": 28229,
      "name": "Curse Area",
      "icon": "Art/2DArt/SkillIcons/passives/CurseEffectNode.png",
      "stats": [
        "10% increased Area of Effect of [Curse|Curses]"
      ],
      "group": 999,
      "orbit": 2,
      "orbitIndex": 0,
      "x": 2497.88,
      "y": -5217.36,
      "out": [
        "50485"
      ],
      "in": [
        "45230"
      ],
      "edges": [
        3872,
        3870
      ]
    },
    "identifiers": {
      "skill": 28229,
      "id": "curses7",
      "name": "Curse Area"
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

보강 자료의 표현·효과 연결 상태:

```json
{
  "expression_popup_binding": "page_candidates_unconfirmed",
  "interpretation_note": "별도 수집 시점의 페이지 원문. 식별 표 일치는 효과/버전 동일성이나 개별 팝업 귀속 확정이 아님. passivePopup 등은 별도 원문 영역에 유지.",
  "provenance": {
    "page_id": "be6b82d429386fce:page",
    "source_url": "https://poe2db.tw/kr/Curse_Area",
    "collected_at": "2026-09-17T18:11:23.251252+00:00",
    "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
    "version_status": "version_unconfirmed",
    "manifest_pointer": "/1",
    "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
    "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
    "source_row_ids": [
      "7396f8a0c2afc213:abyssal-link:39345"
    ],
    "scope": "representative_extras",
    "normalized_path": "derived/abyssal_supplement/normalized.json"
  }
}
```

### PoE2DB 한국어 상세

```json
{
  "page_id": "be6b82d429386fce:page",
  "source": {
    "request_url": "https://poe2db.tw/kr/Curse_Area",
    "status": "stored",
    "source_row_ids": [
      "7396f8a0c2afc213:abyssal-link:39345"
    ],
    "role": "abyssal_supplement",
    "version_status": "version_unconfirmed",
    "collection_id": "abyssal_supplement",
    "attempts": [
      {
        "request_url": "https://poe2db.tw/kr/Curse_Area",
        "final_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "http_status": 200,
        "content_type": "text/html; charset=utf-8",
        "path": "responses/be6b82d429386fce9bec.1.html",
        "bytes": 1175007,
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21"
      }
    ],
    "final_url": "https://poe2db.tw/kr/Curse_Area",
    "collected_at": "2026-09-17T18:11:23.251252+00:00",
    "http_status": 200,
    "content_type": "text/html; charset=utf-8",
    "path": "responses/be6b82d429386fce9bec.1.html",
    "bytes": 1175007,
    "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
    "structure_status": "detail_structure_observed",
    "redirected": false,
    "same_final_url_candidates": [],
    "original_manifest_index": 1
  },
  "structure_status": "detail_structure_observed",
  "identifier_status": "identifier_table_observed",
  "official_links": [
    {
      "expression_id": "be6b82d429386fce:table:25112",
      "ids": [
        "curses7"
      ],
      "hashes": [
        "28229"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/28229",
          "pointer": "/nodes/28229",
          "object_key": "28229",
          "internal_id": "curses7",
          "skill": 28229,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:25112:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": []
    },
    {
      "expression_id": "be6b82d429386fce:table:1164353",
      "ids": [
        "curses8"
      ],
      "hashes": [
        "8540"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8540",
          "pointer": "/nodes/8540",
          "object_key": "8540",
          "internal_id": "curses8",
          "skill": 8540,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1164353:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": []
    },
    {
      "expression_id": "be6b82d429386fce:table:1166021",
      "ids": [
        "curses9"
      ],
      "hashes": [
        "45230"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/45230",
          "pointer": "/nodes/45230",
          "object_key": "45230",
          "internal_id": "curses9",
          "skill": 45230,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1166021:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": []
    },
    {
      "expression_id": "be6b82d429386fce:table:1168239",
      "ids": [
        "AscendancyWitch3Small1"
      ],
      "hashes": [
        "8611"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8611",
          "pointer": "/nodes/8611",
          "object_key": "8611",
          "internal_id": "AscendancyWitch3Small1",
          "skill": 8611,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1168239:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": [
        {
          "relation_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3/overridePairs/8611:override",
          "kind": "override",
          "owner_pointer": "/classes/1/ascendancies/3",
          "owner_record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3",
          "pointer": "/classes/1/ascendancies/3/overridePairs/8611",
          "order": 4,
          "original": {
            "reference_value": "8611",
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/nodes/8611",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8611",
                "area": "nodes"
              }
            ],
            "status": "resolved_reference"
          },
          "replacement": {
            "reference_value": 28740,
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/skillOverrides/28740",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/28740",
                "area": "skillOverrides"
              }
            ],
            "status": "resolved_reference"
          }
        }
      ]
    },
    {
      "expression_id": "be6b82d429386fce:table:1170677",
      "ids": [
        "AscendancyWitch3Small2"
      ],
      "hashes": [
        "62797"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/62797",
          "pointer": "/nodes/62797",
          "object_key": "62797",
          "internal_id": "AscendancyWitch3Small2",
          "skill": 62797,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1170677:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": [
        {
          "relation_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3/overridePairs/62797:override",
          "kind": "override",
          "owner_pointer": "/classes/1/ascendancies/3",
          "owner_record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3",
          "pointer": "/classes/1/ascendancies/3/overridePairs/62797",
          "order": 5,
          "original": {
            "reference_value": "62797",
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/nodes/62797",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/62797",
                "area": "nodes"
              }
            ],
            "status": "resolved_reference"
          },
          "replacement": {
            "reference_value": 11965,
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/skillOverrides/11965",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/11965",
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
    "record_id": "be6b82d429386fce:popup:1166556",
    "page_id": "be6b82d429386fce:page",
    "order": 3,
    "raw": {
      "character_start": 1166556,
      "character_end": 1167724,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div><div class=\"separator\"></div><div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>15</span>% 증가</div>\n        </div>\n\n\n\n        <div>\n            Curse Area\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            저주 범위\n        \n    \n    \n        \n            전직: 리치캐릭터: 위치저주의 효과 범위 15% 증가\n        \n\n\n\n        \n            Curse Area\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "be6b82d429386fce:table:25112",
      "be6b82d429386fce:table:1164353",
      "be6b82d429386fce:table:1166021",
      "be6b82d429386fce:table:1168239",
      "be6b82d429386fce:table:1170677"
    ],
    "names": [
      {
        "character_start": 1166674,
        "character_end": 1166762,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>",
        "text": "\n            저주 범위\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 1166840,
        "character_end": 1167082,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div>",
        "text": "전직: 리치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1166894,
            "character_end": 1167069,
            "html": "<a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a>",
            "text": "리치",
            "attrs": {
              "class": "Witch",
              "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db",
              "href": "/kr/Lich"
            },
            "url": "https://poe2db.tw/kr/Lich"
          }
        ]
      },
      {
        "character_start": 1167082,
        "character_end": 1167326,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div>",
        "text": "캐릭터: 위치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1167137,
            "character_end": 1167313,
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
    ],
    "interpretation_status": "document_css_role_only",
    "interpretation_note": "ascendancyPassivePopup 외 팝업은 별도 원문; passivePopup의 개별 Attr 대응은 이름/순번으로 확정하지 않음"
  },
  {
    "record_id": "be6b82d429386fce:popup:1168994",
    "page_id": "be6b82d429386fce:page",
    "order": 4,
    "raw": {
      "character_start": 1168994,
      "character_end": 1170162,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div><div class=\"separator\"></div><div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>15</span>% 증가</div>\n        </div>\n\n\n\n        <div>\n            Curse Area\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            저주 범위\n        \n    \n    \n        \n            전직: 리치캐릭터: 위치저주의 효과 범위 15% 증가\n        \n\n\n\n        \n            Curse Area\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "be6b82d429386fce:table:25112",
      "be6b82d429386fce:table:1164353",
      "be6b82d429386fce:table:1166021",
      "be6b82d429386fce:table:1168239",
      "be6b82d429386fce:table:1170677"
    ],
    "names": [
      {
        "character_start": 1169112,
        "character_end": 1169200,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>",
        "text": "\n            저주 범위\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 1169278,
        "character_end": 1169520,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div>",
        "text": "전직: 리치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1169332,
            "character_end": 1169507,
            "html": "<a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a>",
            "text": "리치",
            "attrs": {
              "class": "Witch",
              "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db",
              "href": "/kr/Lich"
            },
            "url": "https://poe2db.tw/kr/Lich"
          }
        ]
      },
      {
        "character_start": 1169520,
        "character_end": 1169764,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div>",
        "text": "캐릭터: 위치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1169575,
            "character_end": 1169751,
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
    ],
    "interpretation_status": "document_css_role_only",
    "interpretation_note": "ascendancyPassivePopup 외 팝업은 별도 원문; passivePopup의 개별 Attr 대응은 이름/순번으로 확정하지 않음"
  }
]
```

본 전직 효과:

추가 팝업: 전체 3 · 표시 1 · 생략 2

```json
{
  "total": 3,
  "shown": 1,
  "omitted": 2,
  "items": [
    {
      "record_id": "be6b82d429386fce:popup:23978",
      "page_id": "be6b82d429386fce:page",
      "order": 0,
      "raw": {
        "character_start": 23978,
        "character_end": 24621,
        "html": "<div class=\"newItemPopup passivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>10</span>% 증가</div>\n        </div>\n\n\n\n        <div>\n            Curse Area\n        </div>\n    </div>\n</div>",
        "text": "\n    \n\n        \n            저주 범위\n        \n    \n    \n        \n            저주의 효과 범위 10% 증가\n        \n\n\n\n        \n            Curse Area\n        \n    \n",
        "tag": "div",
        "attrs": {
          "class": "newItemPopup passivePopup item-popup--poe2 "
        }
      },
      "popup_type": "passivePopup",
      "popup_id": null,
      "role": "embedded_additional_popup",
      "expression_ids": [],
      "names": [
        {
          "character_start": 24086,
          "character_end": 24174,
          "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>",
          "text": "\n            저주 범위\n        ",
          "tag": "div",
          "attrs": {
            "class": "itemName typeLine"
          }
        }
      ],
      "properties": [],
      "interpretation_status": "document_css_role_only",
      "interpretation_note": "ascendancyPassivePopup 외 팝업은 별도 원문; passivePopup의 개별 Attr 대응은 이름/순번으로 확정하지 않음"
    }
  ],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

추가 팝업 효과: 전체 3 · 표시 1 · 생략 2

```json
{
  "total": 3,
  "shown": 1,
  "omitted": 2,
  "items": [
    {
      "record_id": "be6b82d429386fce:effects:24252",
      "page_id": "be6b82d429386fce:page",
      "order": 0,
      "raw": {
        "character_start": 24252,
        "character_end": 24533,
        "html": "<div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>10</span>% 증가</div>",
        "text": "저주의 효과 범위 10% 증가",
        "tag": "div",
        "attrs": {
          "class": "implicitMod"
        }
      },
      "popup_record_id": "be6b82d429386fce:popup:23978",
      "expression_ids": [],
      "context": "embedded_additional_popup"
    }
  ],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

페이지 맥락: 전체 0 · 표시 0 · 생략 0

```json
{
  "total": 0,
  "shown": 0,
  "omitted": 0,
  "items": [],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

페이지 본 팝업 효과 후보(표현별 연결 미확정): 전체 2 · 표시 1 · 생략 1

```json
{
  "total": 2,
  "shown": 1,
  "omitted": 1,
  "items": [
    {
      "record_id": "be6b82d429386fce:effects:1167355",
      "page_id": "be6b82d429386fce:page",
      "order": 3,
      "raw": {
        "character_start": 1167355,
        "character_end": 1167636,
        "html": "<div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>15</span>% 증가</div>",
        "text": "저주의 효과 범위 15% 증가",
        "tag": "div",
        "attrs": {
          "class": "implicitMod"
        }
      },
      "popup_record_id": "be6b82d429386fce:popup:1166556",
      "expression_ids": [
        "be6b82d429386fce:table:25112",
        "be6b82d429386fce:table:1164353",
        "be6b82d429386fce:table:1166021",
        "be6b82d429386fce:table:1168239",
        "be6b82d429386fce:table:1170677"
      ],
      "context": "main_ascendancy_popup"
    }
  ],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

언어·후속 확인:

```json
{
  "language_links": [
    {
      "record_id": "be6b82d429386fce:language_links:16302",
      "page_id": "be6b82d429386fce:page",
      "order": 0,
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "raw": {
        "character_start": 16302,
        "character_end": 16363,
        "html": "<a class=\"dropdown-item\" href=\"/us/Curse_Area\">US English</a>",
        "text": "US English",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/us/Curse_Area"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/us/Curse_Area",
      "hover_url": null
    },
    {
      "record_id": "be6b82d429386fce:language_links:16393",
      "page_id": "be6b82d429386fce:page",
      "order": 1,
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "raw": {
        "character_start": 16393,
        "character_end": 16450,
        "html": "<a class=\"dropdown-item\" href=\"/kr/Curse_Area\">KR 한국어</a>",
        "text": "KR 한국어",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/kr/Curse_Area"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/kr/Curse_Area",
      "hover_url": null
    }
  ],
  "english_candidates": [
    {
      "url": "https://poe2db.tw/us/Curse_Area",
      "source_page_id": "be6b82d429386fce:page",
      "language_link_id": "be6b82d429386fce:language_links:16302",
      "status": "not_collected",
      "previous_local_source": null
    }
  ],
  "followups": [
    {
      "page_id": "be6b82d429386fce:page",
      "kind": "expression_popup_binding_unconfirmed",
      "reason": "복수 표/본 팝업 또는 passivePopup 구조: 페이지 후보 보존, 효과 자동 할당 안 함"
    }
  ]
}
```

## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/45230

검색 일치 근거:

```json
[
  {
    "space": "poe2db_page",
    "field": "URL",
    "value": "https://poe2db.tw/kr/Curse_Area",
    "match": "exact",
    "relation_scope": "페이지 후보; 개별 효과 귀속 미확정",
    "matched_owner": "be6b82d429386fce:page"
  }
]
```

확인된 소속 근거:

```json
{
  "classes": [],
  "ascendancies": [],
  "evidence": []
}
```

### 공식 원문

이름: Curse Area

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/45230",
    "pointer": "/nodes/45230",
    "source_key": "45230",
    "raw": {
      "id": "curses9",
      "skill": 45230,
      "name": "Curse Area",
      "icon": "Art/2DArt/SkillIcons/passives/CurseEffectNode.png",
      "stats": [
        "10% increased Area of Effect of [Curse|Curses]"
      ],
      "group": 999,
      "orbit": 2,
      "orbitIndex": 4,
      "x": 2639.9,
      "y": -5135.36,
      "out": [
        "28229"
      ],
      "in": [
        "8540"
      ],
      "edges": [
        3871,
        3872
      ]
    },
    "identifiers": {
      "skill": 45230,
      "id": "curses9",
      "name": "Curse Area"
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

보강 자료의 표현·효과 연결 상태:

```json
{
  "expression_popup_binding": "page_candidates_unconfirmed",
  "interpretation_note": "별도 수집 시점의 페이지 원문. 식별 표 일치는 효과/버전 동일성이나 개별 팝업 귀속 확정이 아님. passivePopup 등은 별도 원문 영역에 유지.",
  "provenance": {
    "page_id": "be6b82d429386fce:page",
    "source_url": "https://poe2db.tw/kr/Curse_Area",
    "collected_at": "2026-09-17T18:11:23.251252+00:00",
    "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
    "version_status": "version_unconfirmed",
    "manifest_pointer": "/1",
    "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
    "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
    "source_row_ids": [
      "7396f8a0c2afc213:abyssal-link:39345"
    ],
    "scope": "representative_extras",
    "normalized_path": "derived/abyssal_supplement/normalized.json"
  }
}
```

### PoE2DB 한국어 상세

```json
{
  "page_id": "be6b82d429386fce:page",
  "source": {
    "request_url": "https://poe2db.tw/kr/Curse_Area",
    "status": "stored",
    "source_row_ids": [
      "7396f8a0c2afc213:abyssal-link:39345"
    ],
    "role": "abyssal_supplement",
    "version_status": "version_unconfirmed",
    "collection_id": "abyssal_supplement",
    "attempts": [
      {
        "request_url": "https://poe2db.tw/kr/Curse_Area",
        "final_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "http_status": 200,
        "content_type": "text/html; charset=utf-8",
        "path": "responses/be6b82d429386fce9bec.1.html",
        "bytes": 1175007,
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21"
      }
    ],
    "final_url": "https://poe2db.tw/kr/Curse_Area",
    "collected_at": "2026-09-17T18:11:23.251252+00:00",
    "http_status": 200,
    "content_type": "text/html; charset=utf-8",
    "path": "responses/be6b82d429386fce9bec.1.html",
    "bytes": 1175007,
    "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
    "structure_status": "detail_structure_observed",
    "redirected": false,
    "same_final_url_candidates": [],
    "original_manifest_index": 1
  },
  "structure_status": "detail_structure_observed",
  "identifier_status": "identifier_table_observed",
  "official_links": [
    {
      "expression_id": "be6b82d429386fce:table:25112",
      "ids": [
        "curses7"
      ],
      "hashes": [
        "28229"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/28229",
          "pointer": "/nodes/28229",
          "object_key": "28229",
          "internal_id": "curses7",
          "skill": 28229,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:25112:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": []
    },
    {
      "expression_id": "be6b82d429386fce:table:1164353",
      "ids": [
        "curses8"
      ],
      "hashes": [
        "8540"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8540",
          "pointer": "/nodes/8540",
          "object_key": "8540",
          "internal_id": "curses8",
          "skill": 8540,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1164353:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": []
    },
    {
      "expression_id": "be6b82d429386fce:table:1166021",
      "ids": [
        "curses9"
      ],
      "hashes": [
        "45230"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/45230",
          "pointer": "/nodes/45230",
          "object_key": "45230",
          "internal_id": "curses9",
          "skill": 45230,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1166021:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": []
    },
    {
      "expression_id": "be6b82d429386fce:table:1168239",
      "ids": [
        "AscendancyWitch3Small1"
      ],
      "hashes": [
        "8611"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8611",
          "pointer": "/nodes/8611",
          "object_key": "8611",
          "internal_id": "AscendancyWitch3Small1",
          "skill": 8611,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1168239:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": [
        {
          "relation_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3/overridePairs/8611:override",
          "kind": "override",
          "owner_pointer": "/classes/1/ascendancies/3",
          "owner_record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3",
          "pointer": "/classes/1/ascendancies/3/overridePairs/8611",
          "order": 4,
          "original": {
            "reference_value": "8611",
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/nodes/8611",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8611",
                "area": "nodes"
              }
            ],
            "status": "resolved_reference"
          },
          "replacement": {
            "reference_value": 28740,
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/skillOverrides/28740",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/28740",
                "area": "skillOverrides"
              }
            ],
            "status": "resolved_reference"
          }
        }
      ]
    },
    {
      "expression_id": "be6b82d429386fce:table:1170677",
      "ids": [
        "AscendancyWitch3Small2"
      ],
      "hashes": [
        "62797"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/62797",
          "pointer": "/nodes/62797",
          "object_key": "62797",
          "internal_id": "AscendancyWitch3Small2",
          "skill": 62797,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1170677:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": [
        {
          "relation_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3/overridePairs/62797:override",
          "kind": "override",
          "owner_pointer": "/classes/1/ascendancies/3",
          "owner_record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3",
          "pointer": "/classes/1/ascendancies/3/overridePairs/62797",
          "order": 5,
          "original": {
            "reference_value": "62797",
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/nodes/62797",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/62797",
                "area": "nodes"
              }
            ],
            "status": "resolved_reference"
          },
          "replacement": {
            "reference_value": 11965,
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/skillOverrides/11965",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/11965",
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
    "record_id": "be6b82d429386fce:popup:1166556",
    "page_id": "be6b82d429386fce:page",
    "order": 3,
    "raw": {
      "character_start": 1166556,
      "character_end": 1167724,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div><div class=\"separator\"></div><div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>15</span>% 증가</div>\n        </div>\n\n\n\n        <div>\n            Curse Area\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            저주 범위\n        \n    \n    \n        \n            전직: 리치캐릭터: 위치저주의 효과 범위 15% 증가\n        \n\n\n\n        \n            Curse Area\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "be6b82d429386fce:table:25112",
      "be6b82d429386fce:table:1164353",
      "be6b82d429386fce:table:1166021",
      "be6b82d429386fce:table:1168239",
      "be6b82d429386fce:table:1170677"
    ],
    "names": [
      {
        "character_start": 1166674,
        "character_end": 1166762,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>",
        "text": "\n            저주 범위\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 1166840,
        "character_end": 1167082,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div>",
        "text": "전직: 리치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1166894,
            "character_end": 1167069,
            "html": "<a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a>",
            "text": "리치",
            "attrs": {
              "class": "Witch",
              "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db",
              "href": "/kr/Lich"
            },
            "url": "https://poe2db.tw/kr/Lich"
          }
        ]
      },
      {
        "character_start": 1167082,
        "character_end": 1167326,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div>",
        "text": "캐릭터: 위치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1167137,
            "character_end": 1167313,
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
    ],
    "interpretation_status": "document_css_role_only",
    "interpretation_note": "ascendancyPassivePopup 외 팝업은 별도 원문; passivePopup의 개별 Attr 대응은 이름/순번으로 확정하지 않음"
  },
  {
    "record_id": "be6b82d429386fce:popup:1168994",
    "page_id": "be6b82d429386fce:page",
    "order": 4,
    "raw": {
      "character_start": 1168994,
      "character_end": 1170162,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div><div class=\"separator\"></div><div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>15</span>% 증가</div>\n        </div>\n\n\n\n        <div>\n            Curse Area\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            저주 범위\n        \n    \n    \n        \n            전직: 리치캐릭터: 위치저주의 효과 범위 15% 증가\n        \n\n\n\n        \n            Curse Area\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "be6b82d429386fce:table:25112",
      "be6b82d429386fce:table:1164353",
      "be6b82d429386fce:table:1166021",
      "be6b82d429386fce:table:1168239",
      "be6b82d429386fce:table:1170677"
    ],
    "names": [
      {
        "character_start": 1169112,
        "character_end": 1169200,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>",
        "text": "\n            저주 범위\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 1169278,
        "character_end": 1169520,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div>",
        "text": "전직: 리치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1169332,
            "character_end": 1169507,
            "html": "<a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a>",
            "text": "리치",
            "attrs": {
              "class": "Witch",
              "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db",
              "href": "/kr/Lich"
            },
            "url": "https://poe2db.tw/kr/Lich"
          }
        ]
      },
      {
        "character_start": 1169520,
        "character_end": 1169764,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div>",
        "text": "캐릭터: 위치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1169575,
            "character_end": 1169751,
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
    ],
    "interpretation_status": "document_css_role_only",
    "interpretation_note": "ascendancyPassivePopup 외 팝업은 별도 원문; passivePopup의 개별 Attr 대응은 이름/순번으로 확정하지 않음"
  }
]
```

본 전직 효과:

추가 팝업: 전체 3 · 표시 1 · 생략 2

```json
{
  "total": 3,
  "shown": 1,
  "omitted": 2,
  "items": [
    {
      "record_id": "be6b82d429386fce:popup:23978",
      "page_id": "be6b82d429386fce:page",
      "order": 0,
      "raw": {
        "character_start": 23978,
        "character_end": 24621,
        "html": "<div class=\"newItemPopup passivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>10</span>% 증가</div>\n        </div>\n\n\n\n        <div>\n            Curse Area\n        </div>\n    </div>\n</div>",
        "text": "\n    \n\n        \n            저주 범위\n        \n    \n    \n        \n            저주의 효과 범위 10% 증가\n        \n\n\n\n        \n            Curse Area\n        \n    \n",
        "tag": "div",
        "attrs": {
          "class": "newItemPopup passivePopup item-popup--poe2 "
        }
      },
      "popup_type": "passivePopup",
      "popup_id": null,
      "role": "embedded_additional_popup",
      "expression_ids": [],
      "names": [
        {
          "character_start": 24086,
          "character_end": 24174,
          "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>",
          "text": "\n            저주 범위\n        ",
          "tag": "div",
          "attrs": {
            "class": "itemName typeLine"
          }
        }
      ],
      "properties": [],
      "interpretation_status": "document_css_role_only",
      "interpretation_note": "ascendancyPassivePopup 외 팝업은 별도 원문; passivePopup의 개별 Attr 대응은 이름/순번으로 확정하지 않음"
    }
  ],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

추가 팝업 효과: 전체 3 · 표시 1 · 생략 2

```json
{
  "total": 3,
  "shown": 1,
  "omitted": 2,
  "items": [
    {
      "record_id": "be6b82d429386fce:effects:24252",
      "page_id": "be6b82d429386fce:page",
      "order": 0,
      "raw": {
        "character_start": 24252,
        "character_end": 24533,
        "html": "<div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>10</span>% 증가</div>",
        "text": "저주의 효과 범위 10% 증가",
        "tag": "div",
        "attrs": {
          "class": "implicitMod"
        }
      },
      "popup_record_id": "be6b82d429386fce:popup:23978",
      "expression_ids": [],
      "context": "embedded_additional_popup"
    }
  ],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

페이지 맥락: 전체 0 · 표시 0 · 생략 0

```json
{
  "total": 0,
  "shown": 0,
  "omitted": 0,
  "items": [],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

페이지 본 팝업 효과 후보(표현별 연결 미확정): 전체 2 · 표시 1 · 생략 1

```json
{
  "total": 2,
  "shown": 1,
  "omitted": 1,
  "items": [
    {
      "record_id": "be6b82d429386fce:effects:1167355",
      "page_id": "be6b82d429386fce:page",
      "order": 3,
      "raw": {
        "character_start": 1167355,
        "character_end": 1167636,
        "html": "<div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>15</span>% 증가</div>",
        "text": "저주의 효과 범위 15% 증가",
        "tag": "div",
        "attrs": {
          "class": "implicitMod"
        }
      },
      "popup_record_id": "be6b82d429386fce:popup:1166556",
      "expression_ids": [
        "be6b82d429386fce:table:25112",
        "be6b82d429386fce:table:1164353",
        "be6b82d429386fce:table:1166021",
        "be6b82d429386fce:table:1168239",
        "be6b82d429386fce:table:1170677"
      ],
      "context": "main_ascendancy_popup"
    }
  ],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

언어·후속 확인:

```json
{
  "language_links": [
    {
      "record_id": "be6b82d429386fce:language_links:16302",
      "page_id": "be6b82d429386fce:page",
      "order": 0,
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "raw": {
        "character_start": 16302,
        "character_end": 16363,
        "html": "<a class=\"dropdown-item\" href=\"/us/Curse_Area\">US English</a>",
        "text": "US English",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/us/Curse_Area"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/us/Curse_Area",
      "hover_url": null
    },
    {
      "record_id": "be6b82d429386fce:language_links:16393",
      "page_id": "be6b82d429386fce:page",
      "order": 1,
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "raw": {
        "character_start": 16393,
        "character_end": 16450,
        "html": "<a class=\"dropdown-item\" href=\"/kr/Curse_Area\">KR 한국어</a>",
        "text": "KR 한국어",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/kr/Curse_Area"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/kr/Curse_Area",
      "hover_url": null
    }
  ],
  "english_candidates": [
    {
      "url": "https://poe2db.tw/us/Curse_Area",
      "source_page_id": "be6b82d429386fce:page",
      "language_link_id": "be6b82d429386fce:language_links:16302",
      "status": "not_collected",
      "previous_local_source": null
    }
  ],
  "followups": [
    {
      "page_id": "be6b82d429386fce:page",
      "kind": "expression_popup_binding_unconfirmed",
      "reason": "복수 표/본 팝업 또는 passivePopup 구조: 페이지 후보 보존, 효과 자동 할당 안 함"
    }
  ]
}
```

## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/62797

검색 일치 근거:

```json
[
  {
    "space": "poe2db_page",
    "field": "URL",
    "value": "https://poe2db.tw/kr/Curse_Area",
    "match": "exact",
    "relation_scope": "페이지 후보; 개별 효과 귀속 미확정",
    "matched_owner": "be6b82d429386fce:page"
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
    "Witch3",
    "Witch3b"
  ],
  "evidence": [
    {
      "type": "node_ascendancyId",
      "pointer": "/nodes/62797/ascendancyId",
      "value": "Witch3",
      "declaration_pointers": [
        "/classes/1/ascendancies/2"
      ],
      "status": "declared"
    },
    {
      "type": "override_owner",
      "owner": "/classes/1/ascendancies/3",
      "class_pointer": "/classes/1",
      "ascendancy_id": "Witch3b",
      "pair_pointer": "/classes/1/ascendancies/3/overridePairs/62797",
      "side": "original"
    }
  ]
}
```

### 공식 원문

이름: Curse Area

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/62797",
    "pointer": "/nodes/62797",
    "source_key": "62797",
    "raw": {
      "id": "AscendancyWitch3Small2",
      "skill": 62797,
      "name": "Curse Area",
      "icon": "Art/2DArt/SkillIcons/passives/Lich/LichNode.png",
      "ascendancyId": "Witch3",
      "stats": [
        "15% increased Area of Effect of [Curse|Curses]"
      ],
      "group": 1182,
      "orbit": 0,
      "orbitIndex": 0,
      "x": 4806.54,
      "y": -18720.7,
      "out": [
        "23352"
      ],
      "in": [
        "23710"
      ],
      "edges": [
        4653,
        4531
      ]
    },
    "identifiers": {
      "skill": 62797,
      "id": "AscendancyWitch3Small2",
      "name": "Curse Area"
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
      "side": "original",
      "relationship": {
        "relation_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3/overridePairs/62797:override",
        "kind": "override",
        "owner_pointer": "/classes/1/ascendancies/3",
        "owner_record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3",
        "pointer": "/classes/1/ascendancies/3/overridePairs/62797",
        "order": 5,
        "original": {
          "reference_value": "62797",
          "searched_areas": [
            "nodes",
            "skillOverrides"
          ],
          "candidates": [
            {
              "pointer": "/nodes/62797",
              "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/62797",
              "area": "nodes"
            }
          ],
          "status": "resolved_reference"
        },
        "replacement": {
          "reference_value": 11965,
          "searched_areas": [
            "nodes",
            "skillOverrides"
          ],
          "candidates": [
            {
              "pointer": "/skillOverrides/11965",
              "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/11965",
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

보강 자료의 표현·효과 연결 상태:

```json
{
  "expression_popup_binding": "page_candidates_unconfirmed",
  "interpretation_note": "별도 수집 시점의 페이지 원문. 식별 표 일치는 효과/버전 동일성이나 개별 팝업 귀속 확정이 아님. passivePopup 등은 별도 원문 영역에 유지.",
  "provenance": {
    "page_id": "be6b82d429386fce:page",
    "source_url": "https://poe2db.tw/kr/Curse_Area",
    "collected_at": "2026-09-17T18:11:23.251252+00:00",
    "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
    "version_status": "version_unconfirmed",
    "manifest_pointer": "/1",
    "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
    "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
    "source_row_ids": [
      "7396f8a0c2afc213:abyssal-link:39345"
    ],
    "scope": "representative_extras",
    "normalized_path": "derived/abyssal_supplement/normalized.json"
  }
}
```

### PoE2DB 한국어 상세

```json
{
  "page_id": "be6b82d429386fce:page",
  "source": {
    "request_url": "https://poe2db.tw/kr/Curse_Area",
    "status": "stored",
    "source_row_ids": [
      "7396f8a0c2afc213:abyssal-link:39345"
    ],
    "role": "abyssal_supplement",
    "version_status": "version_unconfirmed",
    "collection_id": "abyssal_supplement",
    "attempts": [
      {
        "request_url": "https://poe2db.tw/kr/Curse_Area",
        "final_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "http_status": 200,
        "content_type": "text/html; charset=utf-8",
        "path": "responses/be6b82d429386fce9bec.1.html",
        "bytes": 1175007,
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21"
      }
    ],
    "final_url": "https://poe2db.tw/kr/Curse_Area",
    "collected_at": "2026-09-17T18:11:23.251252+00:00",
    "http_status": 200,
    "content_type": "text/html; charset=utf-8",
    "path": "responses/be6b82d429386fce9bec.1.html",
    "bytes": 1175007,
    "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
    "structure_status": "detail_structure_observed",
    "redirected": false,
    "same_final_url_candidates": [],
    "original_manifest_index": 1
  },
  "structure_status": "detail_structure_observed",
  "identifier_status": "identifier_table_observed",
  "official_links": [
    {
      "expression_id": "be6b82d429386fce:table:25112",
      "ids": [
        "curses7"
      ],
      "hashes": [
        "28229"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/28229",
          "pointer": "/nodes/28229",
          "object_key": "28229",
          "internal_id": "curses7",
          "skill": 28229,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:25112:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": []
    },
    {
      "expression_id": "be6b82d429386fce:table:1164353",
      "ids": [
        "curses8"
      ],
      "hashes": [
        "8540"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8540",
          "pointer": "/nodes/8540",
          "object_key": "8540",
          "internal_id": "curses8",
          "skill": 8540,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1164353:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": []
    },
    {
      "expression_id": "be6b82d429386fce:table:1166021",
      "ids": [
        "curses9"
      ],
      "hashes": [
        "45230"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/45230",
          "pointer": "/nodes/45230",
          "object_key": "45230",
          "internal_id": "curses9",
          "skill": 45230,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1166021:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": []
    },
    {
      "expression_id": "be6b82d429386fce:table:1168239",
      "ids": [
        "AscendancyWitch3Small1"
      ],
      "hashes": [
        "8611"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8611",
          "pointer": "/nodes/8611",
          "object_key": "8611",
          "internal_id": "AscendancyWitch3Small1",
          "skill": 8611,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1168239:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": [
        {
          "relation_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3/overridePairs/8611:override",
          "kind": "override",
          "owner_pointer": "/classes/1/ascendancies/3",
          "owner_record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3",
          "pointer": "/classes/1/ascendancies/3/overridePairs/8611",
          "order": 4,
          "original": {
            "reference_value": "8611",
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/nodes/8611",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8611",
                "area": "nodes"
              }
            ],
            "status": "resolved_reference"
          },
          "replacement": {
            "reference_value": 28740,
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/skillOverrides/28740",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/28740",
                "area": "skillOverrides"
              }
            ],
            "status": "resolved_reference"
          }
        }
      ]
    },
    {
      "expression_id": "be6b82d429386fce:table:1170677",
      "ids": [
        "AscendancyWitch3Small2"
      ],
      "hashes": [
        "62797"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/62797",
          "pointer": "/nodes/62797",
          "object_key": "62797",
          "internal_id": "AscendancyWitch3Small2",
          "skill": 62797,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1170677:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": [
        {
          "relation_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3/overridePairs/62797:override",
          "kind": "override",
          "owner_pointer": "/classes/1/ascendancies/3",
          "owner_record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3",
          "pointer": "/classes/1/ascendancies/3/overridePairs/62797",
          "order": 5,
          "original": {
            "reference_value": "62797",
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/nodes/62797",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/62797",
                "area": "nodes"
              }
            ],
            "status": "resolved_reference"
          },
          "replacement": {
            "reference_value": 11965,
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/skillOverrides/11965",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/11965",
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
    "record_id": "be6b82d429386fce:popup:1166556",
    "page_id": "be6b82d429386fce:page",
    "order": 3,
    "raw": {
      "character_start": 1166556,
      "character_end": 1167724,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div><div class=\"separator\"></div><div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>15</span>% 증가</div>\n        </div>\n\n\n\n        <div>\n            Curse Area\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            저주 범위\n        \n    \n    \n        \n            전직: 리치캐릭터: 위치저주의 효과 범위 15% 증가\n        \n\n\n\n        \n            Curse Area\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "be6b82d429386fce:table:25112",
      "be6b82d429386fce:table:1164353",
      "be6b82d429386fce:table:1166021",
      "be6b82d429386fce:table:1168239",
      "be6b82d429386fce:table:1170677"
    ],
    "names": [
      {
        "character_start": 1166674,
        "character_end": 1166762,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>",
        "text": "\n            저주 범위\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 1166840,
        "character_end": 1167082,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div>",
        "text": "전직: 리치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1166894,
            "character_end": 1167069,
            "html": "<a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a>",
            "text": "리치",
            "attrs": {
              "class": "Witch",
              "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db",
              "href": "/kr/Lich"
            },
            "url": "https://poe2db.tw/kr/Lich"
          }
        ]
      },
      {
        "character_start": 1167082,
        "character_end": 1167326,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div>",
        "text": "캐릭터: 위치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1167137,
            "character_end": 1167313,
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
    ],
    "interpretation_status": "document_css_role_only",
    "interpretation_note": "ascendancyPassivePopup 외 팝업은 별도 원문; passivePopup의 개별 Attr 대응은 이름/순번으로 확정하지 않음"
  },
  {
    "record_id": "be6b82d429386fce:popup:1168994",
    "page_id": "be6b82d429386fce:page",
    "order": 4,
    "raw": {
      "character_start": 1168994,
      "character_end": 1170162,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div><div class=\"separator\"></div><div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>15</span>% 증가</div>\n        </div>\n\n\n\n        <div>\n            Curse Area\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            저주 범위\n        \n    \n    \n        \n            전직: 리치캐릭터: 위치저주의 효과 범위 15% 증가\n        \n\n\n\n        \n            Curse Area\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "be6b82d429386fce:table:25112",
      "be6b82d429386fce:table:1164353",
      "be6b82d429386fce:table:1166021",
      "be6b82d429386fce:table:1168239",
      "be6b82d429386fce:table:1170677"
    ],
    "names": [
      {
        "character_start": 1169112,
        "character_end": 1169200,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>",
        "text": "\n            저주 범위\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 1169278,
        "character_end": 1169520,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div>",
        "text": "전직: 리치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1169332,
            "character_end": 1169507,
            "html": "<a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a>",
            "text": "리치",
            "attrs": {
              "class": "Witch",
              "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db",
              "href": "/kr/Lich"
            },
            "url": "https://poe2db.tw/kr/Lich"
          }
        ]
      },
      {
        "character_start": 1169520,
        "character_end": 1169764,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div>",
        "text": "캐릭터: 위치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1169575,
            "character_end": 1169751,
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
    ],
    "interpretation_status": "document_css_role_only",
    "interpretation_note": "ascendancyPassivePopup 외 팝업은 별도 원문; passivePopup의 개별 Attr 대응은 이름/순번으로 확정하지 않음"
  }
]
```

본 전직 효과:

추가 팝업: 전체 3 · 표시 1 · 생략 2

```json
{
  "total": 3,
  "shown": 1,
  "omitted": 2,
  "items": [
    {
      "record_id": "be6b82d429386fce:popup:23978",
      "page_id": "be6b82d429386fce:page",
      "order": 0,
      "raw": {
        "character_start": 23978,
        "character_end": 24621,
        "html": "<div class=\"newItemPopup passivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>10</span>% 증가</div>\n        </div>\n\n\n\n        <div>\n            Curse Area\n        </div>\n    </div>\n</div>",
        "text": "\n    \n\n        \n            저주 범위\n        \n    \n    \n        \n            저주의 효과 범위 10% 증가\n        \n\n\n\n        \n            Curse Area\n        \n    \n",
        "tag": "div",
        "attrs": {
          "class": "newItemPopup passivePopup item-popup--poe2 "
        }
      },
      "popup_type": "passivePopup",
      "popup_id": null,
      "role": "embedded_additional_popup",
      "expression_ids": [],
      "names": [
        {
          "character_start": 24086,
          "character_end": 24174,
          "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>",
          "text": "\n            저주 범위\n        ",
          "tag": "div",
          "attrs": {
            "class": "itemName typeLine"
          }
        }
      ],
      "properties": [],
      "interpretation_status": "document_css_role_only",
      "interpretation_note": "ascendancyPassivePopup 외 팝업은 별도 원문; passivePopup의 개별 Attr 대응은 이름/순번으로 확정하지 않음"
    }
  ],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

추가 팝업 효과: 전체 3 · 표시 1 · 생략 2

```json
{
  "total": 3,
  "shown": 1,
  "omitted": 2,
  "items": [
    {
      "record_id": "be6b82d429386fce:effects:24252",
      "page_id": "be6b82d429386fce:page",
      "order": 0,
      "raw": {
        "character_start": 24252,
        "character_end": 24533,
        "html": "<div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>10</span>% 증가</div>",
        "text": "저주의 효과 범위 10% 증가",
        "tag": "div",
        "attrs": {
          "class": "implicitMod"
        }
      },
      "popup_record_id": "be6b82d429386fce:popup:23978",
      "expression_ids": [],
      "context": "embedded_additional_popup"
    }
  ],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

페이지 맥락: 전체 0 · 표시 0 · 생략 0

```json
{
  "total": 0,
  "shown": 0,
  "omitted": 0,
  "items": [],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

페이지 본 팝업 효과 후보(표현별 연결 미확정): 전체 2 · 표시 1 · 생략 1

```json
{
  "total": 2,
  "shown": 1,
  "omitted": 1,
  "items": [
    {
      "record_id": "be6b82d429386fce:effects:1167355",
      "page_id": "be6b82d429386fce:page",
      "order": 3,
      "raw": {
        "character_start": 1167355,
        "character_end": 1167636,
        "html": "<div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>15</span>% 증가</div>",
        "text": "저주의 효과 범위 15% 증가",
        "tag": "div",
        "attrs": {
          "class": "implicitMod"
        }
      },
      "popup_record_id": "be6b82d429386fce:popup:1166556",
      "expression_ids": [
        "be6b82d429386fce:table:25112",
        "be6b82d429386fce:table:1164353",
        "be6b82d429386fce:table:1166021",
        "be6b82d429386fce:table:1168239",
        "be6b82d429386fce:table:1170677"
      ],
      "context": "main_ascendancy_popup"
    }
  ],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

언어·후속 확인:

```json
{
  "language_links": [
    {
      "record_id": "be6b82d429386fce:language_links:16302",
      "page_id": "be6b82d429386fce:page",
      "order": 0,
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "raw": {
        "character_start": 16302,
        "character_end": 16363,
        "html": "<a class=\"dropdown-item\" href=\"/us/Curse_Area\">US English</a>",
        "text": "US English",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/us/Curse_Area"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/us/Curse_Area",
      "hover_url": null
    },
    {
      "record_id": "be6b82d429386fce:language_links:16393",
      "page_id": "be6b82d429386fce:page",
      "order": 1,
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "raw": {
        "character_start": 16393,
        "character_end": 16450,
        "html": "<a class=\"dropdown-item\" href=\"/kr/Curse_Area\">KR 한국어</a>",
        "text": "KR 한국어",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/kr/Curse_Area"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/kr/Curse_Area",
      "hover_url": null
    }
  ],
  "english_candidates": [
    {
      "url": "https://poe2db.tw/us/Curse_Area",
      "source_page_id": "be6b82d429386fce:page",
      "language_link_id": "be6b82d429386fce:language_links:16302",
      "status": "not_collected",
      "previous_local_source": null
    }
  ],
  "followups": [
    {
      "page_id": "be6b82d429386fce:page",
      "kind": "expression_popup_binding_unconfirmed",
      "reason": "복수 표/본 팝업 또는 passivePopup 구조: 페이지 후보 보존, 효과 자동 할당 안 함"
    }
  ]
}
```

## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8540

검색 일치 근거:

```json
[
  {
    "space": "poe2db_page",
    "field": "URL",
    "value": "https://poe2db.tw/kr/Curse_Area",
    "match": "exact",
    "relation_scope": "페이지 후보; 개별 효과 귀속 미확정",
    "matched_owner": "be6b82d429386fce:page"
  }
]
```

확인된 소속 근거:

```json
{
  "classes": [],
  "ascendancies": [],
  "evidence": []
}
```

### 공식 원문

이름: Curse Area

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8540",
    "pointer": "/nodes/8540",
    "source_key": "8540",
    "raw": {
      "id": "curses8",
      "skill": 8540,
      "name": "Curse Area",
      "icon": "Art/2DArt/SkillIcons/passives/CurseEffectNode.png",
      "stats": [
        "10% increased Area of Effect of [Curse|Curses]"
      ],
      "group": 999,
      "orbit": 2,
      "orbitIndex": 10,
      "x": 2579.88,
      "y": -4911.34,
      "out": [
        "45230"
      ],
      "in": [
        "8569"
      ],
      "edges": [
        3819,
        3871
      ]
    },
    "identifiers": {
      "skill": 8540,
      "id": "curses8",
      "name": "Curse Area"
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

보강 자료의 표현·효과 연결 상태:

```json
{
  "expression_popup_binding": "page_candidates_unconfirmed",
  "interpretation_note": "별도 수집 시점의 페이지 원문. 식별 표 일치는 효과/버전 동일성이나 개별 팝업 귀속 확정이 아님. passivePopup 등은 별도 원문 영역에 유지.",
  "provenance": {
    "page_id": "be6b82d429386fce:page",
    "source_url": "https://poe2db.tw/kr/Curse_Area",
    "collected_at": "2026-09-17T18:11:23.251252+00:00",
    "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
    "version_status": "version_unconfirmed",
    "manifest_pointer": "/1",
    "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
    "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
    "source_row_ids": [
      "7396f8a0c2afc213:abyssal-link:39345"
    ],
    "scope": "representative_extras",
    "normalized_path": "derived/abyssal_supplement/normalized.json"
  }
}
```

### PoE2DB 한국어 상세

```json
{
  "page_id": "be6b82d429386fce:page",
  "source": {
    "request_url": "https://poe2db.tw/kr/Curse_Area",
    "status": "stored",
    "source_row_ids": [
      "7396f8a0c2afc213:abyssal-link:39345"
    ],
    "role": "abyssal_supplement",
    "version_status": "version_unconfirmed",
    "collection_id": "abyssal_supplement",
    "attempts": [
      {
        "request_url": "https://poe2db.tw/kr/Curse_Area",
        "final_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "http_status": 200,
        "content_type": "text/html; charset=utf-8",
        "path": "responses/be6b82d429386fce9bec.1.html",
        "bytes": 1175007,
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21"
      }
    ],
    "final_url": "https://poe2db.tw/kr/Curse_Area",
    "collected_at": "2026-09-17T18:11:23.251252+00:00",
    "http_status": 200,
    "content_type": "text/html; charset=utf-8",
    "path": "responses/be6b82d429386fce9bec.1.html",
    "bytes": 1175007,
    "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
    "structure_status": "detail_structure_observed",
    "redirected": false,
    "same_final_url_candidates": [],
    "original_manifest_index": 1
  },
  "structure_status": "detail_structure_observed",
  "identifier_status": "identifier_table_observed",
  "official_links": [
    {
      "expression_id": "be6b82d429386fce:table:25112",
      "ids": [
        "curses7"
      ],
      "hashes": [
        "28229"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/28229",
          "pointer": "/nodes/28229",
          "object_key": "28229",
          "internal_id": "curses7",
          "skill": 28229,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:25112:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": []
    },
    {
      "expression_id": "be6b82d429386fce:table:1164353",
      "ids": [
        "curses8"
      ],
      "hashes": [
        "8540"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8540",
          "pointer": "/nodes/8540",
          "object_key": "8540",
          "internal_id": "curses8",
          "skill": 8540,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1164353:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": []
    },
    {
      "expression_id": "be6b82d429386fce:table:1166021",
      "ids": [
        "curses9"
      ],
      "hashes": [
        "45230"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/45230",
          "pointer": "/nodes/45230",
          "object_key": "45230",
          "internal_id": "curses9",
          "skill": 45230,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1166021:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": []
    },
    {
      "expression_id": "be6b82d429386fce:table:1168239",
      "ids": [
        "AscendancyWitch3Small1"
      ],
      "hashes": [
        "8611"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8611",
          "pointer": "/nodes/8611",
          "object_key": "8611",
          "internal_id": "AscendancyWitch3Small1",
          "skill": 8611,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1168239:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": [
        {
          "relation_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3/overridePairs/8611:override",
          "kind": "override",
          "owner_pointer": "/classes/1/ascendancies/3",
          "owner_record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3",
          "pointer": "/classes/1/ascendancies/3/overridePairs/8611",
          "order": 4,
          "original": {
            "reference_value": "8611",
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/nodes/8611",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8611",
                "area": "nodes"
              }
            ],
            "status": "resolved_reference"
          },
          "replacement": {
            "reference_value": 28740,
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/skillOverrides/28740",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/28740",
                "area": "skillOverrides"
              }
            ],
            "status": "resolved_reference"
          }
        }
      ]
    },
    {
      "expression_id": "be6b82d429386fce:table:1170677",
      "ids": [
        "AscendancyWitch3Small2"
      ],
      "hashes": [
        "62797"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/62797",
          "pointer": "/nodes/62797",
          "object_key": "62797",
          "internal_id": "AscendancyWitch3Small2",
          "skill": 62797,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1170677:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": [
        {
          "relation_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3/overridePairs/62797:override",
          "kind": "override",
          "owner_pointer": "/classes/1/ascendancies/3",
          "owner_record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3",
          "pointer": "/classes/1/ascendancies/3/overridePairs/62797",
          "order": 5,
          "original": {
            "reference_value": "62797",
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/nodes/62797",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/62797",
                "area": "nodes"
              }
            ],
            "status": "resolved_reference"
          },
          "replacement": {
            "reference_value": 11965,
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/skillOverrides/11965",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/11965",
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
    "record_id": "be6b82d429386fce:popup:1166556",
    "page_id": "be6b82d429386fce:page",
    "order": 3,
    "raw": {
      "character_start": 1166556,
      "character_end": 1167724,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div><div class=\"separator\"></div><div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>15</span>% 증가</div>\n        </div>\n\n\n\n        <div>\n            Curse Area\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            저주 범위\n        \n    \n    \n        \n            전직: 리치캐릭터: 위치저주의 효과 범위 15% 증가\n        \n\n\n\n        \n            Curse Area\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "be6b82d429386fce:table:25112",
      "be6b82d429386fce:table:1164353",
      "be6b82d429386fce:table:1166021",
      "be6b82d429386fce:table:1168239",
      "be6b82d429386fce:table:1170677"
    ],
    "names": [
      {
        "character_start": 1166674,
        "character_end": 1166762,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>",
        "text": "\n            저주 범위\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 1166840,
        "character_end": 1167082,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div>",
        "text": "전직: 리치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1166894,
            "character_end": 1167069,
            "html": "<a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a>",
            "text": "리치",
            "attrs": {
              "class": "Witch",
              "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db",
              "href": "/kr/Lich"
            },
            "url": "https://poe2db.tw/kr/Lich"
          }
        ]
      },
      {
        "character_start": 1167082,
        "character_end": 1167326,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div>",
        "text": "캐릭터: 위치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1167137,
            "character_end": 1167313,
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
    ],
    "interpretation_status": "document_css_role_only",
    "interpretation_note": "ascendancyPassivePopup 외 팝업은 별도 원문; passivePopup의 개별 Attr 대응은 이름/순번으로 확정하지 않음"
  },
  {
    "record_id": "be6b82d429386fce:popup:1168994",
    "page_id": "be6b82d429386fce:page",
    "order": 4,
    "raw": {
      "character_start": 1168994,
      "character_end": 1170162,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div><div class=\"separator\"></div><div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>15</span>% 증가</div>\n        </div>\n\n\n\n        <div>\n            Curse Area\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            저주 범위\n        \n    \n    \n        \n            전직: 리치캐릭터: 위치저주의 효과 범위 15% 증가\n        \n\n\n\n        \n            Curse Area\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "be6b82d429386fce:table:25112",
      "be6b82d429386fce:table:1164353",
      "be6b82d429386fce:table:1166021",
      "be6b82d429386fce:table:1168239",
      "be6b82d429386fce:table:1170677"
    ],
    "names": [
      {
        "character_start": 1169112,
        "character_end": 1169200,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>",
        "text": "\n            저주 범위\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 1169278,
        "character_end": 1169520,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div>",
        "text": "전직: 리치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1169332,
            "character_end": 1169507,
            "html": "<a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a>",
            "text": "리치",
            "attrs": {
              "class": "Witch",
              "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db",
              "href": "/kr/Lich"
            },
            "url": "https://poe2db.tw/kr/Lich"
          }
        ]
      },
      {
        "character_start": 1169520,
        "character_end": 1169764,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div>",
        "text": "캐릭터: 위치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1169575,
            "character_end": 1169751,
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
    ],
    "interpretation_status": "document_css_role_only",
    "interpretation_note": "ascendancyPassivePopup 외 팝업은 별도 원문; passivePopup의 개별 Attr 대응은 이름/순번으로 확정하지 않음"
  }
]
```

본 전직 효과:

추가 팝업: 전체 3 · 표시 1 · 생략 2

```json
{
  "total": 3,
  "shown": 1,
  "omitted": 2,
  "items": [
    {
      "record_id": "be6b82d429386fce:popup:23978",
      "page_id": "be6b82d429386fce:page",
      "order": 0,
      "raw": {
        "character_start": 23978,
        "character_end": 24621,
        "html": "<div class=\"newItemPopup passivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>10</span>% 증가</div>\n        </div>\n\n\n\n        <div>\n            Curse Area\n        </div>\n    </div>\n</div>",
        "text": "\n    \n\n        \n            저주 범위\n        \n    \n    \n        \n            저주의 효과 범위 10% 증가\n        \n\n\n\n        \n            Curse Area\n        \n    \n",
        "tag": "div",
        "attrs": {
          "class": "newItemPopup passivePopup item-popup--poe2 "
        }
      },
      "popup_type": "passivePopup",
      "popup_id": null,
      "role": "embedded_additional_popup",
      "expression_ids": [],
      "names": [
        {
          "character_start": 24086,
          "character_end": 24174,
          "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>",
          "text": "\n            저주 범위\n        ",
          "tag": "div",
          "attrs": {
            "class": "itemName typeLine"
          }
        }
      ],
      "properties": [],
      "interpretation_status": "document_css_role_only",
      "interpretation_note": "ascendancyPassivePopup 외 팝업은 별도 원문; passivePopup의 개별 Attr 대응은 이름/순번으로 확정하지 않음"
    }
  ],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

추가 팝업 효과: 전체 3 · 표시 1 · 생략 2

```json
{
  "total": 3,
  "shown": 1,
  "omitted": 2,
  "items": [
    {
      "record_id": "be6b82d429386fce:effects:24252",
      "page_id": "be6b82d429386fce:page",
      "order": 0,
      "raw": {
        "character_start": 24252,
        "character_end": 24533,
        "html": "<div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>10</span>% 증가</div>",
        "text": "저주의 효과 범위 10% 증가",
        "tag": "div",
        "attrs": {
          "class": "implicitMod"
        }
      },
      "popup_record_id": "be6b82d429386fce:popup:23978",
      "expression_ids": [],
      "context": "embedded_additional_popup"
    }
  ],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

페이지 맥락: 전체 0 · 표시 0 · 생략 0

```json
{
  "total": 0,
  "shown": 0,
  "omitted": 0,
  "items": [],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

페이지 본 팝업 효과 후보(표현별 연결 미확정): 전체 2 · 표시 1 · 생략 1

```json
{
  "total": 2,
  "shown": 1,
  "omitted": 1,
  "items": [
    {
      "record_id": "be6b82d429386fce:effects:1167355",
      "page_id": "be6b82d429386fce:page",
      "order": 3,
      "raw": {
        "character_start": 1167355,
        "character_end": 1167636,
        "html": "<div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>15</span>% 증가</div>",
        "text": "저주의 효과 범위 15% 증가",
        "tag": "div",
        "attrs": {
          "class": "implicitMod"
        }
      },
      "popup_record_id": "be6b82d429386fce:popup:1166556",
      "expression_ids": [
        "be6b82d429386fce:table:25112",
        "be6b82d429386fce:table:1164353",
        "be6b82d429386fce:table:1166021",
        "be6b82d429386fce:table:1168239",
        "be6b82d429386fce:table:1170677"
      ],
      "context": "main_ascendancy_popup"
    }
  ],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

언어·후속 확인:

```json
{
  "language_links": [
    {
      "record_id": "be6b82d429386fce:language_links:16302",
      "page_id": "be6b82d429386fce:page",
      "order": 0,
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "raw": {
        "character_start": 16302,
        "character_end": 16363,
        "html": "<a class=\"dropdown-item\" href=\"/us/Curse_Area\">US English</a>",
        "text": "US English",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/us/Curse_Area"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/us/Curse_Area",
      "hover_url": null
    },
    {
      "record_id": "be6b82d429386fce:language_links:16393",
      "page_id": "be6b82d429386fce:page",
      "order": 1,
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "raw": {
        "character_start": 16393,
        "character_end": 16450,
        "html": "<a class=\"dropdown-item\" href=\"/kr/Curse_Area\">KR 한국어</a>",
        "text": "KR 한국어",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/kr/Curse_Area"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/kr/Curse_Area",
      "hover_url": null
    }
  ],
  "english_candidates": [
    {
      "url": "https://poe2db.tw/us/Curse_Area",
      "source_page_id": "be6b82d429386fce:page",
      "language_link_id": "be6b82d429386fce:language_links:16302",
      "status": "not_collected",
      "previous_local_source": null
    }
  ],
  "followups": [
    {
      "page_id": "be6b82d429386fce:page",
      "kind": "expression_popup_binding_unconfirmed",
      "reason": "복수 표/본 팝업 또는 passivePopup 구조: 페이지 후보 보존, 효과 자동 할당 안 함"
    }
  ]
}
```

## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8611

검색 일치 근거:

```json
[
  {
    "space": "poe2db_page",
    "field": "URL",
    "value": "https://poe2db.tw/kr/Curse_Area",
    "match": "exact",
    "relation_scope": "페이지 후보; 개별 효과 귀속 미확정",
    "matched_owner": "be6b82d429386fce:page"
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
    "Witch3",
    "Witch3b"
  ],
  "evidence": [
    {
      "type": "node_ascendancyId",
      "pointer": "/nodes/8611/ascendancyId",
      "value": "Witch3",
      "declaration_pointers": [
        "/classes/1/ascendancies/2"
      ],
      "status": "declared"
    },
    {
      "type": "override_owner",
      "owner": "/classes/1/ascendancies/3",
      "class_pointer": "/classes/1",
      "ascendancy_id": "Witch3b",
      "pair_pointer": "/classes/1/ascendancies/3/overridePairs/8611",
      "side": "original"
    }
  ]
}
```

### 공식 원문

이름: Curse Area

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8611",
    "pointer": "/nodes/8611",
    "source_key": "8611",
    "raw": {
      "id": "AscendancyWitch3Small1",
      "skill": 8611,
      "name": "Curse Area",
      "icon": "Art/2DArt/SkillIcons/passives/Lich/LichNode.png",
      "ascendancyId": "Witch3",
      "stats": [
        "15% increased Area of Effect of [Curse|Curses]"
      ],
      "group": 1215,
      "orbit": 8,
      "orbitIndex": 56,
      "x": 4194.04,
      "y": -17880.1,
      "out": [
        "59"
      ],
      "in": [
        "23352"
      ],
      "edges": [
        4639,
        4642
      ]
    },
    "identifiers": {
      "skill": 8611,
      "id": "AscendancyWitch3Small1",
      "name": "Curse Area"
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
      "side": "original",
      "relationship": {
        "relation_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3/overridePairs/8611:override",
        "kind": "override",
        "owner_pointer": "/classes/1/ascendancies/3",
        "owner_record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3",
        "pointer": "/classes/1/ascendancies/3/overridePairs/8611",
        "order": 4,
        "original": {
          "reference_value": "8611",
          "searched_areas": [
            "nodes",
            "skillOverrides"
          ],
          "candidates": [
            {
              "pointer": "/nodes/8611",
              "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8611",
              "area": "nodes"
            }
          ],
          "status": "resolved_reference"
        },
        "replacement": {
          "reference_value": 28740,
          "searched_areas": [
            "nodes",
            "skillOverrides"
          ],
          "candidates": [
            {
              "pointer": "/skillOverrides/28740",
              "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/28740",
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

보강 자료의 표현·효과 연결 상태:

```json
{
  "expression_popup_binding": "page_candidates_unconfirmed",
  "interpretation_note": "별도 수집 시점의 페이지 원문. 식별 표 일치는 효과/버전 동일성이나 개별 팝업 귀속 확정이 아님. passivePopup 등은 별도 원문 영역에 유지.",
  "provenance": {
    "page_id": "be6b82d429386fce:page",
    "source_url": "https://poe2db.tw/kr/Curse_Area",
    "collected_at": "2026-09-17T18:11:23.251252+00:00",
    "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
    "version_status": "version_unconfirmed",
    "manifest_pointer": "/1",
    "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
    "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
    "source_row_ids": [
      "7396f8a0c2afc213:abyssal-link:39345"
    ],
    "scope": "representative_extras",
    "normalized_path": "derived/abyssal_supplement/normalized.json"
  }
}
```

### PoE2DB 한국어 상세

```json
{
  "page_id": "be6b82d429386fce:page",
  "source": {
    "request_url": "https://poe2db.tw/kr/Curse_Area",
    "status": "stored",
    "source_row_ids": [
      "7396f8a0c2afc213:abyssal-link:39345"
    ],
    "role": "abyssal_supplement",
    "version_status": "version_unconfirmed",
    "collection_id": "abyssal_supplement",
    "attempts": [
      {
        "request_url": "https://poe2db.tw/kr/Curse_Area",
        "final_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "http_status": 200,
        "content_type": "text/html; charset=utf-8",
        "path": "responses/be6b82d429386fce9bec.1.html",
        "bytes": 1175007,
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21"
      }
    ],
    "final_url": "https://poe2db.tw/kr/Curse_Area",
    "collected_at": "2026-09-17T18:11:23.251252+00:00",
    "http_status": 200,
    "content_type": "text/html; charset=utf-8",
    "path": "responses/be6b82d429386fce9bec.1.html",
    "bytes": 1175007,
    "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
    "structure_status": "detail_structure_observed",
    "redirected": false,
    "same_final_url_candidates": [],
    "original_manifest_index": 1
  },
  "structure_status": "detail_structure_observed",
  "identifier_status": "identifier_table_observed",
  "official_links": [
    {
      "expression_id": "be6b82d429386fce:table:25112",
      "ids": [
        "curses7"
      ],
      "hashes": [
        "28229"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/28229",
          "pointer": "/nodes/28229",
          "object_key": "28229",
          "internal_id": "curses7",
          "skill": 28229,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:25112:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": []
    },
    {
      "expression_id": "be6b82d429386fce:table:1164353",
      "ids": [
        "curses8"
      ],
      "hashes": [
        "8540"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8540",
          "pointer": "/nodes/8540",
          "object_key": "8540",
          "internal_id": "curses8",
          "skill": 8540,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1164353:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": []
    },
    {
      "expression_id": "be6b82d429386fce:table:1166021",
      "ids": [
        "curses9"
      ],
      "hashes": [
        "45230"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/45230",
          "pointer": "/nodes/45230",
          "object_key": "45230",
          "internal_id": "curses9",
          "skill": 45230,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1166021:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": []
    },
    {
      "expression_id": "be6b82d429386fce:table:1168239",
      "ids": [
        "AscendancyWitch3Small1"
      ],
      "hashes": [
        "8611"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8611",
          "pointer": "/nodes/8611",
          "object_key": "8611",
          "internal_id": "AscendancyWitch3Small1",
          "skill": 8611,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1168239:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": [
        {
          "relation_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3/overridePairs/8611:override",
          "kind": "override",
          "owner_pointer": "/classes/1/ascendancies/3",
          "owner_record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3",
          "pointer": "/classes/1/ascendancies/3/overridePairs/8611",
          "order": 4,
          "original": {
            "reference_value": "8611",
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/nodes/8611",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/8611",
                "area": "nodes"
              }
            ],
            "status": "resolved_reference"
          },
          "replacement": {
            "reference_value": 28740,
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/skillOverrides/28740",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/28740",
                "area": "skillOverrides"
              }
            ],
            "status": "resolved_reference"
          }
        }
      ]
    },
    {
      "expression_id": "be6b82d429386fce:table:1170677",
      "ids": [
        "AscendancyWitch3Small2"
      ],
      "hashes": [
        "62797"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/62797",
          "pointer": "/nodes/62797",
          "object_key": "62797",
          "internal_id": "AscendancyWitch3Small2",
          "skill": 62797,
          "name": "Curse Area",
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
      "record_id": "be6b82d429386fce:table:1170677:official",
      "page_id": "be6b82d429386fce:page",
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": [
        {
          "relation_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3/overridePairs/62797:override",
          "kind": "override",
          "owner_pointer": "/classes/1/ascendancies/3",
          "owner_record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3",
          "pointer": "/classes/1/ascendancies/3/overridePairs/62797",
          "order": 5,
          "original": {
            "reference_value": "62797",
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/nodes/62797",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/62797",
                "area": "nodes"
              }
            ],
            "status": "resolved_reference"
          },
          "replacement": {
            "reference_value": 11965,
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/skillOverrides/11965",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/11965",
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
    "record_id": "be6b82d429386fce:popup:1166556",
    "page_id": "be6b82d429386fce:page",
    "order": 3,
    "raw": {
      "character_start": 1166556,
      "character_end": 1167724,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div><div class=\"separator\"></div><div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>15</span>% 증가</div>\n        </div>\n\n\n\n        <div>\n            Curse Area\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            저주 범위\n        \n    \n    \n        \n            전직: 리치캐릭터: 위치저주의 효과 범위 15% 증가\n        \n\n\n\n        \n            Curse Area\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "be6b82d429386fce:table:25112",
      "be6b82d429386fce:table:1164353",
      "be6b82d429386fce:table:1166021",
      "be6b82d429386fce:table:1168239",
      "be6b82d429386fce:table:1170677"
    ],
    "names": [
      {
        "character_start": 1166674,
        "character_end": 1166762,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>",
        "text": "\n            저주 범위\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 1166840,
        "character_end": 1167082,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div>",
        "text": "전직: 리치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1166894,
            "character_end": 1167069,
            "html": "<a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a>",
            "text": "리치",
            "attrs": {
              "class": "Witch",
              "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db",
              "href": "/kr/Lich"
            },
            "url": "https://poe2db.tw/kr/Lich"
          }
        ]
      },
      {
        "character_start": 1167082,
        "character_end": 1167326,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div>",
        "text": "캐릭터: 위치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1167137,
            "character_end": 1167313,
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
    ],
    "interpretation_status": "document_css_role_only",
    "interpretation_note": "ascendancyPassivePopup 외 팝업은 별도 원문; passivePopup의 개별 Attr 대응은 이름/순번으로 확정하지 않음"
  },
  {
    "record_id": "be6b82d429386fce:popup:1168994",
    "page_id": "be6b82d429386fce:page",
    "order": 4,
    "raw": {
      "character_start": 1168994,
      "character_end": 1170162,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div><div class=\"separator\"></div><div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>15</span>% 증가</div>\n        </div>\n\n\n\n        <div>\n            Curse Area\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            저주 범위\n        \n    \n    \n        \n            전직: 리치캐릭터: 위치저주의 효과 범위 15% 증가\n        \n\n\n\n        \n            Curse Area\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "be6b82d429386fce:table:25112",
      "be6b82d429386fce:table:1164353",
      "be6b82d429386fce:table:1166021",
      "be6b82d429386fce:table:1168239",
      "be6b82d429386fce:table:1170677"
    ],
    "names": [
      {
        "character_start": 1169112,
        "character_end": 1169200,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>",
        "text": "\n            저주 범위\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 1169278,
        "character_end": 1169520,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div>",
        "text": "전직: 리치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1169332,
            "character_end": 1169507,
            "html": "<a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a>",
            "text": "리치",
            "attrs": {
              "class": "Witch",
              "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db",
              "href": "/kr/Lich"
            },
            "url": "https://poe2db.tw/kr/Lich"
          }
        ]
      },
      {
        "character_start": 1169520,
        "character_end": 1169764,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div>",
        "text": "캐릭터: 위치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 1169575,
            "character_end": 1169751,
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
    ],
    "interpretation_status": "document_css_role_only",
    "interpretation_note": "ascendancyPassivePopup 외 팝업은 별도 원문; passivePopup의 개별 Attr 대응은 이름/순번으로 확정하지 않음"
  }
]
```

본 전직 효과:

추가 팝업: 전체 3 · 표시 1 · 생략 2

```json
{
  "total": 3,
  "shown": 1,
  "omitted": 2,
  "items": [
    {
      "record_id": "be6b82d429386fce:popup:23978",
      "page_id": "be6b82d429386fce:page",
      "order": 0,
      "raw": {
        "character_start": 23978,
        "character_end": 24621,
        "html": "<div class=\"newItemPopup passivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>10</span>% 증가</div>\n        </div>\n\n\n\n        <div>\n            Curse Area\n        </div>\n    </div>\n</div>",
        "text": "\n    \n\n        \n            저주 범위\n        \n    \n    \n        \n            저주의 효과 범위 10% 증가\n        \n\n\n\n        \n            Curse Area\n        \n    \n",
        "tag": "div",
        "attrs": {
          "class": "newItemPopup passivePopup item-popup--poe2 "
        }
      },
      "popup_type": "passivePopup",
      "popup_id": null,
      "role": "embedded_additional_popup",
      "expression_ids": [],
      "names": [
        {
          "character_start": 24086,
          "character_end": 24174,
          "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">저주 범위</span>\n        </div>",
          "text": "\n            저주 범위\n        ",
          "tag": "div",
          "attrs": {
            "class": "itemName typeLine"
          }
        }
      ],
      "properties": [],
      "interpretation_status": "document_css_role_only",
      "interpretation_note": "ascendancyPassivePopup 외 팝업은 별도 원문; passivePopup의 개별 Attr 대응은 이름/순번으로 확정하지 않음"
    }
  ],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

추가 팝업 효과: 전체 3 · 표시 1 · 생략 2

```json
{
  "total": 3,
  "shown": 1,
  "omitted": 2,
  "items": [
    {
      "record_id": "be6b82d429386fce:effects:24252",
      "page_id": "be6b82d429386fce:page",
      "order": 0,
      "raw": {
        "character_start": 24252,
        "character_end": 24533,
        "html": "<div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>10</span>% 증가</div>",
        "text": "저주의 효과 범위 10% 증가",
        "tag": "div",
        "attrs": {
          "class": "implicitMod"
        }
      },
      "popup_record_id": "be6b82d429386fce:popup:23978",
      "expression_ids": [],
      "context": "embedded_additional_popup"
    }
  ],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

페이지 맥락: 전체 0 · 표시 0 · 생략 0

```json
{
  "total": 0,
  "shown": 0,
  "omitted": 0,
  "items": [],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

페이지 본 팝업 효과 후보(표현별 연결 미확정): 전체 2 · 표시 1 · 생략 1

```json
{
  "total": 2,
  "shown": 1,
  "omitted": 1,
  "items": [
    {
      "record_id": "be6b82d429386fce:effects:1167355",
      "page_id": "be6b82d429386fce:page",
      "order": 3,
      "raw": {
        "character_start": 1167355,
        "character_end": 1167636,
        "html": "<div class=\"implicitMod\"><a data-keyword=\"Curse\" href=\"Curses\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/f576801e278f8edbba4bce4b20b4227017682cd96305f3c7f9c1e33c4f19436f\">저주</a>의 효과 범위 <span class='mod-value'>15</span>% 증가</div>",
        "text": "저주의 효과 범위 15% 증가",
        "tag": "div",
        "attrs": {
          "class": "implicitMod"
        }
      },
      "popup_record_id": "be6b82d429386fce:popup:1166556",
      "expression_ids": [
        "be6b82d429386fce:table:25112",
        "be6b82d429386fce:table:1164353",
        "be6b82d429386fce:table:1166021",
        "be6b82d429386fce:table:1168239",
        "be6b82d429386fce:table:1170677"
      ],
      "context": "main_ascendancy_popup"
    }
  ],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

언어·후속 확인:

```json
{
  "language_links": [
    {
      "record_id": "be6b82d429386fce:language_links:16302",
      "page_id": "be6b82d429386fce:page",
      "order": 0,
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "raw": {
        "character_start": 16302,
        "character_end": 16363,
        "html": "<a class=\"dropdown-item\" href=\"/us/Curse_Area\">US English</a>",
        "text": "US English",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/us/Curse_Area"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/us/Curse_Area",
      "hover_url": null
    },
    {
      "record_id": "be6b82d429386fce:language_links:16393",
      "page_id": "be6b82d429386fce:page",
      "order": 1,
      "source": {
        "page_id": "be6b82d429386fce:page",
        "source_url": "https://poe2db.tw/kr/Curse_Area",
        "collected_at": "2026-09-17T18:11:23.251252+00:00",
        "sha256": "8a46385f9ecec7857b3188f2e4166873aeebc7820e2a261cd2a8aef0f5fa0d21",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/1",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/be6b82d429386fce9bec.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:39345"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "raw": {
        "character_start": 16393,
        "character_end": 16450,
        "html": "<a class=\"dropdown-item\" href=\"/kr/Curse_Area\">KR 한국어</a>",
        "text": "KR 한국어",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/kr/Curse_Area"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/kr/Curse_Area",
      "hover_url": null
    }
  ],
  "english_candidates": [
    {
      "url": "https://poe2db.tw/us/Curse_Area",
      "source_page_id": "be6b82d429386fce:page",
      "language_link_id": "be6b82d429386fce:language_links:16302",
      "status": "not_collected",
      "previous_local_source": null
    }
  ],
  "followups": [
    {
      "page_id": "be6b82d429386fce:page",
      "kind": "expression_popup_binding_unconfirmed",
      "reason": "복수 표/본 팝업 또는 passivePopup 구조: 페이지 후보 보존, 효과 자동 할당 안 함"
    }
  ]
}
```

