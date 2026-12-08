"""상세 조회 실제 CLI와 기존 회귀를 실행하고 별도 문서에 기록한다."""
import json,subprocess,sys
from unique_details_lookup_audit import ROOT,AUDIT,save,hashes

def main():
    logs=[]
    def run(args,expected=0):
        command=[sys.executable,'-X','utf8']+args
        p=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
        logs.append({'command':command,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr})
        save('execution.json',logs)
        print(args,p.returncode,flush=True)
        assert p.returncode==expected
        return p.stdout
    for pattern in ['test_unique_details_lookup.py','test_unique_reference.py','test_gem_reference*.py','test_attribute_requirements.py','test_supported_by_lookup.py']:
        run(['-m','unittest','discover','-s','scripts','-p',pattern,'-v'])
    for script in ['validate_snapshot.py','validate_v0_2.py','validate_gems.py']:
        run(['scripts/'+script])
    names=['Brynhand',"Greed's Embrace",'Astramentis','Grand Spectrum','Melting Maelstrom','Seeing Stars']
    for i,name in enumerate(names):
        md=run(['scripts/search_corpus.py',name,'--uniques','--details'])
        (AUDIT/f'example_{i+1}.md').write_text(md,encoding='utf-8')
        raw=run(['scripts/search_corpus.py',name,'--uniques','--details','--json','--baseline'])
        obj=json.loads(raw);assert obj['results'] and 'baseline_0_5' in obj
        save(f'example_{i+1}.json',obj)
    for name in ['브린핸드의 징표','weapon:0','dd49a4ec0f787cb249cf','dd49a4ec0f787cb2:popup:0']:
        value=json.loads(run(['scripts/search_corpus.py',name,'--uniques','--details','--json']))
        assert value['results'][0]['current_snapshot']['group_id']=='dd49a4ec0f787cb249cf'
    run(['scripts/search_corpus.py','Spark','--gems','--json'])
    run(['scripts/search_corpus.py','Spark','--gems','--supported-by','--json'])
    run(['scripts/search_corpus.py','Spark','--details'],2)
    # 기존 고유 validator의 순수 검사만 사용한다. 과거 해시 기준/validation.json을 덮어쓰지 않는다.
    from unique_reference import load,OUT,build_reference
    from validate_unique_reference import check
    ref=load(OUT/'reference.json');assert not check(ref) and ref==build_reference()
    before=load(AUDIT/'protected_before.json');after=hashes();save('protected_after.json',after)
    assert before==after
    save('validation.json',{'status':'PASS','commands':len(logs),'protected_files':len(before),'protected_unchanged':True,'unique_read_only_validation':'PASS','python':sys.executable})
    print('최종 검증 PASS',flush=True)
if __name__=='__main__':main()
