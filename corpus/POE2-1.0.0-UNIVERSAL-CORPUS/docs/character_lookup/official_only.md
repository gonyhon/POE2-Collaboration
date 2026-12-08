# Character System 저장 자료 조회



AUDITED_PARTIAL. 공식 commit_labeled_0.5.5와 PoE2DB version_unconfirmed를 분리합니다. 식별 문자열 일치는 효과·버전 동일성 및 인게임 검증이 아닙니다. override를 적용하지 않았습니다. baseline 0.5는 이번 조회에 포함하지 않습니다.



정상 연결된 검색 결과

전체 1 · 표시 1 · 생략 0



## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/58058

검색 일치 근거:

```json
[
  {
    "space": "nodes",
    "field": "record_id",
    "value": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/58058",
    "match": "substring",
    "matched_owner": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/58058"
  },
  {
    "space": "nodes",
    "field": "pointer",
    "value": "/nodes/58058",
    "match": "exact",
    "matched_owner": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/58058"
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

이름: Bow Mastery (null은 원문 null, 빈 문자열·필드 부재와 구분)

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/58058",
    "pointer": "/nodes/58058",
    "source_key": "58058",
    "raw": {
      "id": "oracle_bow_mastery1",
      "skill": 58058,
      "name": "Bow Mastery",
      "icon": "Art/2DArt/SkillIcons/passives/MasteryGroupBow.png",
      "isMastery": true,
      "activeEffectImage": "Art/2DArt/UIImages/InGame/PassiveMastery/MasteryBackgroundGraphic/MasteryBowPattern.png",
      "unlockConstraint": {
        "nodes": [
          5571
        ],
        "ascendancy": "Druid1"
      },
      "stats": [],
      "group": 86,
      "orbit": 0,
      "orbitIndex": 0,
      "x": -12135.7,
      "y": -1230.15,
      "out": [],
      "in": [
        "17894"
      ],
      "edges": [
        214
      ]
    },
    "identifiers": {
      "skill": 58058,
      "id": "oracle_bow_mastery1",
      "name": "Bow Mastery"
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

한국어 상세: not_observed_for_official_record (기능 부재나 값 0을 뜻하지 않음)

