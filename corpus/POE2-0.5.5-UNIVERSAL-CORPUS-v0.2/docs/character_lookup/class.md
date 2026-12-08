# Character System 저장 자료 조회



AUDITED_PARTIAL. 공식 commit_labeled_0.5.5와 PoE2DB version_unconfirmed를 분리합니다. 식별 문자열 일치는 효과·버전 동일성 및 인게임 검증이 아닙니다. override를 적용하지 않았습니다. baseline 0.5는 이번 조회에 포함하지 않습니다.



정상 연결된 검색 결과

전체 1 · 표시 1 · 생략 0



## bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/6

검색 일치 근거:

```json
[
  {
    "space": "classes",
    "field": "name",
    "value": "Warrior",
    "match": "exact",
    "matched_owner": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/6"
  }
]
```

확인된 소속 근거:

```json
{
  "classes": [
    "/classes/6"
  ],
  "ascendancies": [],
  "evidence": [
    {
      "type": "class_record",
      "pointer": "/classes/6"
    }
  ]
}
```

### 공식 원문

이름: Warrior (null은 원문 null, 빈 문자열·필드 부재와 구분)

```json
{
  "record": {
    "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/6",
    "pointer": "/classes/6",
    "source_key": 6,
    "raw": {
      "name": "Warrior",
      "base_str": 15,
      "base_dex": 7,
      "base_int": 7,
      "image": "Art/2DArt/BaseClassIllustrations/WarriorBaseIllustration.png",
      "image_offset_x": 350,
      "image_offset_y": -574,
      "overridePairs": [],
      "ascendancies": [
        {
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
        {
          "id": "Warrior2",
          "name": "Warbringer",
          "image": "Art/2DArt/BaseClassIllustrations/WarbringerAscendancy.png",
          "offsetX": 1153.55,
          "offsetY": -666,
          "flavourText": "Your home has been threatened. A good man must be roused to war.",
          "flavourTextColour": "ddc1a3",
          "flavourTextSize": 135,
          "flavourTextRect": {
            "x": 0,
            "y": -600,
            "width": 1000,
            "height": 500
          },
          "overridePairs": []
        },
        {
          "id": "Warrior3",
          "name": "Smith of Kitava",
          "image": "Art/2DArt/BaseClassIllustrations/SmithOfKitavaAscendancy.png",
          "offsetX": 1153.55,
          "offsetY": -666,
          "flavourText": "You hunger for power, and by force of arms, you will take it.",
          "flavourTextColour": "78b3ad",
          "flavourTextSize": 135,
          "flavourTextRect": {
            "x": 150,
            "y": -550,
            "width": 700,
            "height": 500
          },
          "overridePairs": []
        }
      ]
    },
    "identifiers": {
      "name": "Warrior"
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
  "nested_ascendancies": [
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/6/ascendancies/0",
      "pointer": "/classes/6/ascendancies/0",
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
      }
    },
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/6/ascendancies/1",
      "pointer": "/classes/6/ascendancies/1",
      "raw": {
        "id": "Warrior2",
        "name": "Warbringer",
        "image": "Art/2DArt/BaseClassIllustrations/WarbringerAscendancy.png",
        "offsetX": 1153.55,
        "offsetY": -666,
        "flavourText": "Your home has been threatened. A good man must be roused to war.",
        "flavourTextColour": "ddc1a3",
        "flavourTextSize": 135,
        "flavourTextRect": {
          "x": 0,
          "y": -600,
          "width": 1000,
          "height": 500
        },
        "overridePairs": []
      }
    },
    {
      "record_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/classes/6/ascendancies/2",
      "pointer": "/classes/6/ascendancies/2",
      "raw": {
        "id": "Warrior3",
        "name": "Smith of Kitava",
        "image": "Art/2DArt/BaseClassIllustrations/SmithOfKitavaAscendancy.png",
        "offsetX": 1153.55,
        "offsetY": -666,
        "flavourText": "You hunger for power, and by force of arms, you will take it.",
        "flavourTextColour": "78b3ad",
        "flavourTextSize": 135,
        "flavourTextRect": {
          "x": 150,
          "y": -550,
          "width": 700,
          "height": 500
        },
        "overridePairs": []
      }
    }
  ],
  "members": [],
  "owned_override_pairs": [],
  "referencing_override_pairs": [],
  "exceptions": []
}
```

한국어 상세: not_observed_for_official_record (기능 부재나 값 0을 뜻하지 않음)

