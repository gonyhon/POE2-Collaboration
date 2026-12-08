# Modifiers — 저장 자료 기반 조회

저장 자료 기반 조회 · AUDITED_PARTIAL. required_level 의미·수치 단위 해석 미확정. spawn weight는 제작 확률이 아님. 관계 미관측은 적용 불가가 아님. 한국어 대응 미확보: 원문 영어/내부 ID 유지.
정상 조회 결과
전체 결과 1 / 표시 1 / 생략 0
{'mods': 16784, 'bases': 5496, 'relations': 345389, 'related_mods': 3520, 'related_bases': 2068, 'corruption_source_rows': 200, 'corruption_distinct_ids': 127}

## LocalBaseArmourAndEvasionRating1
출처: https://repoe-fork.github.io/poe2/mods.min.json · 수집 2026-09-08T04:55:05.239483+00:00 · version_unconfirmed
원문: raw/repoe/mods.min.json#/LocalBaseArmourAndEvasionRating1
원문 이름: Supple
효과: +(9-16) to [Armour|Armour]
+(6-10) to [Evasion] Rating
generation: prefix · domain: item
required_level (의미 미확정): 1
groups: ['BaseLocalDefences']
내부 stats / 값 범위: [{"id": "local_base_physical_damage_reduction_rating", "max": 16, "min": 9}, {"id": "local_base_evasion_rating", "max": 10, "min": 6}]
가중치 조건과 원문 순서 (확률 아님):
- [0] tag=str_dex_armour / weight=1
- [1] tag=str_dex_int_armour / weight=1
- [2] tag=default / weight=0
기타 조건 원문: {"adds_tags": [], "generation_weights": [], "grants_effects": [], "implicit_tags": ["defences", "armour", "evasion"], "is_essence_only": false, "type": "LocalBaseArmourAndEvasionRating"}
저장 base 관계 241행 / 표시 20 / 생략 221. 전체는 JSON에 보존. source_export_listed
- {"relation_index": 2260, "base_id": "Metadata/Items/Armours/BodyArmours/FourBodyStrDexGamble", "item_class": "Hidden Items", "tag_group": "str_dex_armour,body_armour,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Hidden Items/str_dex_armour,body_armour,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Hidden Items/str_dex_armour,body_armour,default/bases/0"}
- {"relation_index": 3075, "base_id": "Metadata/Items/Armours/Helmets/FourHelmetStrDexGamble", "item_class": "Hidden Items", "tag_group": "str_dex_armour,helmet,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Hidden Items/str_dex_armour,helmet,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Hidden Items/str_dex_armour,helmet,default/bases/0"}
- {"relation_index": 3995, "base_id": "Metadata/Items/Armours/Gloves/FourGlovesStrDexGamble", "item_class": "Hidden Items", "tag_group": "str_dex_armour,gloves,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Hidden Items/str_dex_armour,gloves,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Hidden Items/str_dex_armour,gloves,default/bases/0"}
- {"relation_index": 4888, "base_id": "Metadata/Items/Armours/Boots/FourBootsStrDexGamble", "item_class": "Hidden Items", "tag_group": "str_dex_armour,boots,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Hidden Items/str_dex_armour,boots,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Hidden Items/str_dex_armour,boots,default/bases/0"}
- {"relation_index": 5371, "base_id": "Metadata/Items/Armours/Shields/FourShieldStrDexGamble", "item_class": "Hidden Items", "tag_group": "str_dex_armour,shield,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Hidden Items/str_dex_armour,shield,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Hidden Items/str_dex_armour,shield,default/bases/0"}
- {"relation_index": 29597, "base_id": "Metadata/Items/Armours/Shields/FourShieldStrDex1", "item_class": "Shields", "tag_group": "str_dex_armour,str_dex_shield,ezomyte_basetype,shield,armour,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Shields/str_dex_armour,str_dex_shield,ezomyte_basetype,shield,armour,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Shields/str_dex_armour,str_dex_shield,ezomyte_basetype,shield,armour,default/bases/0"}
- {"relation_index": 29598, "base_id": "Metadata/Items/Armours/Shields/FourShieldStrDex2", "item_class": "Shields", "tag_group": "str_dex_armour,str_dex_shield,ezomyte_basetype,shield,armour,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Shields/str_dex_armour,str_dex_shield,ezomyte_basetype,shield,armour,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Shields/str_dex_armour,str_dex_shield,ezomyte_basetype,shield,armour,default/bases/1"}
- {"relation_index": 29907, "base_id": "Metadata/Items/Armours/Shields/FourShieldStrDex3", "item_class": "Shields", "tag_group": "str_dex_armour,str_dex_shield,maraketh_basetype,shield,armour,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Shields/str_dex_armour,str_dex_shield,maraketh_basetype,shield,armour,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Shields/str_dex_armour,str_dex_shield,maraketh_basetype,shield,armour,default/bases/0"}
- {"relation_index": 29908, "base_id": "Metadata/Items/Armours/Shields/FourShieldStrDex4", "item_class": "Shields", "tag_group": "str_dex_armour,str_dex_shield,maraketh_basetype,shield,armour,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Shields/str_dex_armour,str_dex_shield,maraketh_basetype,shield,armour,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Shields/str_dex_armour,str_dex_shield,maraketh_basetype,shield,armour,default/bases/1"}
- {"relation_index": 30217, "base_id": "Metadata/Items/Armours/Shields/FourShieldStrDex5", "item_class": "Shields", "tag_group": "str_dex_armour,str_dex_shield,vaal_basetype,shield,armour,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Shields/str_dex_armour,str_dex_shield,vaal_basetype,shield,armour,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Shields/str_dex_armour,str_dex_shield,vaal_basetype,shield,armour,default/bases/0"}
- {"relation_index": 30218, "base_id": "Metadata/Items/Armours/Shields/FourShieldStrDex6", "item_class": "Shields", "tag_group": "str_dex_armour,str_dex_shield,vaal_basetype,shield,armour,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Shields/str_dex_armour,str_dex_shield,vaal_basetype,shield,armour,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Shields/str_dex_armour,str_dex_shield,vaal_basetype,shield,armour,default/bases/1"}
- {"relation_index": 31557, "base_id": "Metadata/Items/Armours/Shields/FourShieldStrDex7", "item_class": "Shields", "tag_group": "str_dex_armour,str_dex_shield,shield,armour,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Shields/str_dex_armour,str_dex_shield,shield,armour,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Shields/str_dex_armour,str_dex_shield,shield,armour,default/bases/0"}
- {"relation_index": 31558, "base_id": "Metadata/Items/Armours/Shields/FourShieldStrDex8", "item_class": "Shields", "tag_group": "str_dex_armour,str_dex_shield,shield,armour,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Shields/str_dex_armour,str_dex_shield,shield,armour,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Shields/str_dex_armour,str_dex_shield,shield,armour,default/bases/1"}
- {"relation_index": 31559, "base_id": "Metadata/Items/Armours/Shields/FourShieldStrDex11", "item_class": "Shields", "tag_group": "str_dex_armour,str_dex_shield,shield,armour,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Shields/str_dex_armour,str_dex_shield,shield,armour,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Shields/str_dex_armour,str_dex_shield,shield,armour,default/bases/2"}
- {"relation_index": 31560, "base_id": "Metadata/Items/Armours/Shields/FourShieldStrDex1Cruel", "item_class": "Shields", "tag_group": "str_dex_armour,str_dex_shield,shield,armour,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Shields/str_dex_armour,str_dex_shield,shield,armour,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Shields/str_dex_armour,str_dex_shield,shield,armour,default/bases/3"}
- {"relation_index": 31561, "base_id": "Metadata/Items/Armours/Shields/FourShieldStrDex2Cruel", "item_class": "Shields", "tag_group": "str_dex_armour,str_dex_shield,shield,armour,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Shields/str_dex_armour,str_dex_shield,shield,armour,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Shields/str_dex_armour,str_dex_shield,shield,armour,default/bases/4"}
- {"relation_index": 31562, "base_id": "Metadata/Items/Armours/Shields/FourShieldStrDex3Cruel", "item_class": "Shields", "tag_group": "str_dex_armour,str_dex_shield,shield,armour,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Shields/str_dex_armour,str_dex_shield,shield,armour,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Shields/str_dex_armour,str_dex_shield,shield,armour,default/bases/5"}
- {"relation_index": 31563, "base_id": "Metadata/Items/Armours/Shields/FourShieldStrDex4Cruel", "item_class": "Shields", "tag_group": "str_dex_armour,str_dex_shield,shield,armour,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Shields/str_dex_armour,str_dex_shield,shield,armour,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Shields/str_dex_armour,str_dex_shield,shield,armour,default/bases/6"}
- {"relation_index": 31564, "base_id": "Metadata/Items/Armours/Shields/FourShieldStrDex5Cruel", "item_class": "Shields", "tag_group": "str_dex_armour,str_dex_shield,shield,armour,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Shields/str_dex_armour,str_dex_shield,shield,armour,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Shields/str_dex_armour,str_dex_shield,shield,armour,default/bases/7"}
- {"relation_index": 31565, "base_id": "Metadata/Items/Armours/Shields/FourShieldStrDex6Cruel", "item_class": "Shields", "tag_group": "str_dex_armour,str_dex_shield,shield,armour,default", "generation_type": "prefix", "family": "LocalBaseArmourAndEvasionRating", "required_level": 1, "status": "source_export_listed", "source": "relations", "source_pointer": "/Shields/str_dex_armour,str_dex_shield,shield,armour,default/mods/prefix/LocalBaseArmourAndEvasionRating/LocalBaseArmourAndEvasionRating1", "base_pointer": "/Shields/str_dex_armour,str_dex_shield,shield,armour,default/bases/8"}
### 별도 0.5 Corruptions 출처 행 (중복 ID 유지)
[]

