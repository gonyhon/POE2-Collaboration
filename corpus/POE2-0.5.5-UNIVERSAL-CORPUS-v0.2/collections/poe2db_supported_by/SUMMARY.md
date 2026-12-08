# PoE2DB Supported By collection

Status: AUDITED_PARTIAL. Version: version_unconfirmed.

```json
{
  "pages": 407,
  "page_statuses": {
    "success": 407
  },
  "identity_variants": 427,
  "list_containers": 426,
  "relations": 65350,
  "raw_list_entries": 65350,
  "removed_duplicate_anchors": 65350,
  "variant_linkage_unresolved": 1,
  "corpus_link_unconfirmed": 65350,
  "support_urls": 551,
  "checks": {
    "all_candidates_accounted": true,
    "unique_relation_ids": true,
    "reverse_matches_forward": true,
    "raw_entries_accounted": true,
    "raw_headers_match": true,
    "html_hashes_match": true,
    "protected_unchanged": true
  },
  "protected_file_count": 2068
}
```

Source-listed relationships only. Not a proof of equippability or effect. Missing lists and missing entries never imply incompatibility.

Variant association uses preceding identity-bearing DOM tab; identities and container IDs are retained per relation. Recommended Support Gems are recorded separately in manifest and excluded from relations. Corpus URL candidates are unconfirmed. Historical 0.5 baseline is not merged.

Rerun: `python scripts/collect_supported_by.py` (sequential; SHA-verified HTTP 200 cache reused). Pilot: add `--pilot`. Three consecutive failures stop new requests; remaining pages are unresolved.
