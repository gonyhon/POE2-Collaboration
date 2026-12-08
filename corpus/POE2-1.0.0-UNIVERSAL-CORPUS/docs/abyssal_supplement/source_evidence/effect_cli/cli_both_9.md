# Character System 저장 자료 조회



AUDITED_PARTIAL. 공식 commit_labeled_0.5.5와 PoE2DB version_unconfirmed를 분리합니다. 식별 문자열 일치는 효과·버전 동일성 및 인게임 검증이 아닙니다. override를 적용하지 않았습니다. baseline 0.5는 이번 조회에 포함하지 않습니다.



정상 결과와 연결 검증 실패

전체 5271 · 표시 1 · 생략 5270



## 연결 오류(표시 제한과 무관)

```json
[
  {
    "record_id": "38389652e0982ab5:page",
    "status": "link_validation_failed",
    "reason": "원본 HTML 기준 효과 완전성/참조 검증 실패",
    "effect_integrity": [
      {
        "kind": "missing_effect",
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
        }
      },
      {
        "kind": "page_effect_reference_mismatch",
        "area": "effects",
        "expected": [
          "38389652e0982ab5:effects:24878"
        ],
        "references": [],
        "actual": []
      },
      {
        "kind": "popup_effect_reference_mismatch",
        "area": "effects",
        "popup_record_id": "38389652e0982ab5:popup:24069",
        "expected": [
          "38389652e0982ab5:effects:24878"
        ],
        "actual": []
      }
    ]
  }
]
```

## 0e0c2c1f5957ab3e:page

검색 일치 근거:

