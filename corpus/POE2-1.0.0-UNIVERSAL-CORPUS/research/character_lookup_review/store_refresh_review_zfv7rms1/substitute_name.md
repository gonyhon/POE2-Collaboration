# Character System 저장 자료 조회



AUDITED_PARTIAL. 공식 commit_labeled_0.5.5와 PoE2DB version_unconfirmed를 분리합니다. 식별 문자열 일치는 효과·버전 동일성 및 인게임 검증이 아닙니다. override를 적용하지 않았습니다. baseline 0.5는 이번 조회에 포함하지 않습니다.



정상 결과와 연결 검증 실패

전체 1 · 표시 1 · 생략 0



## 연결 오류(표시 제한과 무관)

```json
[
  {
    "record_id": "38389652e0982ab5:page",
    "status": "link_validation_failed",
    "reason": "원본 HTML 기준 효과 완전성/참조 검증 실패",
    "effect_integrity": [
      {
        "kind": "effect_identity_or_ownership_mismatch",
        "area": "effects",
        "expected": {
          "record_id": "38389652e0982ab5:effects:24878",
          "character_start": 24878,
          "character_end": 24927,
          "kinds": [
            "implicitMod"
          ],
          "popup_record_id": "38389652e0982ab5:popup:24069",
          "context": "main_ascendancy_popup",
          "expression_ids": [
            "38389652e0982ab5:table:25561"
          ],
          "order": 0
        },
        "observed": {
          "record_id": "38389652e0982ab5:effects:24878",
          "character_start": 24838,
          "character_end": 25346,
          "kinds": [
            "implicitMod"
          ],
          "popup_record_id": "8e69504e88185c49:popup:24029",
          "context": "main_ascendancy_popup",
          "expression_ids": [
            "8e69504e88185c49:table:25976"
          ],
          "order": 0
        }
      },
      {
        "kind": "popup_effect_reference_mismatch",
        "area": "effects",
        "popup_record_id": "38389652e0982ab5:popup:24069",
        "expected": [
          "38389652e0982ab5:effects:24878"
        ],
        "actual": []
      },
      {
        "kind": "popup_effect_reference_mismatch",
        "area": "effects",
        "popup_record_id": "8e69504e88185c49:popup:24029",
        "expected": [],
        "actual": [
          "38389652e0982ab5:effects:24878"
        ]
      }
    ]
  }
]
```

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

이름: Colossal Capacity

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

한국어 상세: link_validation_failed (기능 부재나 값 0을 뜻하지 않음)

