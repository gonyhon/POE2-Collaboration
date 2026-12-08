"""기존 코퍼스를 보존하는 1.0 공식 공지 변경층의 읽기 전용 조회."""
import argparse
import json
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(database=None):
    file = Path(database or ROOT/'db/poe2_1_0_0_reference.sqlite').resolve()
    with sqlite3.connect(file.as_uri()+'?mode=ro&immutable=1', uri=True) as db:
        rows = [json.loads(x[0]) for x in db.execute('SELECT payload_json FROM notice_changes')]
        meta = {k: json.loads(v) for k, v in db.execute('SELECT key,value FROM meta')}
        contexts = {p: json.loads(v) for p, v in db.execute('SELECT pointer,payload_json FROM source_context')}
    return rows, meta, contexts


def match(row, query):
    q = query.casefold().strip()
    if not q: return [{'field':'all', 'mode':'all_records'}]
    evidence = []
    fields = {'id':row['id'], 'source_pointer':row['source_pointer'], 'original_text':row['original_text'],
              'section':row['section'], 'entity':row.get('entity') or '', 'details_ko':row.get('details_ko') or ''}
    for key, val in fields.items():
        if q in val.casefold():
            evidence.append({'field':key, 'mode':'exact' if q == val.casefold() else 'substring', 'value':val,
                             'basis':'prior_index_label_or_summary' if key in ('entity','details_ko') else 'stored_source_or_local_id'})
    for val in row.get('aliases') or []:
        if q in val.casefold():
            evidence.append({'field':'aliases', 'mode':'exact' if q == val.casefold() else 'substring', 'value':val,
                             'basis':'legacy_alias_candidate_not_official_ko_name'})
    for c in row.get('historical_candidates',[]):
        if q in c['entity_id'].casefold():
            evidence.append({'field':'historical_candidate_id','mode':'exact' if q==c['entity_id'].casefold() else 'substring',
                             'value':c['entity_id'],'basis':c['scope']})
    if not evidence and q in row['search_terms']:
        evidence.append({'field':'context_or_legacy_search_terms', 'mode':'substring',
                         'basis':'parent_section_or_prior_index_candidate'})
    return evidence


def short(row):
    return {k:row.get(k) for k in ('id','entity','original_text','source_pointer','parent','interpretation_status','correction_link')}


def search(query='', category=None, section=None, operation=None, limit=30, offset=0, database=None, stats=False):
    rows, meta, contexts = load(database)
    filters = {'category':category, 'section':section, 'operation':operation}
    invalid = [{'filter':k,'value':v,'allowed':sorted({r[k] for r in rows if r.get(k) is not None})}
               for k,v in filters.items() if v is not None and v not in {r.get(k) for r in rows}]
    found = [(r, match(r, query)) for r in rows]
    found = [(r,e) for r,e in found if e]
    exact = [(r,e) for r,e in found if any(x['field'] in ('id','source_pointer') and x['mode']=='exact' for x in e)]
    if exact: found = exact
    selected = [(r,e) for r,e in found if all(v is None or r.get(k)==v for k,v in filters.items())] if not invalid else []
    selected.sort(key=lambda pair:(pair[0]['section']=='updated-patch-notes', pair[0]['section'], pair[0]['ordinal'] or 0, pair[0]['id']))
    total = len(selected)
    state = 'invalid_filter' if invalid else 'found' if total else 'filtered_out' if found else 'not_found'
    shown = min(limit,max(0,total-offset))
    result = {'version':'1.0.0', 'status':meta['status'], 'corpus_status':'AUDITED_PARTIAL', 'search_status':state,
              'query':query, 'filters':filters, 'total':total, 'matched_before_filters':len(found),
              'offset':offset, 'shown':shown, 'omitted':total-shown, 'source':meta['source'], 'diagnostics':invalid,
              'meaning':'공식 공지에 기재된 변경층. 기존 자료는 유지하며 공지 미언급을 1.0 동일 확인으로 처리하지 않는다.',
              'limitations':['출시 클라이언트·효과 전수·게임 적용 미검증.', '분야·대상·변경 유형·일부 한국어 별칭은 기존 색인 후보다.',
                             '과거 자동 수치와 요약은 legacy_index에 보존되며 확정 수치로 승격하지 않는다.',
                             '한국어 검색은 확보된 별칭·대표 요약 범위이며 전체 번역이 아니다.'], 'rows':[]}
    if stats:
        result['counts_by_category'] = {c:sum(r['category']==c for r,e in selected) for c in sorted({r['category'] for r,e in selected})}
        result['notice_rows'] = sum(r['ordinal'] is not None for r,e in selected)
        result['context_rows'] = sum(r['ordinal'] is None for r,e in selected)
    by_id = {r['id']:r for r in rows}
    for row,evidence in selected[offset:offset+limit]:
        r = dict(row); r['match_evidence'] = evidence
        r['parent_context'] = [short(by_id[i]) for i in row['ancestor_ids']]
        r['nested_items'] = [short(child) for child in rows if row['id'] in child['ancestor_ids']]
        r['section_context'] = [contexts[p] for p in row['context_pointers']]
        r['related_corrections'] = [short(child) for child in rows if child.get('target')==row['id']]
        result['rows'].append(r)
    return result


