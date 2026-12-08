# Character System 저장 자료 조회



AUDITED_PARTIAL. 공식 commit_labeled_0.5.5와 PoE2DB version_unconfirmed를 분리합니다. 식별 문자열 일치는 효과·버전 동일성 및 인게임 검증이 아닙니다. override를 적용하지 않았습니다. baseline 0.5는 이번 조회에 포함하지 않습니다.



정상 연결된 검색 결과

전체 1 · 표시 1 · 생략 0



## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/23710

검색 일치 근거:

```json
[
  {
    "space": "poe2db_expressions",
    "field": "record_id",
    "value": "1d53c9402972e0b5:table:25291",
    "match": "exact",
    "relation_scope": "명시 식별 표 후보",
    "source_expression_ids": [
      "1d53c9402972e0b5:table:25291"
    ],
    "selection_basis": "저장 HTML ID/hash와 공식 원본 비교; 저장 연결 후보는 별도 검증",
    "matched_owner": "1d53c9402972e0b5:page"
  },
  {
    "space": "poe2db_official_link",
    "field": "record_id",
    "value": "1d53c9402972e0b5:table:25291:official",
    "match": "substring",
    "relation_scope": "명시 식별 표 후보",
    "source_expression_ids": [
      "1d53c9402972e0b5:table:25291"
    ],
    "selection_basis": "저장 HTML ID/hash와 공식 원본 비교; 저장 연결 후보는 별도 검증",
    "matched_owner": "1d53c9402972e0b5:page"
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
    "Witch3"
  ],
  "evidence": [
    {
      "type": "node_ascendancyId",
      "pointer": "/nodes/23710/ascendancyId",
      "value": "Witch3",
      "declaration_pointers": [
        "/classes/1/ascendancies/2"
      ],
      "status": "declared"
    }
  ]
}
```

정확한 로컬 ID로 일치한 원문(추가 자료 표시 제한과 별도):

```json
{
  "records": [
    {
      "record_id": "1d53c9402972e0b5:table:25291",
      "page_id": "1d53c9402972e0b5:page",
      "order": 0,
      "source": {
        "page_id": "1d53c9402972e0b5:page",
        "source_url": "https://poe2db.tw/kr/Necromancer",
        "collected_at": "2026-09-17T18:11:21.444529+00:00",
        "sha256": "fa4090fbe9756798f2ac4433f5cbf4de4d5e73ce8de9f0839267880691f5be92",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/0",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/1d53c9402972e0b5590b.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:38108"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "raw": {
        "character_start": 25291,
        "character_end": 26033,
        "html": "<table class='table table-hover table-striped mb-0 filters bg-dark '><thead><tr><th>이름</th><th>상세 설명 표시</th></tr></thead><tbody>\n<tr><td>ID</td><td>AscendancyWitch3Start_</td></tr>\n<tr><td>Icon</td><td><img loading=\"lazy\" src=\"https://cdn.poe2db.tw/image/Art/2DArt/SkillIcons/passives/damage.webp\" alt=\"damage\" /></td></tr>\n<tr><td>AscendancyID</td><td><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></td></tr>\n<tr><td>PassiveSkillsHash</td><td>23710</td></tr>\n<tr><td>Tags</td><td><span class=\"badge bg-info\">isAscendancyStart: true</span> <span class=\"badge bg-info\">isUsed: true</span></td></tr></tbody></table>",
        "text": "이름상세 설명 표시\nIDAscendancyWitch3Start_\nIcon\nAscendancyID리치\nPassiveSkillsHash23710\nTagsisAscendancyStart: true isUsed: true",
        "tag": "table",
        "attrs": {
          "class": "table table-hover table-striped mb-0 filters bg-dark "
        }
      },
      "expression_id": "1d53c9402972e0b5:table:25291",
      "rows": [
        {
          "character_start": 25367,
          "character_end": 25404,
          "html": "<tr><th>이름</th><th>상세 설명 표시</th></tr>",
          "text": "이름상세 설명 표시",
          "label": "이름",
          "value": "상세 설명 표시",
          "value_html": "<th>상세 설명 표시</th>",
          "links": []
        },
        {
          "character_start": 25420,
          "character_end": 25471,
          "html": "<tr><td>ID</td><td>AscendancyWitch3Start_</td></tr>",
          "text": "IDAscendancyWitch3Start_",
          "label": "ID",
          "value": "AscendancyWitch3Start_",
          "value_html": "<td>AscendancyWitch3Start_</td>",
          "links": []
        },
        {
          "character_start": 25472,
          "character_end": 25614,
          "html": "<tr><td>Icon</td><td><img loading=\"lazy\" src=\"https://cdn.poe2db.tw/image/Art/2DArt/SkillIcons/passives/damage.webp\" alt=\"damage\" /></td></tr>",
          "text": "Icon",
          "label": "Icon",
          "value": "",
          "value_html": "<td><img loading=\"lazy\" src=\"https://cdn.poe2db.tw/image/Art/2DArt/SkillIcons/passives/damage.webp\" alt=\"damage\" /></td>",
          "links": []
        },
        {
          "character_start": 25615,
          "character_end": 25829,
          "html": "<tr><td>AscendancyID</td><td><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></td></tr>",
          "text": "AscendancyID리치",
          "label": "AscendancyID",
          "value": "리치",
          "value_html": "<td><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></td>",
          "links": [
            {
              "character_start": 25644,
              "character_end": 25819,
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
          "character_start": 25830,
          "character_end": 25879,
          "html": "<tr><td>PassiveSkillsHash</td><td>23710</td></tr>",
          "text": "PassiveSkillsHash23710",
          "label": "PassiveSkillsHash",
          "value": "23710",
          "value_html": "<td>23710</td>",
          "links": []
        },
        {
          "character_start": 25880,
          "character_end": 26017,
          "html": "<tr><td>Tags</td><td><span class=\"badge bg-info\">isAscendancyStart: true</span> <span class=\"badge bg-info\">isUsed: true</span></td></tr>",
          "text": "TagsisAscendancyStart: true isUsed: true",
          "label": "Tags",
          "value": "isAscendancyStart: true isUsed: true",
          "value_html": "<td><span class=\"badge bg-info\">isAscendancyStart: true</span> <span class=\"badge bg-info\">isUsed: true</span></td>",
          "links": []
        }
      ],
      "poe2db_ids": [
        "AscendancyWitch3Start_"
      ],
      "passive_skills_hashes": [
        "23710"
      ],
      "main_popup_ids": [
        "1d53c9402972e0b5:popup:23924"
      ],
      "popup_binding": "same_page_unique_ascendancy_class"
    }
  ],
  "source_rows": []
}
```

