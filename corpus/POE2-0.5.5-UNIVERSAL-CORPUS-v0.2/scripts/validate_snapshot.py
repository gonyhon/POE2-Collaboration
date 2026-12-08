#!/usr/bin/env python3
from __future__ import annotations
import json, sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "raw"
DB = ROOT / "db" / "poe2_0_5_5_reference.sqlite"

REQUIRED = [
    "gemling_table/skill_gems.json",
    "gemling_table/support_gems.json",
    "gemling_table/support_compatibility.json",
    "gemling_table/uniques.json",
    "gemling_table/bases.json",
    "repoe/mods.min.json",
    "repoe/base_items.min.json",
    "poe2db_kr/skill_gems.html",
    "poe2db_kr/support_gems.html",
    "official/patch_0_5_5.html",
]

def main():
    errors = []
    for rel in REQUIRED:
        p = RAW / rel
        if not p.exists():
            errors.append(f"MISSING {rel}")

    for p in RAW.rglob("*.json"):
        try:
            json.loads(p.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"JSON {p.relative_to(ROOT)}: {e}")

    if not DB.exists():
        errors.append("DB missing")
    else:
        con = sqlite3.connect(DB)
        checks = {
            "entities": "SELECT COUNT(*) FROM entities",
            "compatibility": "SELECT COUNT(*) FROM support_compatibility",
            "modifiers": "SELECT COUNT(*) FROM modifiers",
            "repoe_bases": "SELECT COUNT(*) FROM repoe_base_items",
            "patch_delta": "SELECT COUNT(*) FROM patch_delta",
        }
        for name, sql in checks.items():
            try:
                n = con.execute(sql).fetchone()[0]
                print(f"{name}: {n}")
                if n == 0:
                    errors.append(f"{name} has zero rows")
            except Exception as e:
                errors.append(f"{name}: {e}")
        con.close()

    if errors:
        print("\nFAIL")
        for e in errors:
            print("-", e)
        return 1
    print("\nPASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
