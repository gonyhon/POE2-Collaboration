"""고유 조회 산출물의 원문 대조·누락·혼입·재현성 검사."""
from collections import Counter
import json
from unique_reference import ROOT,OUT,HUMAN,load,build_reference,protected,LABELS

def check(ref):
    errors=[]
    rows={r['row_id']:r for r in ref['rows']}
    links=[rid for g in ref['groups'] for rid in g['source_row_ids']]
    if Counter(links)!=Counter(rows.keys()):errors.append('출처 행 연결 누락 또는 중복')
    if len(rows)!=sum(c['rows'] for c in ref['counts']['cards']):errors.append('카드 행 수 불일치')
    for rid,row in rows.items():
        v=ref['variants'].get(rid)
        if not v:errors.append(rid+': 표현 누락');continue
        if ' '.join(b['text'] for b in row['blocks'])!=row['original_text']:errors.append(rid+': 원문 텍스트 누락')
        if v['ordered_blocks']!=row['blocks']:errors.append(rid+': 원문 순서/내용 불일치')
        for field in LABELS:
            if v['fields'][field]!=[b for b in row['blocks'] if b['field']==field]:errors.append(rid+': 필드 누락/혼입 '+field)
    return errors

def main():
    ref=load(OUT/'reference.json');errors=check(ref)
    if ref!=build_reference():errors.append('원본 재추출과 저장 JSON 불일치')
    if ref!=build_reference():errors.append('재실행 실질 결과 불일치')
    expected=load(ROOT/'derived/poe2db_live_unique_items.json')
    standard=[r for r in ref['rows'] if r['category']!='cultivated']
    if [r['original_text'] for r in standard]!=[r['text_ko'] for r in expected]:errors.append('기존 live 목록과 원문 불일치')
    if {p.stem for p in (HUMAN/'items').glob('*.md')}!={g['group_id'] for g in ref['groups']}:errors.append('문서 범위 불일치')
    before=load(OUT/'protected_before.json');after=protected()
    if before!=after:errors.append('보호 파일 해시 변경')
    report={'status':'PASS' if not errors else 'FAIL','errors':errors,'counts':ref['counts'],
        'protected_files':len(before),'protected_unchanged':before==after,'reproducible':not errors}
    (OUT/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False))
    return int(bool(errors))

if __name__=='__main__':raise SystemExit(main())
