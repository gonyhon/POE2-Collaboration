"""읽기 전용 CLI 통합의 실제 실행·본문·보호 해시 기록. 정규화 재생성 없음."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path
import modifier_pages_lookup as m

ROOT=m.p.ROOT;OUT=ROOT/'docs/modifier_pages/lookup'
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
    logs=[]
    def run(args,expected=0):
        command=[sys.executable,'-X','utf8','-B',*args]
        done=subprocess.run(command,cwd=ROOT,capture_output=True,encoding='utf-8')
        logs.append(dict(command=command,exit_code=done.returncode,stdout=done.stdout,stderr=done.stderr))
        m.p.save(OUT/'execution.json',logs)
        if done.returncode!=expected:raise AssertionError((command,done.stderr))
        print('PASS',args,flush=True);return done.stdout
    run(['scripts/test_modifier_pages_lookup.py'])
    if '--resume-cli' not in sys.argv:
        run(['scripts/test_modifier_reference.py','ModifierTests.test_filters_limit_and_absence','ModifierTests.test_link_failures_not_hidden_by_limit'])
        run(['scripts/test_gem_reference.py','ReferenceTests.test_conditions_inline_and_quality'])
        run(['scripts/test_supported_by_lookup.py','LookupTests.test_spark_variants_and_languages'])
        run(['scripts/test_unique_details_lookup.py','DetailsTests.test_grand_all_expressions_and_baseline'])
    store=m.Store();rows=store.data['rows']
    idless=next(r for r in rows if r['identification']['status']=='field_absent' and r['raw_value'].get('Name') and r['raw_value'].get('str'))
    essence=next(r for r in store.data['relationships'] if r['type']=='essence_item_class_mod')
    alloy=next(r for r in store.data['relationships'] if r['type']=='alloy_item_class_mod')
    cases=[('idless_id',idless['source_row_id'],None,None),('korean_name',m.plain(idless['raw_value']['Name']),None,None),
           ('korean_effect',m.plain(idless['raw_value']['str']),None,None),('explicit_id','IncreasedEvasionRating2',None,None),
           ('item_url',essence['item_urls'][0],None,'essence'),('alloy',alloy['source_row_id'],None,None),
           ('page_url','https://poe2db.tw/kr/Body_Armours_dex',None,None),('page_slug','Body_Armours_dex',None,None),
           ('body_ordinary','*','Body_Armours_dex','socketable'),('body_bonded','*','Body_Armours_dex','bonded'),
           ('corruption','CorruptionIncreasedMana1',None,'corrupted'),('empty_category','*','Rings','master'),
           ('no_match','NoSuchStoredModifier999','Rings',None),('filtered_out',idless['source_row_id'],'Rings',None),
           ('invalid_filter','*',None,'CategoryDoesNotExist')]
    checks=[]
    for name,term,page,cat in cases:
        args=['scripts/search_corpus.py',term,'--modifiers','--korean-pages','--limit','1']
        if page is not None:args+=['--page',page]
        if cat is not None:args+=['--category',cat]
        js=run([*args,'--json']);md=run(args);result=json.loads(js);expected=store.search(term,page,cat,1)
        assert result==expected and md.strip()==m.render(expected).strip()
        assert m.LABELS[result['search_status']] in md
        for row in result['results']:
            assert m.escape(row['source_row_id']) in md and 'version_unconfirmed' in md and m.escape(row['source_record']['collected_at']) in md
        (OUT/(name+'.json')).write_text(js,encoding='utf-8');(OUT/(name+'.md')).write_text(md,encoding='utf-8')
        checks.append(dict(case=name,search_status=result['search_status'],total=result['total'],returned=result['returned'],omitted=result['omitted'],diagnostics=len(result['diagnostics']),exit_code=0,body_checked=True))
    # --output 실제 파일 저장 경로도 검사. 새로운 예시 문서만 쓴다.
    out=OUT/'output_option.json'
    run(['scripts/search_corpus.py',idless['source_row_id'],'--modifiers','--korean-pages','--json','--output',str(out)])
    assert m.p.read(out)==store.search(idless['source_row_id'])
    help_text=run(['scripts/search_corpus.py','--help'])
    assert all(option in help_text for option in ['--korean-pages','--page','--category'])
    (OUT/'help.txt').write_text(help_text,encoding='utf-8')
    before=m.p.read(OUT/'regression_before.json');regress=[]
    for old in before:
        output=run(old['command'][4:]);assert json.loads(output)==json.loads(old['stdout'])
        regress.append(dict(command=old['command'],exit_code=0,json_identical=True))
    m.p.save(OUT/'validation.json',dict(status='PASS',counts=store.counts,all_source_row_ids_checked=len(rows),cli_cases=checks,legacy_regressions=regress,
        tests='신규 8개 + 기존 분야 집중 5개 PASS. 손상 CLI는 메모리 격리 후 실제 main() 경로/Markdown/JSON 검사. 실제 subprocess는 정상 저장 입력만 사용.'))
    baseline=ROOT/'research/modifier_normalization_pilot/protected_before.json'
    original=m.p.read(baseline);protection=m.p.read(OUT/'preservation_before.json')
    changed=[k for k,v in original.items() if not (ROOT/k).is_file() or sha(ROOT/k)!=v]
    protected_changed=[k for k,v in protection['files'].items() if not (ROOT/k).is_file() or sha(ROOT/k)!=v]
    unexpected=[k for k in changed if k!='scripts/search_corpus.py']
    m.p.save(OUT/'preservation_after.json',dict(protected_files=len(protection['files']),protected_mismatches=protected_changed,
        historical_baseline_unchanged=sha(baseline)==protection['historical_baseline_sha256'],historical_files=len(original),
        authorized_code_changes=[dict(path=k,before=original[k],after=sha(ROOT/k)) for k in changed if k=='scripts/search_corpus.py'],unexpected_historical_changes=unexpected))
    assert not protected_changed and not unexpected and sha(baseline)==protection['historical_baseline_sha256']
    print('PASS: 실제 CLI 본문·기존 JSON 동일성·보호 해시',flush=True)
if __name__=='__main__':main()