```json
[
  {
    "space": "scope",
    "field": "all",
    "value": "*",
    "match": "all",
    "matched_owner": "0e0c2c1f5957ab3e:page"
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

### PoE2DB 한국어 상세

```json
{
  "page_id": "0e0c2c1f5957ab3e:page",
  "source": {
    "request_url": "https://poe2db.tw/kr/Abyssal_Lich",
    "status": "structure_unconfirmed",
    "version_status": "version_unconfirmed",
    "source_row_ids": [],
    "role": "representative_override",
    "discovery_links": [
      {
        "local_path": "research/character_source_probe/sources/0b541d90a475dbc2d130.bin",
        "source_url": "https://poe2db.tw/kr/Ascendancy_class",
        "link": {
          "character_start": 34305,
          "character_end": 34630,
          "html": "<a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/95e90e28374cfca8ddc1357d429cac55b00b5dcd2fe3d07cc6b9417af93e21a8\" href=\"/kr/Abyssal_Lich\"><img loading=\"lazy\" src=\"https://cdn.poe2db.tw/image/Art/2DArt/UIImages/Common/IconIntFour_Witch3b.webp\" alt=\"IconIntFourWitch3b\" height=\"64\" /></a>",
          "text": "",
          "attrs": {
            "class": "Witch",
            "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/95e90e28374cfca8ddc1357d429cac55b00b5dcd2fe3d07cc6b9417af93e21a8",
            "href": "/kr/Abyssal_Lich"
          },
          "url": "https://poe2db.tw/kr/Abyssal_Lich"
        }
      },
      {
        "local_path": "research/character_source_probe/sources/0b541d90a475dbc2d130.bin",
        "source_url": "https://poe2db.tw/kr/Ascendancy_class",
        "link": {
          "character_start": 34642,
          "character_end": 34829,
          "html": "<a class=\"Witch\" data-hover=\"https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/95e90e28374cfca8ddc1357d429cac55b00b5dcd2fe3d07cc6b9417af93e21a8\" href=\"/kr/Abyssal_Lich\">심연의 리치</a>",
          "text": "심연의 리치",
          "attrs": {
            "class": "Witch",
            "data-hover": "https://cdn.poe2db.tw/cache2/kr/Poe_Data_Ascendancy_hover/95e90e28374cfca8ddc1357d429cac55b00b5dcd2fe3d07cc6b9417af93e21a8",
            "href": "/kr/Abyssal_Lich"
          },
          "url": "https://poe2db.tw/kr/Abyssal_Lich"
        }
      }
    ],
    "attempts": [
      {
        "collected_at": "2026-09-17T15:35:48.732916+00:00",
        "http_status": 200,
        "final_url": "https://poe2db.tw/kr/Abyssal_Lich",
        "bytes": 85781,
        "sha256": "7396f8a0c2afc2134f190cdedd85aa08ab2dd8b9fa4b9503d134a92a2983f2eb",
        "path": "responses/0e0c2c1f5957ab3e09be.1.html"
      }
    ],
    "final_url": "https://poe2db.tw/kr/Abyssal_Lich",
    "collected_at": "2026-09-17T15:35:48.732916+00:00",
    "http_status": 200,
    "content_type": "text/html; charset=utf-8",
    "bytes": 85781,
    "sha256": "7396f8a0c2afc2134f190cdedd85aa08ab2dd8b9fa4b9503d134a92a2983f2eb",
    "path": "html/0e0c2c1f5957ab3e09be.html",
    "structure_status": "structure_unconfirmed"
  },
  "structure_status": "structure_unconfirmed",
  "identifier_status": "identifier_table_absent",
  "official_links": []
}
```

본 전직 팝업:

```json
[]
```

본 전직 효과:

추가 팝업: 전체 1 · 표시 0 · 생략 1

```json
{
  "total": 1,
  "shown": 0,
  "omitted": 1,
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

페이지 맥락: 전체 25 · 표시 0 · 생략 25

```json
{
  "total": 25,
  "shown": 0,
  "omitted": 25,
  "items": [],
  "full_source": "C:\\Users\\gonyh\\Desktop\\POE2-UNIVERSAL-CORPUS\\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2\\derived\\ascendancy_details\\normalized.json"
}
```

언어·후속 확인:

```json
{
  "language_links": [
    {
      "record_id": "0e0c2c1f5957ab3e:language_links:16123",
      "page_id": "0e0c2c1f5957ab3e:page",
      "order": 0,
      "source": {
        "page_id": "0e0c2c1f5957ab3e:page",
        "source_url": "https://poe2db.tw/kr/Abyssal_Lich",
        "collected_at": "2026-09-17T15:35:48.732916+00:00",
        "sha256": "7396f8a0c2afc2134f190cdedd85aa08ab2dd8b9fa4b9503d134a92a2983f2eb",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/210",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/0e0c2c1f5957ab3e09be.html",
        "source_row_ids": [],
        "scope": "representative_extras"
      },
      "raw": {
        "character_start": 16123,
        "character_end": 16186,
        "html": "<a class=\"dropdown-item\" href=\"/us/Abyssal_Lich\">US English</a>",
        "text": "US English",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/us/Abyssal_Lich"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/us/Abyssal_Lich",
      "hover_url": null
    },
    {
      "record_id": "0e0c2c1f5957ab3e:language_links:16216",
      "page_id": "0e0c2c1f5957ab3e:page",
      "order": 1,
      "source": {
        "page_id": "0e0c2c1f5957ab3e:page",
        "source_url": "https://poe2db.tw/kr/Abyssal_Lich",
        "collected_at": "2026-09-17T15:35:48.732916+00:00",
        "sha256": "7396f8a0c2afc2134f190cdedd85aa08ab2dd8b9fa4b9503d134a92a2983f2eb",
        "version_status": "version_unconfirmed",
        "manifest_pointer": "/210",
        "manifest_path": "collections/poe2db_ascendancy_details/manifest.json",
        "local_path": "collections/poe2db_ascendancy_details/html/0e0c2c1f5957ab3e09be.html",
        "source_row_ids": [],
        "scope": "representative_extras"
      },
      "raw": {
        "character_start": 16216,
        "character_end": 16275,
        "html": "<a class=\"dropdown-item\" href=\"/kr/Abyssal_Lich\">KR 한국어</a>",
        "text": "KR 한국어",
        "tag": "a",
        "attrs": {
          "class": "dropdown-item",
          "href": "/kr/Abyssal_Lich"
        }
      },
      "popup_record_id": null,
      "expression_ids": [],
      "context": "page_context",
      "url": "https://poe2db.tw/kr/Abyssal_Lich",
      "hover_url": null
    }
  ],
  "english_candidates": [
    {
      "url": "https://poe2db.tw/us/Abyssal_Lich",
      "source_page_id": "0e0c2c1f5957ab3e:page",
      "language_link_id": "0e0c2c1f5957ab3e:language_links:16123",
      "status": "not_collected",
      "previous_local_source": null
    }
  ],
  "followups": [
    {
      "kind": "structure_unconfirmed",
      "page_id": "0e0c2c1f5957ab3e:page",
      "status": "identifier_table_absent",
      "reason": "클래스 맥락; 패시브 상세로 승격하지 않음"
    }
  ]
}
```

