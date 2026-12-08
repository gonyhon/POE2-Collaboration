# Gem snapshot comparison

State: AUDITED_PARTIAL. Local inputs only.

Completion means comparison results and unresolved inventory generated, not gem/corpus completeness.

```json
{
  "state": "AUDITED_PARTIAL",
  "completion": "comparison_and_unresolved_inventory_generated",
  "baseline_primary_rows": {
    "skill_gems": 399,
    "spirit_gems": 118,
    "meta_gems": 29,
    "support_gems": 571
  },
  "baseline_primary_total": 1117,
  "baseline_unique_internal_ids": 970,
  "baseline_lineage_subset_rows": 23,
  "live_source_rows": {
    "skill_gems": 427,
    "spirit_gems": 53,
    "support_gems": 557,
    "lineage_supports": 77
  },
  "live_counts": {
    "rows": 1114,
    "variants": 994,
    "lines": 16446,
    "refs": 1187
  },
  "live_slug_buckets_not_entity_count": 964,
  "live_mapping_buckets": {
    "uncertain": 903,
    "unmatched": 28,
    "confirmed": 33
  },
  "baseline_identity_status": {
    "confirmed": 33,
    "uncertain": 908,
    "unmatched": 29
  },
  "field_verdicts": {
    "not_comparable": 17600,
    "equal_in_compared_field": 8,
    "presentation_difference": 4
  },
  "field_matrix": {
    "description": {
      "not_comparable": 1028,
      "equal_in_compared_field": 7,
      "presentation_difference": 1
    },
    "tags": {
      "not_comparable": 1036
    },
    "skill_types": {
      "not_comparable": 1036
    },
    "damage": {
      "not_comparable": 1036
    },
    "cost": {
      "not_comparable": 1036
    },
    "reservation": {
      "not_comparable": 1036
    },
    "required_level": {
      "not_comparable": 1036
    },
    "attribute_requirements": {
      "not_comparable": 1036
    },
    "cast_speed": {
      "not_comparable": 1036
    },
    "attack_speed": {
      "not_comparable": 1036
    },
    "cooldown": {
      "not_comparable": 1036
    },
    "duration": {
      "not_comparable": 1036
    },
    "quality_general": {
      "not_comparable": 1036
    },
    "quality_gemling": {
      "not_comparable": 1035,
      "equal_in_compared_field": 1
    },
    "internal_stats": {
      "not_comparable": 1036
    },
    "compatibility": {
      "not_comparable": 1036
    },
    "explicit_effects": {
      "not_comparable": 1033,
      "presentation_difference": 3
    }
  },
  "confirmed_field_verdicts": {
    "not_comparable": 606,
    "presentation_difference": 4,
    "equal_in_compared_field": 2
  },
  "auxiliary_rows": {
    "skill_dps": 395,
    "support_dps": 538,
    "gemling_quality": 260,
    "poe2db_supportedby": 395,
    "support_compatibility": 966,
    "support_compatibility_pob": 933,
    "weapon_skills": 394
  },
  "compatibility_pairs": {
    "support_compatibility": 60393,
    "support_compatibility_pob": 62517
  },
  "supportedby_pairs": 59656,
  "different_popup_variants_pending": 16,
  "meta_trigger_live_rows": [
    "skill_gems:4",
    "skill_gems:9",
    "skill_gems:21",
    "skill_gems:26",
    "skill_gems:27",
    "skill_gems:33",
    "skill_gems:50",
    "skill_gems:53",
    "skill_gems:66",
    "skill_gems:67",
    "skill_gems:68",
    "skill_gems:88",
    "skill_gems:89",
    "skill_gems:90",
    "skill_gems:124",
    "skill_gems:126",
    "skill_gems:127",
    "skill_gems:128",
    "skill_gems:169",
    "skill_gems:171",
    "skill_gems:192",
    "skill_gems:193",
    "skill_gems:196",
    "skill_gems:199",
    "skill_gems:200",
    "skill_gems:201",
    "skill_gems:213",
    "skill_gems:214",
    "skill_gems:228",
    "skill_gems:238",
    "skill_gems:239",
    "skill_gems:240",
    "skill_gems:241",
    "skill_gems:242",
    "skill_gems:244",
    "skill_gems:251",
    "skill_gems:252",
    "skill_gems:253",
    "skill_gems:256",
    "skill_gems:260",
    "skill_gems:261",
    "skill_gems:268",
    "skill_gems:270",
    "skill_gems:273",
    "skill_gems:300",
    "skill_gems:302",
    "skill_gems:305",
    "skill_gems:316",
    "skill_gems:320",
    "skill_gems:322",
    "skill_gems:331",
    "skill_gems:333",
    "skill_gems:334",
    "skill_gems:335",
    "skill_gems:338",
    "skill_gems:360",
    "skill_gems:381",
    "skill_gems:384",
    "skill_gems:391",
    "skill_gems:393",
    "skill_gems:398",
    "skill_gems:408",
    "skill_gems:409",
    "skill_gems:418",
    "skill_gems:419",
    "skill_gems:421",
    "skill_gems:424",
    "skill_gems:425",
    "spirit_gems:2",
    "spirit_gems:10",
    "spirit_gems:13",
    "spirit_gems:14",
    "spirit_gems:24",
    "spirit_gems:26",
    "spirit_gems:29",
    "spirit_gems:30",
    "spirit_gems:41",
    "spirit_gems:43",
    "spirit_gems:47",
    "spirit_gems:50",
    "spirit_gems:51",
    "support_gems:6",
    "support_gems:11",
    "support_gems:27",
    "support_gems:28",
    "support_gems:47",
    "support_gems:59",
    "support_gems:65",
    "support_gems:82",
    "support_gems:88",
    "support_gems:100",
    "support_gems:101",
    "support_gems:105",
    "support_gems:114",
    "support_gems:138",
    "support_gems:154",
    "support_gems:165",
    "support_gems:168",
    "support_gems:199",
    "support_gems:201",
    "support_gems:258",
    "support_gems:270",
    "support_gems:275",
    "support_gems:290",
    "support_gems:331",
    "support_gems:350",
    "support_gems:355",
    "support_gems:358",
    "support_gems:361",
    "support_gems:374",
    "support_gems:384",
    "support_gems:388",
    "support_gems:393",
    "support_gems:413",
    "support_gems:423",
    "support_gems:426",
    "support_gems:427",
    "support_gems:435",
    "support_gems:437",
    "support_gems:457",
    "support_gems:459",
    "support_gems:462",
    "support_gems:469",
    "support_gems:482",
    "support_gems:483",
    "support_gems:497",
    "support_gems:504",
    "support_gems:508",
    "support_gems:516",
    "support_gems:521",
    "support_gems:533",
    "support_gems:535",
    "support_gems:539",
    "support_gems:543",
    "support_gems:551",
    "lineage_supports:6",
    "lineage_supports:9",
    "lineage_supports:11",
    "lineage_supports:17",
    "lineage_supports:20",
    "lineage_supports:36",
    "lineage_supports:47",
    "lineage_supports:49",
    "lineage_supports:50",
    "lineage_supports:57",
    "lineage_supports:71",
    "lineage_supports:74"
  ],
  "numeric_semantic_comparisons": 0,
  "limits": [
    "No live shared internal IDs; names and slugs only generate candidates.",
    "No damage/cost/unit/level semantic equality or patch-change claim.",
    "English popups are evidence variants, never additional gem entities.",
    "Meta/Trigger checked through baseline meta list and live tags, no separate live meta index.",
    "Only text description, explicit wording and separately scoped quality text equality are attempted."
  ]
}
```

See results.json for source values, JSON pointers, versions, mappings and conditional field judgments; followups.json references every unsupported comparison by comparison_id. Source rows, internal IDs, slug buckets and tooltip variants are different counting units.

Confirmed means explicit baseline URL + exact tooltip name + unique Korean popup + unique baseline ID + Support/Lineage scope, at page level only. One-to-many variants remain unresolved. No live internal-ID bridge exists for ordinary catalog rows. No numerical semantics are inferred from translated or level-range text.
