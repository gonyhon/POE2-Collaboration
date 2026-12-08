#!/usr/bin/env python3
"""Offline, lossless-source gem projection. Never writes raw or legacy tables."""
import hashlib
import json
import re
import sqlite3
import unicodedata
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'derived/gems_normalized.json'


def language(text):
    ko = bool(re.search('[가-힣ᄀ-ᇿㄱ-ㆎ]', text))
    en = bool(re.search('[A-Za-z]', text))
    return 'mixed' if ko and en else 'ko' if ko else 'en' if en else 'und'


def slug_key(value):
    return unicodedata.normalize('NFC', unquote(value)).strip('/').casefold()


class PopupParser(HTMLParser):
    """Keep popup boundaries, block/BR lines and inline text adjacency."""
    blocks = {'div', 'p', 'li', 'tr', 'td', 'h1', 'h2', 'h3'}
    void = {'br', 'img', 'hr', 'input', 'meta', 'link', 'wbr', 'source'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.variants = []
        self.current = None
        self.depth = None
        self.parts = []
        self.kind = ''

    def flush(self):
        text = ' '.join(''.join(self.parts).split())
        if text and self.current is not None:
            self.current.append({'text': text, 'language': language(text), 'kind': self.kind})
        self.parts = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in self.blocks or tag in {'br', 'hr'}:
            self.flush()
        if 'GemPopup' in attrs.get('class', '').split():
            self.current = []
            self.variants.append(self.current)
            self.depth = len(self.stack)
        if tag in self.blocks:
            self.kind = attrs.get('class', '')
        if tag not in self.void:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.blocks:
            self.flush()
        if tag in self.stack:
            index = len(self.stack) - 1 - self.stack[::-1].index(tag)
            del self.stack[index:]
        if self.depth is not None and len(self.stack) <= self.depth:
            self.flush()
            self.current = None
            self.depth = None

    def handle_data(self, data):
        if self.current is not None and not any(t in {'script', 'style'} for t in self.stack):
            self.parts.append(data)


def raw_hashes():
    return {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted((ROOT / 'raw').rglob('*')) if p.is_file()}


def build():
    rows, variants, lines, refs = [], [], [], []
    for category in ('skill_gems', 'spirit_gems', 'support_gems', 'lineage_supports'):
        path = ROOT / f'derived/poe2db_live_{category}.json'
        for i, row in enumerate(json.loads(path.read_text(encoding='utf-8'))):
            rows.append({'row_id': f'{category}:{i}', 'dataset': category,
                         'source_row': i, 'source_path': path.relative_to(ROOT).as_posix(),
                         'slug_key': slug_key(row['slug']), 'name': row['name_ko'],
                         'language': language(row['name_ko']), 'source_record': row})
    manifest = json.loads((ROOT / 'detail_snapshot_manifest.json').read_text(encoding='utf-8'))
    for record in manifest['records']:
        if record['status'] not in ('ok', 'reused'):
            continue
        path = ROOT / record['local_path']
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if digest != record['sha256']:
            raise ValueError(f'Source hash mismatch: {path}')
        parser = PopupParser()
        parser.feed(data.decode('utf-8'))
        parser.close()
        parser.flush()
        if not parser.variants or any(not v for v in parser.variants):
            raise ValueError(f'Missing/empty popup: {path}')
        # One URL may serve many index rows; never overwrite by slug or name.
        for position, popup in enumerate(parser.variants):
            vid = hashlib.sha256(record['url'].encode()).hexdigest() + f':{position}'
            variants.append({'variant_id': vid, 'position': position,
                             'source_url': record['url'], 'source_path': record['local_path'],
                             'source_sha256': digest})
            for n, line in enumerate(popup):
                lines.append({'variant_id': vid, 'line_index': n, **line})
            keys = {slug_key(e['slug']) for e in record['entities']}
            for row in rows:
                if row['slug_key'] in keys:
                    refs.append({'row_id': row['row_id'], 'variant_id': vid})
    return {'schema_version': 1, 'rows': rows, 'variants': variants,
            'lines': lines, 'refs': refs}


def main():
    before = raw_hashes()
    result = build()
    con = sqlite3.connect(ROOT / 'db/poe2_0_5_5_reference.sqlite')
    con.execute('PRAGMA foreign_keys=ON')
    with con:
        con.execute('CREATE TABLE IF NOT EXISTS gem_rows (row_id TEXT PRIMARY KEY, dataset TEXT, source_row INTEGER, source_path TEXT, slug_key TEXT, name TEXT, language TEXT, source_record TEXT)')
        con.execute('CREATE TABLE IF NOT EXISTS gem_variants (variant_id TEXT PRIMARY KEY, position INTEGER, source_url TEXT, source_path TEXT, source_sha256 TEXT)')
        con.execute('CREATE TABLE IF NOT EXISTS gem_lines (variant_id TEXT REFERENCES gem_variants, line_index INTEGER, text TEXT, language TEXT, kind TEXT, PRIMARY KEY(variant_id,line_index))')
        con.execute('CREATE TABLE IF NOT EXISTS gem_refs (row_id TEXT REFERENCES gem_rows, variant_id TEXT REFERENCES gem_variants, PRIMARY KEY(row_id,variant_id))')
        for table in ('refs', 'lines', 'variants', 'rows'):
            con.execute(f'DELETE FROM gem_{table}')
        for table in ('rows', 'variants', 'lines', 'refs'):
            for row in result[table]:
                values = [json.dumps(v, ensure_ascii=False) if isinstance(v, dict) else v for v in row.values()]
                con.execute(f'INSERT INTO gem_{table} VALUES ({",".join("?" for _ in values)})', values)
    con.close()
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    after = raw_hashes()
    if before != after:
        raise RuntimeError('Raw source set or bytes changed during normalization')
    report = {'raw_files': len(before), 'raw_unchanged': True,
              'raw_sha256': before, 'counts': {k: len(result[k]) for k in ('rows', 'variants', 'lines', 'refs')}}
    (ROOT / 'derived/gem_normalization_report.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(json.dumps({k: v for k, v in report.items() if k != 'raw_sha256'}, indent=2))


if __name__ == '__main__':
    main()
