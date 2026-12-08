# Character System 저장 자료 조회



AUDITED_PARTIAL. 공식 commit_labeled_0.5.5와 PoE2DB version_unconfirmed를 분리합니다. 식별 문자열 일치는 효과·버전 동일성 및 인게임 검증이 아닙니다. override를 적용하지 않았습니다. baseline 0.5는 이번 조회에 포함하지 않습니다.



정상 결과와 연결 검증 실패

전체 1 · 표시 1 · 생략 0



## 연결 오류(표시 제한과 무관)

```json
[
  {
    "record_id": "1d53c9402972e0b5:page",
    "status": "link_validation_failed",
    "reason": "공식 식별 공간/객체 key 근거 오류",
    "search_expression_ids": [
      "1d53c9402972e0b5:table:25291"
    ]
  }
]
```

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

한국어 상세: link_validation_failed (기능 부재나 값 0을 뜻하지 않음)

