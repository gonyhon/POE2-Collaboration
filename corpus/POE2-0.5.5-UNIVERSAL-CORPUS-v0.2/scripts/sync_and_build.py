#!/usr/bin/env python3
"""
PoE2 0.5.5 Universal Corpus sync + build.

- Python 3.10+
- stdlib only
- Downloads structured community exports and live reference pages.
- Preserves provenance and raw JSON.
- Builds SQLite + human-readable Markdown summaries.

This script deliberately keeps source layers separate instead of pretending
all exports are the same patch or have identical counting rules.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sqlite3
import sys
import time
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "raw"
DB_DIR = ROOT / "db"
HUMAN = ROOT / "human_corpus"
PATCH_FILE = ROOT / "patches" / "patch_0_5_5_delta.json"
SOURCES_FILE = ROOT / "sources.json"
MANIFEST = ROOT / "snapshot_manifest.json"

UA = "Mozilla/5.0 (PoE2-Universal-Corpus/0.1; research/offline-reference)"

GEMLING_BASE = "https://raw.githubusercontent.com/spik3erickson/Gemling_Table/main/data/"
REPOE_BASE = "https://repoe-fork.github.io/poe2/"

GEMLING_FILES = [
    "skill_gems.json",
    "support_gems.json",
    "support_compatibility.json",
    "support_compatibility_pob.json",
    "spirit_gems.json",
    "meta_gems.json",
    "gemling_quality.json",
    "gem_catalog.json",
    "uniques.json",
    "bases.json",
    "runes.json",
    "jewels.json",
    "corruptions.json",
    "poe2db_supportedby.json",
    "skill_dps.json",
    "support_dps.json",
    "weapon_skills.json",
    "tree_notables.json",
    "tree_keystones.json",
]

REPOE_FILES = [
    "mods.min.json",
    "mods_by_base.min.json",
    "base_items.min.json",
    "stat_translations.min.json",
    "stats.min.json",
    "item_classes.min.json",
    "tags.min.json",
    "essences.min.json",
]

POE2DB_PAGES = {
    "skill_gems": "https://poe2db.tw/kr/Skill_Gems",
    "spirit_gems": "https://poe2db.tw/kr/Spirit_Gems",
    "support_gems": "https://poe2db.tw/kr/Support_Gems",
    "lineage_supports": "https://poe2db.tw/kr/Lineage_Supports",
    "unique_items": "https://poe2db.tw/kr/Unique_item",
    "modifiers": "https://poe2db.tw/kr/Modifiers",
    "items": "https://poe2db.tw/kr/Items",
}

OFFICIAL_PAGES = {
    "patch_0_5_5": "https://www.pathofexile.com/forum/view-thread/4000864"
}


def now_iso():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def sha256_file(path: Path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(url: str, dest: Path, timeout=90, retries=3):
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    err = None
    for attempt in range(1, retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
            dest.write_bytes(data)
            return {
                "ok": True,
                "url": url,
                "path": str(dest.relative_to(ROOT)),
                "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
                "fetched_at": now_iso(),
            }
        except Exception as e:
            err = repr(e)
            if attempt < retries:
                time.sleep(attempt * 2)
    return {
        "ok": False,
        "url": url,
        "path": str(dest.relative_to(ROOT)),
        "error": err,
        "fetched_at": now_iso(),
    }


def download_all(skip_existing=False):
    records = []

    for fn in GEMLING_FILES:
        dest = RAW / "gemling_table" / fn
        if skip_existing and dest.exists():
            records.append({
                "ok": True, "url": GEMLING_BASE + fn,
                "path": str(dest.relative_to(ROOT)),
                "bytes": dest.stat().st_size, "sha256": sha256_file(dest),
                "fetched_at": None, "reused": True
            })
        else:
            print(f"[download] Gemling_Table {fn}")
            records.append(fetch(GEMLING_BASE + fn, dest))

    for fn in REPOE_FILES:
        dest = RAW / "repoe" / fn
        if skip_existing and dest.exists():
            records.append({
                "ok": True, "url": REPOE_BASE + fn,
                "path": str(dest.relative_to(ROOT)),
                "bytes": dest.stat().st_size, "sha256": sha256_file(dest),
                "fetched_at": None, "reused": True
            })
        else:
            print(f"[download] RePoE {fn}")
            records.append(fetch(REPOE_BASE + fn, dest, timeout=180))

    for key, url in POE2DB_PAGES.items():
        dest = RAW / "poe2db_kr" / f"{key}.html"
        if skip_existing and dest.exists():
            records.append({
                "ok": True, "url": url, "path": str(dest.relative_to(ROOT)),
                "bytes": dest.stat().st_size, "sha256": sha256_file(dest),
                "fetched_at": None, "reused": True
            })
        else:
            print(f"[download] PoE2DB {key}")
            records.append(fetch(url, dest))

    for key, url in OFFICIAL_PAGES.items():
        dest = RAW / "official" / f"{key}.html"
        if skip_existing and dest.exists():
            records.append({
                "ok": True, "url": url, "path": str(dest.relative_to(ROOT)),
                "bytes": dest.stat().st_size, "sha256": sha256_file(dest),
                "fetched_at": None, "reused": True
            })
        else:
            print(f"[download] Official {key}")
            records.append(fetch(url, dest))

    manifest = {
        "snapshot_target": "0.5.5",
        "generated_at": now_iso(),
        "records": records,
        "summary": {
            "total": len(records),
            "ok": sum(bool(x.get("ok")) for x in records),
            "failed": sum(not bool(x.get("ok")) for x in records),
        },
    }
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return manifest


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def jdump(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def first(obj, *keys, default=None):
    if not isinstance(obj, dict):
        return default
    for k in keys:
        if k in obj and obj[k] is not None:
            return obj[k]
    return default


class LinkTextParser(HTMLParser):
    """Collect href -> anchor text without third-party parser."""
    def __init__(self):
        super().__init__()
        self.current_href = None
        self.parts = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "a":
            d = dict(attrs)
            self.current_href = d.get("href")
            self.parts = []

    def handle_data(self, data):
        if self.current_href is not None:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag.lower() == "a" and self.current_href is not None:
            text = html.unescape(" ".join("".join(self.parts).split()))
            if text:
                self.links.append((self.current_href, text))
            self.current_href = None
            self.parts = []


def setup_db(db):
    c = db.cursor()
    c.executescript("""
    PRAGMA journal_mode=WAL;

    CREATE TABLE IF NOT EXISTS source_files (
        source_key TEXT PRIMARY KEY,
        dataset TEXT,
        url TEXT,
        local_path TEXT,
        sha256 TEXT,
        byte_size INTEGER,
        fetched_at TEXT,
        status TEXT,
        patch_claim TEXT
    );

    CREATE TABLE IF NOT EXISTS entities (
        dataset TEXT NOT NULL,
        entity_id TEXT NOT NULL,
        name TEXT,
        category TEXT,
        tier INTEGER,
        attribute TEXT,
        tags_json TEXT,
        description TEXT,
        source_layer TEXT,
        source_url TEXT,
        raw_json TEXT NOT NULL,
        PRIMARY KEY(dataset, entity_id)
    );

    CREATE INDEX IF NOT EXISTS idx_entities_name ON entities(name);
    CREATE INDEX IF NOT EXISTS idx_entities_dataset ON entities(dataset);

    CREATE TABLE IF NOT EXISTS aliases (
        poe2db_slug TEXT,
        locale TEXT,
        display_name TEXT,
        source_url TEXT,
        PRIMARY KEY(poe2db_slug, locale, display_name)
    );

    CREATE INDEX IF NOT EXISTS idx_alias_name ON aliases(display_name);

    CREATE TABLE IF NOT EXISTS support_compatibility (
        skill_name TEXT,
        support_name TEXT,
        source_layer TEXT,
        PRIMARY KEY(skill_name, support_name, source_layer)
    );

    CREATE INDEX IF NOT EXISTS idx_comp_skill ON support_compatibility(skill_name);
    CREATE INDEX IF NOT EXISTS idx_comp_support ON support_compatibility(support_name);

    CREATE TABLE IF NOT EXISTS modifiers (
        mod_id TEXT PRIMARY KEY,
        name TEXT,
        generation_type TEXT,
        domain TEXT,
        required_level INTEGER,
        groups_json TEXT,
        stats_json TEXT,
        spawn_weights_json TEXT,
        raw_json TEXT NOT NULL
    );

    CREATE INDEX IF NOT EXISTS idx_mod_name ON modifiers(name);
    CREATE INDEX IF NOT EXISTS idx_mod_domain ON modifiers(domain);

    CREATE TABLE IF NOT EXISTS repoe_base_items (
        base_id TEXT PRIMARY KEY,
        name TEXT,
        item_class TEXT,
        drop_level INTEGER,
        tags_json TEXT,
        raw_json TEXT NOT NULL
    );

    CREATE INDEX IF NOT EXISTS idx_base_name ON repoe_base_items(name);
    CREATE INDEX IF NOT EXISTS idx_base_class ON repoe_base_items(item_class);

    CREATE TABLE IF NOT EXISTS patch_delta (
        patch TEXT,
        category TEXT,
        entity TEXT,
        change_type TEXT,
        field TEXT,
        old_value TEXT,
        new_value TEXT,
        note TEXT,
        source_url TEXT,
        verification_status TEXT
    );

    CREATE TABLE IF NOT EXISTS meta (
        key TEXT PRIMARY KEY,
        value TEXT
    );
    """)
    db.commit()


def infer_attribute(rec):
    attr = rec.get("attribute") if isinstance(rec, dict) else None
    if attr:
        return str(attr)
    if not isinstance(rec, dict):
        return None
    reqs = [(int(rec.get("reqStr", 0) or 0), "str"),
            (int(rec.get("reqDex", 0) or 0), "dex"),
            (int(rec.get("reqInt", 0) or 0), "int")]
    positives = [name for val, name in reqs if val > 0]
    return "/".join(positives) if positives else "none"


def import_entity_list(db, dataset, data, source_layer, source_url):
    c = db.cursor()
    if isinstance(data, dict):
        # Some datasets wrap their record list. Prefer common containers.
        for key in ("items", "records", "data", "gems", "uniques", "bases", "runes", "jewels"):
            if isinstance(data.get(key), list):
                data = data[key]
                break
        else:
            # Dict keyed by id.
            data = [{"_dict_id": k, **(v if isinstance(v, dict) else {"value": v})}
                    for k, v in data.items()]

    if not isinstance(data, list):
        return 0

    n = 0
    for i, rec in enumerate(data):
        if not isinstance(rec, dict):
            rec = {"value": rec}
        entity_id = str(first(rec, "id", "gameId", "key", "_dict_id", default=f"{dataset}:{i}"))
        name = first(rec, "name", "displayName", "title", default=entity_id)
        category = first(rec, "gemType", "itemClass", "item_class", "type", "baseType")
        tier = first(rec, "tier")
        try:
            tier = int(tier) if tier is not None else None
        except Exception:
            tier = None
        tags = first(rec, "tags", "tagString", default={})
        desc = first(rec, "description", "text", "summary", default="")
        c.execute("""
        INSERT OR REPLACE INTO entities
        (dataset, entity_id, name, category, tier, attribute, tags_json, description,
         source_layer, source_url, raw_json)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            dataset, entity_id, str(name) if name is not None else None,
            str(category) if category is not None else None, tier,
            infer_attribute(rec), jdump(tags), str(desc or ""),
            source_layer, source_url, jdump(rec)
        ))
        n += 1
    db.commit()
    return n


