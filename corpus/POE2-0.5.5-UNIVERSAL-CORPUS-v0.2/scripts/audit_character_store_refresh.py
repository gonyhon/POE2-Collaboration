"""입력 색인 일관성 수정의 기존 집중 검사·정상 CLI·보존 기록."""
import hashlib
import json
import os
import subprocess
import sys
import character_lookup as lookup
from test_character_store_refresh import OUT,save

def main():
    executions=[];env=dict(os.environ,CHARACTER_TEST_OUTPUT=str(OUT/'effect_cli'))
    (OUT/'effect_cli').mkdir(exist_ok=True)
    def run(args):
        cmd=[sys.executable,'-X','utf8','-B',*args]
        p=subprocess.run(cmd,cwd=lookup.ROOT,env=env,capture_output=True,text=True,encoding='utf-8')
        executions.append(dict(command=cmd,exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr))
        save('execution.json',executions)
        if p.returncode:raise SystemExit(p.returncode)
        return p.stdout
    for script in ('test_character_lookup.py','test_character_effect_integrity.py'):
        run(['scripts/'+script])
    normal=[]
    for fmt,name in (('json','cli_clean_0.json'),('markdown','cli_clean_1.md')):
        args=['scripts/search_corpus.py','엄청난 역량','--character','--limit','1','--character-extra-limit','0']
        if fmt=='json':args.append('--json')
        actual=run(args);expected=(OUT.parent/'effect_integrity'/name).read_text(encoding='utf-8')
        if actual!=expected:raise AssertionError('정상 출력 변경: '+fmt)
        normal.append(dict(format=fmt,unchanged=True,sha256=hashlib.sha256(actual.encode()).hexdigest()))
    save('normal_cli_comparison.json',normal)
    before=json.loads((OUT/'protected_before.json').read_text(encoding='utf-8'))
    changed=[p for p,h in before.items() if not (lookup.ROOT/p).is_file() or hashlib.sha256((lookup.ROOT/p).read_bytes()).hexdigest()!=h]
    save('preservation.json',dict(files=len(before),changed=changed,status='FAIL' if changed else 'PASS'))
    if changed:raise SystemExit(1)
    print('PASS: 기존 집중 검사·정상 출력·보호 해시')
if __name__=='__main__':main()
