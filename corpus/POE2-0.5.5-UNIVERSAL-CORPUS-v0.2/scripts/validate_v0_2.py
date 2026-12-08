#!/usr/bin/env python3
from pathlib import Path
import hashlib, json, sqlite3, sys

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT/"snapshot_manifest.json").read_text(encoding="utf-8"))
failed = [r for r in manifest.get("records",[]) if not r.get("ok")]

dbp = ROOT/"db"/"poe2_0_5_5_reference.sqlite"
con = sqlite3.connect(dbp)

checks = {
    "skill_live": ("SELECT COUNT(*) FROM live_index_entities WHERE dataset='skill_gems_live'", 427),
    "spirit_live": ("SELECT COUNT(*) FROM live_index_entities WHERE dataset='spirit_gems_live'", 53),
    "support_live": ("SELECT COUNT(*) FROM live_index_entities WHERE dataset='support_gems_live'", 557),
    "lineage_live": ("SELECT COUNT(*) FROM live_index_entities WHERE dataset='lineage_supports_live'", 77),
    "unique_live": ("SELECT COUNT(*) FROM live_index_entities WHERE dataset='unique_items_live'", 445),
    "modifiers": ("SELECT COUNT(*) FROM modifiers", 1),
    "repoe_bases": ("SELECT COUNT(*) FROM repoe_base_items", 1),
    "compatibility": ("SELECT COUNT(*) FROM support_compatibility", 1),
    "gemling_quality": ("SELECT COUNT(*) FROM gemling_quality_effects", 260),
    "passive_notables": ("SELECT COUNT(*) FROM passive_notables", 982),
    "passive_keystones": ("SELECT COUNT(*) FROM passive_keystones", 33),
    "mods_by_base": ("SELECT COUNT(*) FROM mods_by_base", 1),
}

hard_fail = []
for name,(sql,expected) in checks.items():
    n=con.execute(sql).fetchone()[0]
    mode = "==" if expected>1 else ">"
    ok = (n==expected) if expected>1 else (n>0)
    print(f"{name:20s} {n:10d}  {'PASS' if ok else 'FAIL'}")
    if not ok:
        hard_fail.append((name,n,expected))

# The core snapshot manifest and the hover-detail manifest are separate.  v0.2.1
# only checked the former, which allowed 994/994 hover failures to go unreported.
detail_manifest_path = ROOT/"detail_snapshot_manifest.json"
detail_gaps = []
detail_integrity = []
if not detail_manifest_path.exists():
    detail_gaps.append("detail snapshot has not been run")
    print(f"{'hover_details':20s} {'NOT_RUN':>10s}  GAP")
else:
    dm = json.loads(detail_manifest_path.read_text(encoding="utf-8"))
    records = dm.get("records", [])
    distinct = dm.get("distinct_urls")
    ok_count = dm.get("downloaded_ok", 0)
    reused = dm.get("reused", 0)
    failed_count = dm.get("failed", 0)
    if distinct != len(records):
        detail_integrity.append(f"manifest distinct_urls={distinct}, records={len(records)}")
    if ok_count + reused + failed_count != len(records):
        detail_integrity.append("manifest status totals do not equal record count")
    if distinct != 994:
        detail_gaps.append(f"expected 994 distinct hover URLs for this snapshot, found {distinct}")
    if failed_count:
        detail_gaps.append(f"{failed_count} hover downloads failed")

    file_ok = 0
    for r in records:
        if r.get("status") not in ("ok", "reused"):
            continue
        rel = r.get("local_path")
        p = ROOT/rel if rel else None
        if not p or not p.is_file():
            detail_integrity.append(f"missing hover file: {rel}")
            continue
        data = p.read_bytes()
        if r.get("bytes") != len(data):
            detail_integrity.append(f"byte-size mismatch: {rel}")
            continue
        if r.get("sha256") != hashlib.sha256(data).hexdigest():
            detail_integrity.append(f"sha256 mismatch: {rel}")
            continue
        file_ok += 1

    db_failed = con.execute(
        "SELECT COUNT(*) FROM poe2db_hover_details WHERE status='failed'"
    ).fetchone()[0]
    db_nonempty = con.execute(
        "SELECT COUNT(*) FROM poe2db_hover_details "
        "WHERE status IN ('ok','reused') AND length(detail_text_ko)>0"
    ).fetchone()[0]
    if db_failed:
        detail_gaps.append(f"SQLite retains {db_failed} failed entity rows")
    if not db_nonempty:
        detail_gaps.append("SQLite has no non-empty hover detail text")
    print(
        f"{'hover_details':20s} {file_ok:10d}  "
        f"{'PASS' if not detail_gaps and not detail_integrity else 'GAP'}"
    )

con.close()

print(f"\nmanifest downloads: {len(manifest.get('records',[]))} total, {len(failed)} failed")
for r in failed:
    print("WARN:", r.get("path"), r.get("error"))

if hard_fail:
    print("\nFAIL — structural integrity")
    sys.exit(1)

if detail_integrity:
    print("\nFAIL — hover-detail integrity")
    for msg in detail_integrity[:20]:
        print("ERROR:", msg)
    if len(detail_integrity) > 20:
        print(f"ERROR: ... {len(detail_integrity)-20} more")
    sys.exit(1)

if failed or detail_gaps:
    for msg in detail_gaps:
        print("WARN:", msg)
    print("\nPASS_WITH_SOURCE_GAPS — structure is valid, but snapshot is not COMPLETE.")
    sys.exit(0)

print("\nPASS — no known download gaps. This still does not by itself prove semantic 0.5.5 completeness.")