def import_compatibility(db, path):
    data = load_json(path)
    by_skill = data.get("by_skill", {}) if isinstance(data, dict) else {}
    rows = 0
    for skill, supports in by_skill.items():
        if not isinstance(supports, list):
            continue
        for support in supports:
            db.execute("""
            INSERT OR IGNORE INTO support_compatibility(skill_name, support_name, source_layer)
            VALUES (?, ?, 'gemling_table')
            """, (str(skill), str(support)))
            rows += 1
    db.commit()
    return rows


def import_repoe_mods(db, path):
    data = load_json(path)
    if not isinstance(data, dict):
        return 0
    c = db.cursor()
    n = 0
    for mod_id, rec in data.items():
        if not isinstance(rec, dict):
            continue
        c.execute("""
        INSERT OR REPLACE INTO modifiers
        (mod_id, name, generation_type, domain, required_level,
         groups_json, stats_json, spawn_weights_json, raw_json)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            mod_id,
            rec.get("name"),
            rec.get("generation_type"),
            rec.get("domain"),
            rec.get("required_level"),
            jdump(rec.get("groups", [])),
            jdump(rec.get("stats", [])),
            jdump(rec.get("spawn_weights", [])),
            jdump(rec)
        ))
        n += 1
    db.commit()
    return n


def import_repoe_bases(db, path):
    data = load_json(path)
    if not isinstance(data, dict):
        return 0
    c = db.cursor()
    n = 0
    for base_id, rec in data.items():
        if not isinstance(rec, dict):
            continue
        c.execute("""
        INSERT OR REPLACE INTO repoe_base_items
        (base_id, name, item_class, drop_level, tags_json, raw_json)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
            base_id, rec.get("name"), rec.get("item_class"), rec.get("drop_level"),
            jdump(rec.get("tags", [])), jdump(rec)
        ))
        n += 1
    db.commit()
    return n


