"""단계별 검증 명령·재실행 동일성·보호 파일 결과 기록. 웹 요청 없음."""
import json
import subprocess
import sys
import tempfile
import collect_ascendancy_details as c
import normalize_ascendancy_details as n

DOC=c.ROOT/'docs/ascendancy_details'
def main():
    log=[]
    def run(script,*args):
        cmd=[sys.executable,'-X','utf8','-B','scripts/'+script,*map(str,args)]
        p=subprocess.run(cmd,cwd=c.ROOT,capture_output=True,text=True,encoding='utf-8')
        log.append(dict(command=cmd,exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr));c.save(DOC/'execution.json',log)
        print(script,p.returncode,flush=True)
        if p.returncode:raise SystemExit(p.returncode)
    run('test_ascendancy_details.py');run('test_ascendancy_review.py')
    run('verify_ascendancy_details.py','--output',DOC/'legacy_validation.json')
    run('validate_ascendancy_normalized.py','--output',DOC/'validation.json')
    run('test_ascendancy_normalized.py')
    with tempfile.TemporaryDirectory() as tmp:
        run('normalize_ascendancy_details.py','--output',tmp)
        run('validate_ascendancy_normalized.py','--input',c.Path(tmp)/'normalized.json')
        repeats={name:c.sha(n.OUT/name)==c.sha(c.Path(tmp)/name) for name in ('normalized.json','index.json','official_links.json','unresolved.json','INDEX.md')}
        if not all(repeats.values()):raise ValueError('재실행 결과 불일치')
    protected=c.load(DOC/'preservation_before.json');bad=[p for p,h in protected.items() if not (c.ROOT/p).is_file() or c.sha(c.ROOT/p)!=h]
    if bad:raise ValueError('보호 파일 변경: '+str(bad[:5]))
    c.save(DOC/'audit.json',dict(status='PASS',protected_files=len(protected),changed=bad,repeat_byte_identical=repeats,
        stage_order='기존 8개+신규 변조 검사 통과 후 별도 정규화; 감사에서 두 검증기 재확인'))
    print(json.dumps(dict(status='PASS',protected_files=len(protected),changed=bad,repeat_byte_identical=repeats),ensure_ascii=False))

if __name__=='__main__':main()