def esc(value):
    return re.sub(r'([\\`*_{}\[\]<>|#])', r'\\\1', str(value or ''))


def markdown(data, stats=False):
    lines = ['# PoE2 1.0.0 공식 공지 변경층 조회', '', data['meaning'],
             f"상태: {data['search_status']} · 전체 {data['total']} · 표시 {data['shown']} · 생략 {data['omitted']} · AUDITED_PARTIAL",
             '버전 근거: official_notice_labeled_1.0.0 · 출시 클라이언트 UNVERIFIED',
             f"수집 UTC: {data['source']['collected_at_utc']}", '']
    if data['search_status'] != 'found':
        lines.append({'invalid_filter':'잘못된 필터 값입니다.', 'filtered_out':'현재 필터에 해당하는 결과가 없습니다.',
                      'not_found':'저장 공지에서 검색어를 찾지 못했습니다. 게임상 부재나 변경 없음의 근거가 아닙니다.'}[data['search_status']])
    for diag in data['diagnostics']: lines.append('진단: '+esc(json.dumps(diag,ensure_ascii=False)))
    if stats:
        lines += ['', '분야별 공지 행·안내 집계(고유 게임 항목 수 아님):', '']
        lines += [f'- {esc(k)}: {v}' for k,v in data['counts_by_category'].items()]
        return '\n'.join(lines)+'\n'
    for row in data['rows']:
        lines += ['', f"## {esc(row['entity'] or row['id'])}", '',
                  f"공지 행 ID: `{row['id']}` · 분야/유형(색인 후보): {esc(row['category'])}/{esc(row['operation'])}",
                  '검색 근거: '+', '.join(f"{e['field']} ({e['mode']}, {e.get('basis','전체')})" for e in row['match_evidence'])]
        for parent in row['parent_context']: lines += ['', f"상위 조건 `{parent['id']}`: {esc(parent['original_text'])}"]
        if row['details_ko']:
            label = '대표 원문 대조 요약' if row['interpretation_status'].startswith('representative') else '기존 한국어 요약(이번 전수 재검증 대상 아님)'
            lines += ['', label+': '+esc(row['details_ko'])]
        if row.get('source_name_change'):
            n = row['source_name_change']
            lines += ['', f"원문 개명: {esc(n['previous_name'])} → {esc(n['announced_name'])} ({n['status']}; 기존 레코드 자동 병합 없음)"]
        for issue in row.get('source_issues',[]): lines += ['', '원문 확인 필요: '+esc(issue['meaning_ko'])]
        for candidate in row.get('historical_candidates',[]):
            lines += ['', f"기존 자료 이름 대응 후보: `{candidate['dataset']}` / `{candidate['entity_id']}` · {esc(candidate['name'])} · {candidate['source_layer']}",
                      f"근거: `{candidate['source_path']}:{candidate['source_csv_line']}` · 후보 {candidate['status']}. 1.0 내부 ID·값 승계 미확정. `--historical`로 기존 자료를 별도 조회한다."]
        lines += ['', '공식 영문 원문:', '', esc(row['original_text'])]
        for child in row['nested_items']: lines += ['', f"중첩 원문 `{child['id']}`: {esc(child['original_text'])}"]
        for context in row['section_context']:
            if context['text']: lines += ['', f"절의 별도 안내 ({context['pointer']}): {esc(context['text'])}"]
        if row['correction_link']: lines += ['', f"정정의 본문 연결 후보: `{row['correction_link']['target_id']}` (재적용하지 않음)"]
        for correction in row['related_corrections']: lines += ['', f"관련 정정 후보 `{correction['id']}`: {esc(correction['original_text'])}"]
        lines += ['', f"[공식 게시물]({row['source_url']}) · 절: {esc(row['section'])}",
                  f"로컬 원문: `{row['source']['path']}`", f"JSON pointer: `{row['source_pointer']}`",
                  f"SHA-256: `{row['source']['sha256']}`", '게임 내부 ID·효과 동일성 미확정. 삭제/획득 제한은 원문 조건을 확인한다.']
    lines += ['', '한계: 출시 클라이언트·전체 트리·태그/호환성·게임 적용 미검증. 과거 값으로 자동 보충하지 않는다.']
    return '\n'.join(lines)+'\n'


def main(argv=None):
    p=argparse.ArgumentParser(description='PoE2 1.0.0 공식 공지 변경층. 출시 클라이언트 미검증.')
    p.add_argument('query',nargs='?',default='',help='영문 문구·확보 별칭·공지 행 ID·원문 pointer')
    for key in ('category','section','operation'): p.add_argument('--'+key)
    p.add_argument('--limit',type=int,default=30); p.add_argument('--offset',type=int,default=0)
    p.add_argument('--output',type=Path); p.add_argument('--stats',action='store_true'); p.add_argument('--json',action='store_true')
    a=p.parse_args(argv)
    if not 1<=a.limit<=2500 or a.offset<0: p.error('limit 1–2500, offset 0 이상')
    result=search(a.query,a.category,a.section,a.operation,a.limit,a.offset,stats=a.stats)
    output=json.dumps(result,ensure_ascii=False,indent=2) if a.json else markdown(result,a.stats)
    if a.output: a.output.write_text(output,encoding='utf8')
    else: print(output)


if __name__=='__main__': main()