def import_ko_aliases(db):
    n = 0
    for key, url in POE2DB_PAGES.items():
        path = RAW / "poe2db_kr" / f"{key}.html"
        if not path.exists():
            continue
        try:
            txt = path.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        p = LinkTextParser()
        try:
            p.feed(txt)
        except Exception:
            pass
        for href, text in p.links:
            if not href:
                continue
            # Accept /kr/Foo, https://poe2db.tw/kr/Foo, and relative Foo-like refs.
            m = re.search(r"/kr/([^?#]+)", href)
            if not m:
                continue
            slug = m.group(1).strip("/")
            if not slug or slug in {"Items", "Modifiers", "Skill_Gems", "Support_Gems"}:
                continue
            db.execute("""
            INSERT OR IGNORE INTO aliases(poe2db_slug, locale, display_name, source_url)
            VALUES (?, 'ko', ?, ?)
            """, (slug, text, url))
            n += 1
    db.commit()
    return n


def import_patch_delta(db):
    if not PATCH_FILE.exists():
        return 0
    p = load_json(PATCH_FILE)
    source = p.get("source")
    status = p.get("verification_status")
    n = 0
    for name in p.get("new_soul_cores", []):
        db.execute("""
        INSERT INTO patch_delta
        (patch, category, entity, change_type, field, old_value, new_value, note, source_url, verification_status)
        VALUES ('0.5.5', 'soul_core', ?, 'added', NULL, NULL, NULL,
                'Official patch notes list this Soul Core as newly added; effect should be read from live item data.',
                ?, ?)
        """, (name, source, status))
        n += 1
    for ch in p.get("changes", []):
        db.execute("""
        INSERT INTO patch_delta
        (patch, category, entity, change_type, field, old_value, new_value, note, source_url, verification_status)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            p.get("patch", "0.5.5"), ch.get("category"), ch.get("entity"),
            ch.get("change_type"), ch.get("field"),
            jdump(ch.get("old_value")) if ch.get("old_value") is not None else None,
            jdump(ch.get("new_value")) if ch.get("new_value") is not None else None,
            ch.get("note"), source, status
        ))
        n += 1
    db.commit()
    return n


def record_source_files(db):
    if not MANIFEST.exists():
        return
    m = load_json(MANIFEST)
    for r in m.get("records", []):
        key = r.get("path") or r.get("url")
        dataset = (r.get("path") or "").split("/")[1] if "/" in (r.get("path") or "") else None
        db.execute("""
        INSERT OR REPLACE INTO source_files
        (source_key, dataset, url, local_path, sha256, byte_size, fetched_at, status, patch_claim)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            key, dataset, r.get("url"), r.get("path"), r.get("sha256"), r.get("bytes"),
            r.get("fetched_at"), "ok" if r.get("ok") else "failed",
            "0.5 baseline / live page depending on source"
        ))
    db.commit()