출처별 버전·수집 시각·해시:
{
  "mods": {
    "ok": true,
    "url": "https://repoe-fork.github.io/poe2/mods.min.json",
    "path": "raw/repoe/mods.min.json",
    "bytes": 8704555,
    "sha256": "63c0e720daddeb8bfc679e676333287e79006f914ac76ee43ad0ba6277856e30",
    "fetched_at": "2026-09-08T04:55:05.239483+00:00",
    "version": "version_unconfirmed"
  },
  "bases": {
    "ok": true,
    "url": "https://repoe-fork.github.io/poe2/base_items.min.json",
    "path": "raw/repoe/base_items.min.json",
    "bytes": 3097514,
    "sha256": "c95315f5198e37c162b154c167a4c2c7deed98d751c628e7fd4327286e430a9f",
    "fetched_at": "2026-09-08T04:55:06.386702+00:00",
    "version": "version_unconfirmed"
  },
  "relations": {
    "ok": true,
    "url": "https://repoe-fork.github.io/poe2/mods_by_base.min.json",
    "path": "raw/repoe/mods_by_base.min.json",
    "bytes": 3652143,
    "sha256": "f7b36482847fad7ab3c518b5e641b64422716968aa737ced9c61e0fafe0f374c",
    "fetched_at": "2026-09-08T04:55:05.829142+00:00",
    "version": "version_unconfirmed"
  },
  "classes": {
    "ok": true,
    "url": "https://repoe-fork.github.io/poe2/item_classes.min.json",
    "path": "raw/repoe/item_classes.min.json",
    "bytes": 8763,
    "sha256": "34971a7a2453d2ebcd77f4fd3a7b9251cab17534d8c215742101cb2437fbd380",
    "fetched_at": "2026-09-08T04:55:19.387223+00:00",
    "version": "version_unconfirmed"
  },
  "corruptions": {
    "ok": true,
    "url": "https://raw.githubusercontent.com/spik3erickson/Gemling_Table/main/data/corruptions.json",
    "path": "raw/gemling_table/corruptions.json",
    "bytes": 48779,
    "sha256": "746bc7cfd700ffde66cddc2beecdfe0f7233c22791c125692f5cd87a7eccd313",
    "fetched_at": "2026-09-08T04:55:02.151548+00:00",
    "version": "0.5"
  }
}
연결 오류 진단 (표시 제한 없음):
[]
0.5 원본 설명:
{
  "version": "0.5",
  "source": "repoe-fork/pob-data poe2/ModCorrupted.json",
  "built_at": "2026-06-09T14:07:14",
  "unique_corruptions": null,
  "notes": "Item class membership is derived from weightKey/weightVal pairs in ModCorrupted.json. A tag is considered active when its weight > 0; the 'default' tag is always excluded. Armour sub-type tags (str_armour, dex_armour, etc.) reflect PoB's defence-combo encoding and are separate from the generic 'armour' tag which covers all slot armour pieces. The 'weapon' tag covers all weapon slots; specific weapon-type tags are more granular.  The following 13 mod(s) have no active weight in the source data (all weights are 0 or the weightKey list is empty) and are bucketed under 'Unknown (no active weight)': CorruptionEnergyShieldDelay1, CorruptionGlobalTrapSkillGemsLevel1, CorruptionIncreasedSlowEffect1, CorruptionLifeRegenerationPercent1, CorruptionWeaponSwapSpeed1, SpecialCorruptionAreaOfEffect1, SpecialCorruptionCooldownRecovery1, SpecialCorruptionCurseEffect1, SpecialCorruptionDamageGainedAsChaos1, SpecialCorruptionEnergyGeneration1, SpecialCorruptionPresenceRadius1, SpecialCorruptionSkillEffectDuration1, SpecialCorruptionWarcrySpeed1. These may be disabled/unreleased corruptions or PoB placeholders. Unique-specific transforming corruption outcomes (e.g. alternate unique forms) are NOT encoded in ModCorrupted.json or the Uniques/*.json files in this PoB data export. The Uniques/*.json files store item stat text as raw strings with no corruption-transform field; no unique-specific corruption data is derivable from this source."
}

