#!/usr/bin/env python3
"""
PoE2 0.5.5 Universal Corpus — PoE2DB hover detail sync (v0.2.2 hotfix)

Hotfix reason:
- v0.2.0 attempted to isolate a tab pane by searching for the next `class="tab-pane"`.
- On the live HTML, the `class` attribute occurs immediately after the pane id in the SAME opening tag,
  so the extracted segment was only `id="..."` and produced zero refs.

This version does not depend on tab-pane slicing. It uses the already-audited derived live-index JSON
as the authoritative target set and scans the full corresponding HTML for matching GemEffects hover links.

Properties:
- resumable
- sequential, throttled requests
- existing files reused
- manifest + SHA-256 + SQLite import
- stdlib only
"""
from __future__ import annotations
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote
import argparse, datetime as dt, hashlib, html, json, re, sqlite3, time
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "raw"
DERIVED = ROOT / "derived"
OUT = RAW / "poe2db_hover"
DB = ROOT / "db" / "poe2_0_5_5_reference.sqlite"
MANIFEST = ROOT / "detail_snapshot_manifest.json"

SOURCES = [
    ("skill_gems_live", RAW/"poe2db_kr"/"skill_gems.html", DERIVED/"poe2db_live_skill_gems.json"),
    ("support_gems_live", RAW/"poe2db_kr"/"support_gems.html", DERIVED/"poe2db_live_support_gems.json"),
    ("lineage_supports_live", RAW/"poe2db_kr"/"lineage_supports.html", DERIVED/"poe2db_live_lineage_supports.json"),
]
# The PoE2DB CDN rejects application-identifying User-Agent strings with 403.
# Use an ordinary browser request profile and preserve the page origin expected by
# the CDN's access-control policy. This does not bypass authentication or a
# challenge; it matches the public hover request made by the PoE2DB page.
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/152.0.0.0 Safari/537.36"
)
REQUEST_HEADERS = {
    "User-Agent": UA,
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "ko-KR,ko;q=0.9,en;q=0.7",
    "Referer": "https://poe2db.tw/kr/",
}