def build_db():
    DB_DIR.mkdir(parents=True, exist_ok=True)
    db_path = DB_DIR / "poe2_0_5_5_reference.sqlite"
    if db_path.exists():
        db_path.unlink()
    db = sqlite3.connect(db_path)
    setup_db(db)

    imports = {}
    mapping = {
        "skill_gems": "skill_gems.json",
        "support_gems": "support_gems.json",
        "spirit_gems": "spirit_gems.json",
        "meta_gems": "meta_gems.json",
        "gemling_quality": "gemling_quality.json",
        "uniques": "uniques.json",
        "bases": "bases.json",
        "runes": "runes.json",
        "jewels": "jewels.json",
        "corruptions": "corruptions.json",
        "weapon_skills": "weapon_skills.json",
        "tree_notables": "tree_notables.json",
        "tree_keystones": "tree_keystones.json",
    }
    for dataset, fn in mapping.items():
        path = RAW / "gemling_table" / fn
        if path.exists():
            try:
                imports[dataset] = import_entity_list(
                    db, dataset, load_json(path), "gemling_table_0_5",
                    GEMLING_BASE + fn
                )
            except Exception as e:
                imports[dataset] = f"ERROR: {e!r}"

    cp = RAW / "gemling_table" / "support_compatibility.json"
    if cp.exists():
        try:
            imports["support_compatibility"] = import_compatibility(db, cp)
        except Exception as e:
            imports["support_compatibility"] = f"ERROR: {e!r}"

    mods = RAW / "repoe" / "mods.min.json"
    if mods.exists():
        try:
            imports["repoe_mods"] = import_repoe_mods(db, mods)
        except Exception as e:
            imports["repoe_mods"] = f"ERROR: {e!r}"

    bases = RAW / "repoe" / "base_items.min.json"
    if bases.exists():
        try:
            imports["repoe_base_items"] = import_repoe_bases(db, bases)
        except Exception as e:
            imports["repoe_base_items"] = f"ERROR: {e!r}"

    imports["ko_aliases"] = import_ko_aliases(db)
    imports["patch_delta"] = import_patch_delta(db)
    record_source_files(db)

    db.execute("INSERT OR REPLACE INTO meta(key,value) VALUES ('snapshot_target','0.5.5')")
    db.execute("INSERT OR REPLACE INTO meta(key,value) VALUES ('built_at',?)", (now_iso(),))
    db.execute("INSERT OR REPLACE INTO meta(key,value) VALUES ('imports',?)", (jdump(imports),))
    db.commit()
    db.close()
    return db_path, imports