### 공식 원문

이름: Necromancer

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/23710",
    "pointer": "/nodes/23710",
    "source_key": "23710",
    "raw": {
      "id": "AscendancyWitch3Start_",
      "skill": 23710,
      "name": "Necromancer",
      "icon": "Art/2DArt/SkillIcons/passives/damage.png",
      "ascendancyId": "Witch3",
      "isAscendancyStart": true,
      "stats": [],
      "group": 1215,
      "orbit": 9,
      "orbitIndex": 0,
      "x": 5253.69,
      "y": -19013.2,
      "out": [
        "58751",
        "2995",
        "51142",
        "39241",
        "33141",
        "62797"
      ],
      "in": [
        "54447"
      ],
      "edges": [
        3147,
        4648,
        4649,
        4650,
        4651,
        4652,
        4653
      ]
    },
    "identifiers": {
      "skill": 23710,
      "id": "AscendancyWitch3Start_",
      "name": "Necromancer"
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
  "expression_popup_binding": "same_page_unique_ascendancy_class",
  "interpretation_note": "별도 수집 시점의 페이지 원문. 식별 표 일치는 효과/버전 동일성이나 개별 팝업 귀속 확정이 아님. passivePopup 등은 별도 원문 영역에 유지.",
  "provenance": {
    "page_id": "1d53c9402972e0b5:page",
    "source_url": "https://poe2db.tw/kr/Necromancer",
    "collected_at": "2026-09-17T18:11:21.444529+00:00",
    "sha256": "fa4090fbe9756798f2ac4433f5cbf4de4d5e73ce8de9f0839267880691f5be92",
    "version_status": "version_unconfirmed",
    "manifest_pointer": "/0",
    "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
    "local_path": "collections/poe2db_abyssal_supplement/responses/1d53c9402972e0b5590b.1.html",
    "source_row_ids": [
      "7396f8a0c2afc213:abyssal-link:38108"
    ],
    "scope": "representative_extras",
    "normalized_path": "derived/abyssal_supplement/normalized.json"
  }
}
```

### PoE2DB 한국어 상세

```json
{
  "page_id": "1d53c9402972e0b5:page",
  "source": {
    "request_url": "https://poe2db.tw/kr/Necromancer",
    "status": "stored",
    "source_row_ids": [
      "7396f8a0c2afc213:abyssal-link:38108"
    ],
    "role": "abyssal_supplement",
    "version_status": "version_unconfirmed",
    "collection_id": "abyssal_supplement",
    "attempts": [
      {
        "request_url": "https://poe2db.tw/kr/Necromancer",
        "final_url": "https://poe2db.tw/kr/Necromancer",
        "collected_at": "2026-09-17T18:11:21.444529+00:00",
        "http_status": 200,
        "content_type": "text/html; charset=utf-8",
        "path": "responses/1d53c9402972e0b5590b.1.html",
        "bytes": 41404,
        "sha256": "fa4090fbe9756798f2ac4433f5cbf4de4d5e73ce8de9f0839267880691f5be92"
      }
    ],
    "final_url": "https://poe2db.tw/kr/Necromancer",
    "collected_at": "2026-09-17T18:11:21.444529+00:00",
    "http_status": 200,
    "content_type": "text/html; charset=utf-8",
    "path": "responses/1d53c9402972e0b5590b.1.html",
    "bytes": 41404,
    "sha256": "fa4090fbe9756798f2ac4433f5cbf4de4d5e73ce8de9f0839267880691f5be92",
    "structure_status": "detail_structure_observed",
    "redirected": false,
    "same_final_url_candidates": [],
    "original_manifest_index": 0
  },
  "structure_status": "detail_structure_observed",
  "identifier_status": "identifier_table_observed",
  "official_links": [
    {
      "expression_id": "1d53c9402972e0b5:table:25291",
      "ids": [
        "AscendancyWitch3Start_"
      ],
      "hashes": [
        "23710"
      ],
      "status": "id_hash_match",
      "candidate_space": "nodes_candidate",
      "candidates": [
        {
          "area": "nodes",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/23710",
          "pointer": "/nodes/23710",
          "object_key": "23710",
          "internal_id": "AscendancyWitch3Start_",
          "skill": 23710,
          "name": "Necromancer",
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
      "record_id": "1d53c9402972e0b5:table:25291:official",
      "page_id": "1d53c9402972e0b5:page",
      "source": {
        "page_id": "1d53c9402972e0b5:page",
        "source_url": "https://poe2db.tw/kr/Necromancer",
        "collected_at": "2026-09-17T18:11:21.444529+00:00",
        "sha256": "fa4090fbe9756798f2ac4433f5cbf4de4d5e73ce8de9f0839267880691f5be92",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/0",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/1d53c9402972e0b5590b.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:38108"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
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
    "record_id": "1d53c9402972e0b5:popup:23924",
    "page_id": "1d53c9402972e0b5:page",
    "order": 0,
    "raw": {
      "character_start": 23924,
      "character_end": 24783,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">네크로맨서</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div>\n        </div>\n\n\n\n        <div>\n            Necromancer\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            네크로맨서\n        \n    \n    \n        \n            전직: 리치캐릭터: 위치\n        \n\n\n\n        \n            Necromancer\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "1d53c9402972e0b5:table:25291"
    ],
    "names": [
      {
        "character_start": 24042,
        "character_end": 24130,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">네크로맨서</span>\n        </div>",
        "text": "\n            네크로맨서\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 24208,
        "character_end": 24450,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/02954e104f27cc55ceca070d8e58055a6ef829586e9213737d395791350df1db\" href=\"/kr/Lich\">리치</a></span></div>",
        "text": "전직: 리치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 24262,
            "character_end": 24437,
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
        "character_start": 24450,
        "character_end": 24694,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div>",
        "text": "캐릭터: 위치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 24505,
            "character_end": 24681,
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

추가 팝업: 전체 0 · 표시 0 · 생략 0

```json
{
  "total": 0,
  "shown": 0,
  "omitted": 0,
  "items": [],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\abyssal_supplement\\normalized.json"
}
```

추가 팝업 효과: 전체 0 · 표시 0 · 생략 0

```json
{
  "total": 0,
  "shown": 0,
  "omitted": 0,
  "items": [],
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

언어·후속 확인:

```json
{
  "language_links": [
    {
      "record_id": "1d53c9402972e0b5:language_links:16239",
      "page_id": "1d53c9402972e0b5:page",
      "order": 0,
      "source": {
        "page_id": "1d53c9402972e0b5:page",
        "source_url": "https://poe2db.tw/kr/Necromancer",
        "collected_at": "2026-09-17T18:11:21.444529+00:00",
        "sha256": "fa4090fbe9756798f2ac4433f5cbf4de4d5e73ce8de9f0839267880691f5be92",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/0",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/1d53c9402972e0b5590b.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:38108"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "raw": {
        "character_start": 16239,
        "character_end": 16301,
        "html": "<a class=\"dropdown-item\" href=\"/us/Necromancer\">US English</a>",
        "text": "US English",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/us/Necromancer"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/us/Necromancer",
      "hover_url": null
    },
    {
      "record_id": "1d53c9402972e0b5:language_links:16331",
      "page_id": "1d53c9402972e0b5:page",
      "order": 1,
      "source": {
        "page_id": "1d53c9402972e0b5:page",
        "source_url": "https://poe2db.tw/kr/Necromancer",
        "collected_at": "2026-09-17T18:11:21.444529+00:00",
        "sha256": "fa4090fbe9756798f2ac4433f5cbf4de4d5e73ce8de9f0839267880691f5be92",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/0",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/1d53c9402972e0b5590b.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:38108"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "raw": {
        "character_start": 16331,
        "character_end": 16389,
        "html": "<a class=\"dropdown-item\" href=\"/kr/Necromancer\">KR 한국어</a>",
        "text": "KR 한국어",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/kr/Necromancer"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/kr/Necromancer",
      "hover_url": null
    }
  ],
  "english_candidates": [
    {
      "url": "https://poe2db.tw/us/Necromancer",
      "source_page_id": "1d53c9402972e0b5:page",
      "language_link_id": "1d53c9402972e0b5:language_links:16239",
      "status": "not_collected",
      "previous_local_source": null
    }
  ],
  "followups": []
}
```

