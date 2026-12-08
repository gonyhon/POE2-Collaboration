# Jewels 저장 하위 자료 · baseline 0.5

저장 baseline 0.5 하위 자료입니다. cluster 및 timeless의 현재 PoE2 적용 여부는 미확정입니다. 이름·ID 문자열은 다른 snapshot의 효과·버전 동일성을 인증하지 않습니다. 빈 값은 효과 없음이 아니며 timeless node_count는 노드 원문 확보 수가 아닙니다.

상태: found · 전체 1 / 표시 1 / 생략 0

## 출처

```json

{
  "ok": true,
  "url": "https://raw.githubusercontent.com/spik3erickson/Gemling_Table/main/data/jewels.json",
  "path": "raw/gemling_table/jewels.json",
  "bytes": 103636,
  "sha256": "5652c00e68d9f7003e3e115fe56f5aa0acd250d1754028b29360baf1cec2d259",
  "fetched_at": "2026-09-08T04:55:01.849505+00:00",
  "declared_source": "repoe-fork/pob-data PoB export",
  "version_status": "baseline_0.5",
  "version_certification": "unconfirmed"
}

```

## jewels:0.5:/timeless

분류: timeless

원문 및 검색 근거 (중첩 값·빈 값·배열 순서 그대로):

```json

{
  "record_id": "jewels:0.5:/timeless",
  "pointer": "/timeless",
  "category": "timeless",
  "raw_value": {
    "description": "Timeless jewels convert nearby passives based on legion type and seed.",
    "source_files": [
      "legion_passives",
      "legion_trade_ids",
      "nodes_index"
    ],
    "node_count": 231
  },
  "match_evidence": [
    {
      "pointer": "/timeless",
      "original": "jewels:0.5:/timeless",
      "mode": "casefold_substring"
    },
    {
      "pointer": "/timeless",
      "original": "/timeless",
      "mode": "casefold_substring"
    },
    {
      "pointer": "/timeless/description",
      "original": "Timeless jewels convert nearby passives based on legion type and seed.",
      "mode": "casefold_substring"
    }
  ]
}

```

