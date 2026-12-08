# Character System 저장 자료 조회



AUDITED_PARTIAL. 공식 commit_labeled_0.5.5와 PoE2DB version_unconfirmed를 분리합니다. 식별 문자열 일치는 효과·버전 동일성 및 인게임 검증이 아닙니다. override를 적용하지 않았습니다. baseline 0.5는 이번 조회에 포함하지 않습니다.



정상 연결된 검색 결과

전체 1 · 표시 1 · 생략 0



## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/41162

검색 일치 근거:

```json
[
  {
    "space": "skillOverrides",
    "field": "record_id",
    "value": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/41162",
    "match": "substring",
    "matched_owner": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/41162"
  },
  {
    "space": "skillOverrides",
    "field": "pointer",
    "value": "/skillOverrides/41162",
    "match": "exact",
    "matched_owner": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/41162"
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
      "pointer": "/skillOverrides/41162/ascendancyId",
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
      "pair_pointer": "/classes/1/ascendancies/3/overridePairs/26085",
      "side": "replacement"
    }
  ]
}
```

### 공식 원문

이름: Umbral Well

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/41162",
    "pointer": "/skillOverrides/41162",
    "source_key": "41162",
    "raw": {
      "id": "AscendancyAltWitch1Notable2",
      "skill": 41162,
      "name": "Umbral Well",
      "icon": "Art/2DArt/SkillIcons/passives/Lich/AbyssalLichBoneGraft.png",
      "isNotable": true,
      "ascendancyId": "Witch3b",
      "stats": [
        "Skeletal [Minion|Minions] you would create instead grant you [LichSkeletalBuff|Umbral Souls] for each [Minion] you would have created"
      ]
    },
    "identifiers": {
      "skill": 41162,
      "id": "AscendancyAltWitch1Notable2",
      "name": "Umbral Well"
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
        "relation_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3/overridePairs/26085:override",
        "kind": "override",
        "owner_pointer": "/classes/1/ascendancies/3",
        "owner_record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3",
        "pointer": "/classes/1/ascendancies/3/overridePairs/26085",
        "order": 1,
        "original": {
          "reference_value": "26085",
          "searched_areas": [
            "nodes",
            "skillOverrides"
          ],
          "candidates": [
            {
              "pointer": "/nodes/26085",
              "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/26085",
              "area": "nodes"
            }
          ],
          "status": "resolved_reference"
        },
        "replacement": {
          "reference_value": 41162,
          "searched_areas": [
            "nodes",
            "skillOverrides"
          ],
          "candidates": [
            {
              "pointer": "/skillOverrides/41162",
              "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/41162",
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
  "expression_popup_binding": "same_page_unique_ascendancy_class",
  "interpretation_note": "별도 수집 시점의 페이지 원문. 식별 표 일치는 효과/버전 동일성이나 개별 팝업 귀속 확정이 아님. passivePopup 등은 별도 원문 영역에 유지.",
  "provenance": {
    "page_id": "ce460491d37e7aac:page",
    "source_url": "https://poe2db.tw/kr/Umbral_Well",
    "collected_at": "2026-09-17T18:11:35.106645+00:00",
    "sha256": "e44c1741da6a40df20b89d35c380810a252b445cb38af906ca260965c59d0892",
    "version_status": "version_unconfirmed",
    "manifest_pointer": "/7",
    "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
    "local_path": "collections/poe2db_abyssal_supplement/responses/ce460491d37e7aac7324.1.html",
    "source_row_ids": [
      "7396f8a0c2afc213:abyssal-link:50805"
    ],
    "scope": "representative_extras",
    "normalized_path": "derived/abyssal_supplement/normalized.json"
  }
}
```

### PoE2DB 한국어 상세

```json
{
  "page_id": "ce460491d37e7aac:page",
  "source": {
    "request_url": "https://poe2db.tw/kr/Umbral_Well",
    "status": "stored",
    "source_row_ids": [
      "7396f8a0c2afc213:abyssal-link:50805"
    ],
    "role": "abyssal_supplement",
    "version_status": "version_unconfirmed",
    "collection_id": "abyssal_supplement",
    "attempts": [
      {
        "request_url": "https://poe2db.tw/kr/Umbral_Well",
        "final_url": "https://poe2db.tw/kr/Umbral_Well",
        "collected_at": "2026-09-17T18:11:35.106645+00:00",
        "http_status": 200,
        "content_type": "text/html; charset=utf-8",
        "path": "responses/ce460491d37e7aac7324.1.html",
        "bytes": 30494,
        "sha256": "e44c1741da6a40df20b89d35c380810a252b445cb38af906ca260965c59d0892"
      }
    ],
    "final_url": "https://poe2db.tw/kr/Umbral_Well",
    "collected_at": "2026-09-17T18:11:35.106645+00:00",
    "http_status": 200,
    "content_type": "text/html; charset=utf-8",
    "path": "responses/ce460491d37e7aac7324.1.html",
    "bytes": 30494,
    "sha256": "e44c1741da6a40df20b89d35c380810a252b445cb38af906ca260965c59d0892",
    "structure_status": "detail_structure_observed",
    "redirected": false,
    "same_final_url_candidates": [],
    "original_manifest_index": 7
  },
  "structure_status": "detail_structure_observed",
  "identifier_status": "identifier_table_observed",
  "official_links": [
    {
      "expression_id": "ce460491d37e7aac:table:26189",
      "ids": [
        "AscendancyAltWitch1Notable2"
      ],
      "hashes": [
        "41162"
      ],
      "status": "id_hash_match",
      "candidate_space": "skillOverrides_candidate",
      "candidates": [
        {
          "area": "skillOverrides",
          "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/41162",
          "pointer": "/skillOverrides/41162",
          "object_key": "41162",
          "internal_id": "AscendancyAltWitch1Notable2",
          "skill": 41162,
          "name": "Umbral Well",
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
      "record_id": "ce460491d37e7aac:table:26189:official",
      "page_id": "ce460491d37e7aac:page",
      "source": {
        "page_id": "ce460491d37e7aac:page",
        "source_url": "https://poe2db.tw/kr/Umbral_Well",
        "collected_at": "2026-09-17T18:11:35.106645+00:00",
        "sha256": "e44c1741da6a40df20b89d35c380810a252b445cb38af906ca260965c59d0892",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/7",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/ce460491d37e7aac7324.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:50805"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "effect_equivalence": "unconfirmed",
      "version_equivalence": "unconfirmed",
      "override_pairs": [
        {
          "relation_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3/overridePairs/26085:override",
          "kind": "override",
          "owner_pointer": "/classes/1/ascendancies/3",
          "owner_record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/ascendancies/3",
          "pointer": "/classes/1/ascendancies/3/overridePairs/26085",
          "order": 1,
          "original": {
            "reference_value": "26085",
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/nodes/26085",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/26085",
                "area": "nodes"
              }
            ],
            "status": "resolved_reference"
          },
          "replacement": {
            "reference_value": 41162,
            "searched_areas": [
              "nodes",
              "skillOverrides"
            ],
            "candidates": [
              {
                "pointer": "/skillOverrides/41162",
                "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/41162",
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
    "record_id": "ce460491d37e7aac:popup:24036",
    "page_id": "ce460491d37e7aac:page",
    "order": 0,
    "raw": {
      "character_start": 24036,
      "character_end": 25654,
      "html": "<div class=\"newItemPopup ascendancyPassivePopup item-popup--poe2 \"\n>\n    <div class=\"itemHeader singleLine\">\n\n        <div class=\"itemName typeLine\">\n            <span class=\"lc\">그늘진 우물</span>\n        </div>\n    </div>\n    <div class=\"content\">\n        <div class=\"Stats\">\n            <div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/95e90e28374cfca8ddc1357d429cac55b00b5dcd2fe3d07cc6b9417af93e21a8\" href=\"/kr/Abyssal_Lich\">심연의 리치</a></span></div><div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div><div class=\"separator\"></div><div class=\"implicitMod\">플레이어가 해골 <a data-keyword=\"Minion\" href=\"Minions\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/7b3b5e4720f6309d925ec72e11f25d927a46c401e702f8c966842e7ec9c5ff73\">소환수</a>를 생성하려 하면, 생성되어야 하는 <a data-keyword=\"Minion\" href=\"Minions\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/7b3b5e4720f6309d925ec72e11f25d927a46c401e702f8c966842e7ec9c5ff73\">소환수</a>의 수에 따라 <a data-keyword=\"LichSkeletalBuff\" href=\"Umbral_Souls\" class=\"KeywordPopups\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_KeywordPopups_hover/b280d0ed666b22f410ede2c86c87a8d7d5802de40ceb5954f6f6c6f4df181a0f\">그늘진 영혼</a>을 대신 획득</div>\n        </div>\n\n\n\n        <div>\n            Umbral Well\n        </div>\n    </div>\n</div>",
      "text": "\n    \n\n        \n            그늘진 우물\n        \n    \n    \n        \n            전직: 심연의 리치캐릭터: 위치플레이어가 해골 소환수를 생성하려 하면, 생성되어야 하는 소환수의 수에 따라 그늘진 영혼을 대신 획득\n        \n\n\n\n        \n            Umbral Well\n        \n    \n",
      "tag": "div",
      "attrs": {
        "class": "newItemPopup ascendancyPassivePopup item-popup--poe2 "
      }
    },
    "popup_type": "ascendancyPassivePopup",
    "popup_id": null,
    "role": "main_ascendancy_popup",
    "expression_ids": [
      "ce460491d37e7aac:table:26189"
    ],
    "names": [
      {
        "character_start": 24154,
        "character_end": 24243,
        "html": "<div class=\"itemName typeLine\">\n            <span class=\"lc\">그늘진 우물</span>\n        </div>",
        "text": "\n            그늘진 우물\n        ",
        "tag": "div",
        "attrs": {
          "class": "itemName typeLine"
        }
      }
    ],
    "properties": [
      {
        "character_start": 24321,
        "character_end": 24575,
        "html": "<div class=\"property\">전직: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/95e90e28374cfca8ddc1357d429cac55b00b5dcd2fe3d07cc6b9417af93e21a8\" href=\"/kr/Abyssal_Lich\">심연의 리치</a></span></div>",
        "text": "전직: 심연의 리치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 24375,
            "character_end": 24562,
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
        "character_start": 24575,
        "character_end": 24819,
        "html": "<div class=\"property\">캐릭터: <span class='colourDefault'><a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Characters_hover/897486aaab3750cbf1f0831a2d1aa9e792453ae1016cddc7e2d81fb67475b6d7\" href=\"/kr/Witch\">위치</a></span></div>",
        "text": "캐릭터: 위치",
        "tag": "div",
        "attrs": {
          "class": "property"
        },
        "links": [
          {
            "character_start": 24630,
            "character_end": 24806,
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

- 플레이어가 해골 소환수를 생성하려 하면, 생성되어야 하는 소환수의 수에 따라 그늘진 영혼을 대신 획득 · ce460491d37e7aac:effects:24848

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
      "record_id": "ce460491d37e7aac:language_links:16351",
      "page_id": "ce460491d37e7aac:page",
      "order": 0,
      "source": {
        "page_id": "ce460491d37e7aac:page",
        "source_url": "https://poe2db.tw/kr/Umbral_Well",
        "collected_at": "2026-09-17T18:11:35.106645+00:00",
        "sha256": "e44c1741da6a40df20b89d35c380810a252b445cb38af906ca260965c59d0892",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/7",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/ce460491d37e7aac7324.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:50805"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "raw": {
        "character_start": 16351,
        "character_end": 16413,
        "html": "<a class=\"dropdown-item\" href=\"/us/Umbral_Well\">US English</a>",
        "text": "US English",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/us/Umbral_Well"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/us/Umbral_Well",
      "hover_url": null
    },
    {
      "record_id": "ce460491d37e7aac:language_links:16443",
      "page_id": "ce460491d37e7aac:page",
      "order": 1,
      "source": {
        "page_id": "ce460491d37e7aac:page",
        "source_url": "https://poe2db.tw/kr/Umbral_Well",
        "collected_at": "2026-09-17T18:11:35.106645+00:00",
        "sha256": "e44c1741da6a40df20b89d35c380810a252b445cb38af906ca260965c59d0892",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/7",
        "manifest_path": "collections/poe2db_abyssal_supplement/manifest.json",
        "local_path": "collections/poe2db_abyssal_supplement/responses/ce460491d37e7aac7324.1.html",
        "source_row_ids": [
          "7396f8a0c2afc213:abyssal-link:50805"
        ],
        "scope": "representative_extras",
        "normalized_path": "derived/abyssal_supplement/normalized.json"
      },
      "raw": {
        "character_start": 16443,
        "character_end": 16501,
        "html": "<a class=\"dropdown-item\" href=\"/kr/Umbral_Well\">KR 한국어</a>",
        "text": "KR 한국어",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/kr/Umbral_Well"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/kr/Umbral_Well",
      "hover_url": null
    }
  ],
  "english_candidates": [
    {
      "url": "https://poe2db.tw/us/Umbral_Well",
      "source_page_id": "ce460491d37e7aac:page",
      "language_link_id": "ce460491d37e7aac:language_links:16351",
      "status": "not_collected",
      "previous_local_source": null
    }
  ],
  "followups": [
    {
      "kind": "representative_scope",
      "page_id": "ce460491d37e7aac:page",
      "expression_id": "ce460491d37e7aac:table:26189",
      "status": "id_hash_match",
      "reason": "정상 대체 레코드 후보; 적용/버전은 후속 확인, 연결 실패 아님"
    }
  ]
}
```