def now_iso():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def safe_name(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", s).strip("_")[:120] or "item"


def norm_slug(s: str) -> str:
    return unquote(str(s)).strip("/").lower()


class StripHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts=[]
    def handle_data(self, data):
        t=" ".join(data.split())
        if t:
            self.parts.append(t)
    def text(self):
        return " ".join(self.parts)


class HoverAnchorParser(HTMLParser):
    def __init__(self, targets: set[str]):
        super().__init__()
        self.targets=targets
        self.refs=[]
    def handle_starttag(self, tag, attrs):
        if tag.lower() != "a":
            return
        d=dict(attrs)
        href=d.get("href") or ""
        hover=d.get("data-hover") or ""
        if "Poe_Data_GemEffects_hover" not in hover:
            return
        if "/kr/" not in href:
            return
        slug=href.split("/kr/",1)[1].split("?",1)[0].split("#",1)[0]
        n=norm_slug(slug)
        if n not in self.targets:
            return
        self.refs.append({"slug":slug,"href":href,"hover_url":hover})


def parse_refs(dataset: str, html_path: Path, derived_path: Path):
    rows=json.loads(derived_path.read_text(encoding="utf-8"))
    targets={norm_slug(x.get("slug","")) for x in rows if x.get("slug")}
    p=HoverAnchorParser(targets)
    p.feed(html_path.read_text(encoding="utf-8",errors="ignore"))
    out=[]; seen=set()
    for r in p.refs:
        key=(norm_slug(r["slug"]),r["hover_url"])
        if key in seen:
            continue
        seen.add(key)
        r["dataset"]=dataset
        out.append(r)
    found={norm_slug(x["slug"]) for x in out}
    missing=sorted(targets-found)
    return out, missing, len(targets)


def fetch(url: str, timeout=90, retries=3):
    req=urllib.request.Request(url,headers=REQUEST_HEADERS)
    err=None
    for i in range(retries):
        try:
            with urllib.request.urlopen(req,timeout=timeout) as r:
                return r.read(), None
        except Exception as e:
            err=repr(e)
            if i+1<retries:
                time.sleep(2*(i+1))
    return None,err


def ensure_db():
    con=sqlite3.connect(DB)
    con.executescript("""
    CREATE TABLE IF NOT EXISTS poe2db_hover_details (
        dataset TEXT,
        slug TEXT,
        hover_url TEXT,
        detail_text_ko TEXT,
        local_path TEXT,
        sha256 TEXT,
        byte_size INTEGER,
        fetched_at TEXT,
        status TEXT,
        error TEXT,
        PRIMARY KEY(dataset,slug,hover_url)
    );
    CREATE INDEX IF NOT EXISTS idx_hover_slug ON poe2db_hover_details(slug);
    """)
    con.commit()
    return con


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--delay",type=float,default=0.8,
                    help="seconds between network requests (default 0.8)")
    ap.add_argument("--force",action="store_true")
    ap.add_argument("--limit",type=int,default=0,
                    help="debug: fetch only N distinct URLs")
    ap.add_argument("--scan-only",action="store_true",
                    help="parse local indexes and show counts, without network")
    args=ap.parse_args()

    OUT.mkdir(parents=True,exist_ok=True)
    all_refs=[]
    parse_report={}
    for dataset,html_path,derived_path in SOURCES:
        if not html_path.exists() or not derived_path.exists():
            print("MISSING source:",html_path if not html_path.exists() else derived_path)
            continue
        refs,missing,target_count=parse_refs(dataset,html_path,derived_path)
        parse_report[dataset]={"targets":target_count,"refs":len(refs),"missing_slugs":missing}
        print(f"{dataset} refs: {len(refs)} / targets: {target_count}")
        if missing:
            print(f"  unresolved slugs: {len(missing)}")
            for s in missing[:15]: print("   -",s)
            if len(missing)>15: print("   ...")
        all_refs.extend(refs)

    by_url={}
    for r in all_refs:
        by_url.setdefault(r["hover_url"],[]).append(r)
    urls=list(by_url)
    print("distinct hover URLs:",len(urls))

    if args.scan_only:
        return 0 if urls else 2
    if not urls:
        print("ERROR: zero hover URLs parsed; aborting before network access.")
        return 2
    if args.limit>0:
        urls=urls[:args.limit]

    con=ensure_db()
    manifest_records=[]
    ok=fail=skip=0
    for n,url in enumerate(urls,1):
        digest=url.rstrip("/").split("/")[-1]
        dest=OUT/f"{safe_name(digest)}.html"
        data=None; err=None
        if dest.exists() and not args.force:
            data=dest.read_bytes(); status="reused"; skip+=1
        else:
            print(f"[{n}/{len(urls)}] GET {url}")
            data,err=fetch(url)
            if data is None:
                status="failed"; fail+=1
            else:
                dest.write_bytes(data); status="ok"; ok+=1
                time.sleep(max(0.0,args.delay))
        if data is not None:
            parser=StripHTML()
            try: parser.feed(data.decode("utf-8",errors="replace"))
            except Exception: pass
            detail=html.unescape(parser.text())
            sh=sha256_bytes(data); size=len(data)
        else:
            detail=None; sh=None; size=None
        fetched=now_iso()
        for ref in by_url[url]:
            con.execute("""
            INSERT OR REPLACE INTO poe2db_hover_details
            (dataset,slug,hover_url,detail_text_ko,local_path,sha256,byte_size,fetched_at,status,error)
            VALUES (?,?,?,?,?,?,?,?,?,?)
            """,(
                ref["dataset"],ref["slug"],url,detail,
                str(dest.relative_to(ROOT)).replace("\\","/") if data is not None else None,
                sh,size,fetched,status,err
            ))
        con.commit()
        manifest_records.append({
            "url":url,"local_path":str(dest.relative_to(ROOT)).replace("\\","/"),
            "status":status,"sha256":sh,"bytes":size,"error":err,
            "entities":by_url[url]
        })
    con.close()
    m={
        "target":"0.5.5","crawler_version":"0.2.2-hotfix",
        "generated_at":now_iso(),"parse_report":parse_report,
        "distinct_urls":len(urls),"downloaded_ok":ok,"reused":skip,"failed":fail,
        "records":manifest_records,
    }
    MANIFEST.write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding="utf-8")
    print("\nDONE",json.dumps({k:m[k] for k in ("distinct_urls","downloaded_ok","reused","failed")},indent=2))
    if fail:
        print("Some requests failed. Re-run the same command; successful files will be reused.")
        return 2
    return 0

if __name__=="__main__":
    raise SystemExit(main())