def md_escape(s):
    s = "" if s is None else str(s)
    return s.replace("|", "\\|").replace("\n", " ").strip()


def shorten(s, n=180):
    s = " ".join(str(s or "").split())
    return s if len(s) <= n else s[:n-1] + "…"


def human_table_for_dataset(db, dataset, outname, limit=None):
    q = """
    SELECT name, category, tier, attribute, tags_json, description, source_layer
    FROM entities WHERE dataset=? ORDER BY lower(COALESCE(name,''))
    """
    rows = db.execute(q, (dataset,)).fetchall()
    if limit:
        rows = rows[:limit]
    lines = [
        f"# {dataset}",
        "",
        f"레코드 수: **{len(rows)}**",
        "",
        "| Name | Type/Class | Tier | Attr | Tags | Summary | Source |",
        "|---|---|---:|---|---|---|---|",
    ]
    for name, cat, tier, attr, tags, desc, src in rows:
        try:
            tagobj = json.loads(tags or "{}")
            if isinstance(tagobj, dict):
                tagtxt = ", ".join(k for k,v in tagobj.items() if v)
            elif isinstance(tagobj, list):
                tagtxt = ", ".join(map(str, tagobj))
            else:
                tagtxt = str(tagobj)
        except Exception:
            tagtxt = str(tags or "")
        lines.append(
            f"| {md_escape(name)} | {md_escape(cat)} | {'' if tier is None else tier} | "
            f"{md_escape(attr)} | {md_escape(shorten(tagtxt,100))} | "
            f"{md_escape(shorten(desc,220))} | {md_escape(src)} |"
        )
    (HUMAN / outname).write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_human_corpus(db_path: Path):
    HUMAN.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(db_path)

    datasets = [
        ("skill_gems", "ACTIVE_SKILL_GEMS.md"),
        ("spirit_gems", "SPIRIT_GEMS.md"),
        ("meta_gems", "META_GEMS.md"),
        ("support_gems", "SUPPORT_GEMS.md"),
        ("uniques", "UNIQUE_ITEMS.md"),
        ("bases", "BASE_ITEMS_GEMLING_SOURCE.md"),
        ("runes", "RUNES_SOUL_CORES.md"),
        ("jewels", "JEWELS.md"),
    ]
    for ds, fn in datasets:
        count = db.execute("SELECT COUNT(*) FROM entities WHERE dataset=?", (ds,)).fetchone()[0]
        if count:
            human_table_for_dataset(db, ds, fn)

    # Modifier overview, detailed records stay in SQLite/raw.
    mod_count = db.execute("SELECT COUNT(*) FROM modifiers").fetchone()[0]
    lines = [
        "# MODIFIERS OVERVIEW", "",
        f"전체 imported modifier records: **{mod_count}**", "",
        "Modifier 전체 문구를 Markdown에 중복 복제하지 않습니다.",
        "정확한 tier/group/stat/spawn-weight는 SQLite `modifiers`와 `raw/repoe/mods.min.json`을 사용합니다.",
        "",
        "## Domain별",
        "",
        "| Domain | Count |",
        "|---|---:|",
    ]
    for domain, cnt in db.execute("""
        SELECT COALESCE(domain,'(none)'), COUNT(*) FROM modifiers
        GROUP BY domain ORDER BY COUNT(*) DESC, domain
    """):
        lines.append(f"| {md_escape(domain)} | {cnt} |")

    lines += ["", "## Generation type별", "", "| Generation type | Count |", "|---|---:|"]
    for gt, cnt in db.execute("""
        SELECT COALESCE(generation_type,'(none)'), COUNT(*) FROM modifiers
        GROUP BY generation_type ORDER BY COUNT(*) DESC, generation_type
    """):
        lines.append(f"| {md_escape(gt)} | {cnt} |")
    (HUMAN / "MODIFIERS_OVERVIEW.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Patch delta human view.
    lines = ["# PATCH 0.5.5 DELTA", "", "GGG 공식 패치노트에서 직접 확인한 범위.", "",
             "| Category | Entity | Change | New | Old |",
             "|---|---|---|---|---|"]
    for cat, ent, change, new, old in db.execute("""
        SELECT category, entity, change_type, new_value, old_value
        FROM patch_delta ORDER BY category, entity
    """):
        lines.append(f"| {md_escape(cat)} | {md_escape(ent)} | {md_escape(change)} | "
                     f"{md_escape(shorten(new,220))} | {md_escape(shorten(old,160))} |")
    (HUMAN / "PATCH_0.5.5_DELTA.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Compatibility summary.
    comp = db.execute("SELECT COUNT(*) FROM support_compatibility").fetchone()[0]
    skills = db.execute("SELECT COUNT(DISTINCT skill_name) FROM support_compatibility").fetchone()[0]
    supports = db.execute("SELECT COUNT(DISTINCT support_name) FROM support_compatibility").fetchone()[0]
    (HUMAN / "SUPPORT_COMPATIBILITY_README.md").write_text(
        f"""# Support Compatibility

- pair rows: {comp}
- distinct skills: {skills}
- distinct supports: {supports}

전체 pair를 Markdown으로 복제하지 않습니다.
SQLite `support_compatibility` 테이블을 사용합니다.

예:
```sql
SELECT support_name
FROM support_compatibility
WHERE skill_name = 'Permafrost Bolts'
ORDER BY support_name;
```
""", encoding="utf-8"
    )
    db.close()


def validate_local():
    required = [
        RAW / "gemling_table" / "skill_gems.json",
        RAW / "gemling_table" / "support_gems.json",
        RAW / "gemling_table" / "support_compatibility.json",
        RAW / "gemling_table" / "uniques.json",
        RAW / "gemling_table" / "bases.json",
        RAW / "repoe" / "mods.min.json",
        RAW / "repoe" / "base_items.min.json",
        RAW / "poe2db_kr" / "skill_gems.html",
        RAW / "poe2db_kr" / "support_gems.html",
        RAW / "official" / "patch_0_5_5.html",
    ]
    missing = [str(p.relative_to(ROOT)) for p in required if not p.exists()]
    bad_json = []
    for p in RAW.rglob("*.json"):
        try:
            load_json(p)
        except Exception as e:
            bad_json.append((str(p.relative_to(ROOT)), repr(e)))
    return missing, bad_json


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-download", action="store_true",
                    help="Do not access network; build from existing raw/ files.")
    ap.add_argument("--reuse", action="store_true",
                    help="Reuse existing raw files and only download missing/replaced files.")
    args = ap.parse_args()

    RAW.mkdir(parents=True, exist_ok=True)
    DB_DIR.mkdir(parents=True, exist_ok=True)
    HUMAN.mkdir(parents=True, exist_ok=True)

    if not args.skip_download:
        m = download_all(skip_existing=args.reuse)
        if m["summary"]["failed"]:
            print(f"[warning] {m['summary']['failed']} downloads failed. Build will continue with available files.")

    missing, bad_json = validate_local()
    if missing:
        print("[warning] missing required source files:")
        for x in missing:
            print("  -", x)
    if bad_json:
        print("[warning] invalid JSON:")
        for x, e in bad_json:
            print("  -", x, e)

    db_path, imports = build_db()
    build_human_corpus(db_path)

    print("\n[done]")
    print("DB:", db_path)
    print("Human corpus:", HUMAN)
    print("Imports:", json.dumps(imports, ensure_ascii=False, indent=2))
    if missing:
        print("\nSnapshot is PARTIAL because required files are missing.")
        return 2
    if bad_json:
        print("\nSnapshot has JSON parse errors.")
        return 3
    print("\nSnapshot local validation: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
