# Character System 저장 자료 조회



AUDITED_PARTIAL. 공식 commit_labeled_0.5.5와 PoE2DB version_unconfirmed를 분리합니다. 식별 문자열 일치는 효과·버전 동일성 및 인게임 검증이 아닙니다. override를 적용하지 않았습니다. baseline 0.5는 이번 조회에 포함하지 않습니다.



정상 연결된 검색 결과

전체 36 · 표시 2 · 생략 34



공식 패시브 검색·필터:

```json
{
  "search_mode": "stats",
  "scope": "override",
  "flags": [],
  "notice": "stats는 공식 표시 문구이며 한국어 효과 대응 확정이 아닙니다."
}
```

## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/10903

검색 일치 근거:

```json
[
  {
    "space": "skillOverrides",
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/10903",
    "pointer": "/skillOverrides/10903/stats/0",
    "field": "stats",
    "array_index": 0,
    "value": "10% increased [Chaos] Damage",
    "match": "substring",
    "normalization": "query.strip + Unicode casefold; 원문은 유지",
    "matched_owner": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/10903"
  }
]
```

확인된 소속 근거:

```json
{
  "classes": [
    "/classes/1"
  ],
  "ascendancies": [],
  "evidence": [
    {
      "type": "override_owner",
      "owner": "/classes/1",
      "class_pointer": "/classes/1",
      "ascendancy_id": null,
      "pair_pointer": "/classes/1/overridePairs/55909",
      "side": "replacement"
    }
  ]
}
```

원문 종류·조회 분류·stats 상태:

```json
{
  "scope": "override",
  "scope_basis": "/skillOverrides/10903",
  "flags": {
    "isNotable": {
      "state": "absent"
    },
    "isKeystone": {
      "state": "absent"
    },
    "isJewelSocket": {
      "state": "absent"
    }
  },
  "ascendancy": {
    "state": "absent",
    "declaration": "not_present",
    "declaration_pointers": []
  },
  "stats": {
    "state": "string_array",
    "value": [
      "10% increased [Chaos] Damage"
    ]
  },
  "notice": "원문 구조 분류이며 게임 배분 가능성·override 적용 결과가 아닙니다."
}
```

### 공식 원문

이름: Chaos Damage

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/10903",
    "pointer": "/skillOverrides/10903",
    "source_key": "10903",
    "raw": {
      "id": "witch_start3",
      "skill": 10903,
      "name": "Chaos Damage",
      "icon": "Art/2DArt/SkillIcons/passives/ChaosDamagenode.png",
      "stats": [
        "10% increased [Chaos] Damage"
      ]
    },
    "identifiers": {
      "skill": 10903,
      "id": "witch_start3",
      "name": "Chaos Damage"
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
        "relation_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/overridePairs/55909:override",
        "kind": "override",
        "owner_pointer": "/classes/1",
        "owner_record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1",
        "pointer": "/classes/1/overridePairs/55909",
        "order": 22,
        "original": {
          "reference_value": "55909",
          "searched_areas": [
            "nodes",
            "skillOverrides"
          ],
          "candidates": [
            {
              "pointer": "/nodes/55909",
              "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/55909",
              "area": "nodes"
            }
          ],
          "status": "resolved_reference"
        },
        "replacement": {
          "reference_value": 10903,
          "searched_areas": [
            "nodes",
            "skillOverrides"
          ],
          "candidates": [
            {
              "pointer": "/skillOverrides/10903",
              "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/10903",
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

한국어 상세: not_observed_for_official_record (기능 부재나 값 0을 뜻하지 않음)

## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/10941

검색 일치 근거:

```json
[
  {
    "space": "skillOverrides",
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/10941",
    "pointer": "/skillOverrides/10941/stats/0",
    "field": "stats",
    "array_index": 0,
    "value": "20% increased [Chaos] Damage",
    "match": "substring",
    "normalization": "query.strip + Unicode casefold; 원문은 유지",
    "matched_owner": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/10941"
  }
]
```

확인된 소속 근거:

```json
{
  "classes": [
    "/classes/1"
  ],
  "ascendancies": [],
  "evidence": [
    {
      "type": "override_owner",
      "owner": "/classes/1",
      "class_pointer": "/classes/1",
      "ascendancy_id": null,
      "pair_pointer": "/classes/1/overridePairs/64046",
      "side": "replacement"
    }
  ]
}
```

원문 종류·조회 분류·stats 상태:

```json
{
  "scope": "override",
  "scope_basis": "/skillOverrides/10941",
  "flags": {
    "isNotable": {
      "state": "present",
      "value": true
    },
    "isKeystone": {
      "state": "absent"
    },
    "isJewelSocket": {
      "state": "absent"
    }
  },
  "ascendancy": {
    "state": "absent",
    "declaration": "not_present",
    "declaration_pointers": []
  },
  "stats": {
    "state": "string_array",
    "value": [
      "20% increased [Chaos] Damage",
      "18% increased Skill Effect Duration"
    ]
  },
  "notice": "원문 구조 분류이며 게임 배분 가능성·override 적용 결과가 아닙니다."
}
```

### 공식 원문

이름: Entropy

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/10941",
    "pointer": "/skillOverrides/10941",
    "source_key": "10941",
    "raw": {
      "id": "chaos_witch4",
      "skill": 10941,
      "name": "Entropy",
      "icon": "Art/2DArt/SkillIcons/passives/ChaosDamagenode.png",
      "isNotable": true,
      "stats": [
        "20% increased [Chaos] Damage",
        "18% increased Skill Effect Duration"
      ]
    },
    "identifiers": {
      "skill": 10941,
      "id": "chaos_witch4",
      "name": "Entropy"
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
        "relation_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1/overridePairs/64046:override",
        "kind": "override",
        "owner_pointer": "/classes/1",
        "owner_record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/1",
        "pointer": "/classes/1/overridePairs/64046",
        "order": 12,
        "original": {
          "reference_value": "64046",
          "searched_areas": [
            "nodes",
            "skillOverrides"
          ],
          "candidates": [
            {
              "pointer": "/nodes/64046",
              "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/64046",
              "area": "nodes"
            }
          ],
          "status": "resolved_reference"
        },
        "replacement": {
          "reference_value": 10941,
          "searched_areas": [
            "nodes",
            "skillOverrides"
          ],
          "candidates": [
            {
              "pointer": "/skillOverrides/10941",
              "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/skillOverrides/10941",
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

한국어 상세: not_observed_for_official_record (기능 부재나 값 0을 뜻하지 않음)

