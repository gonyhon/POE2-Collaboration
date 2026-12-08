"""정확한 표 후보 검증 수정의 재현·집중 회귀·보존 기록."""
import hashlib
import json
import os
import subprocess
import sys
import character_lookup as lookup
from test_character_origin_validation import OUT,save

def main():
    env=dict(os.environ,CHARACTER_TEST_OUTPUT=str(OUT/'effect_cli'))
    (OUT/'effect_cli').mkdir(exist_ok=True);runs=[]
    for args in (['scripts/test_character_origin_validation.py','after'],['scripts/test_character_origin_validation.py'],
                 ['scripts/test_character_lookup.py'],['scripts/test_character_effect_integrity.py'],['scripts/test_character_store_refresh.py']):
        cmd=[sys.executable,'-X','utf8','-B',*args]
        p=subprocess.run(cmd,cwd=lookup.ROOT,env=env,capture_output=True,text=True,encoding='utf-8')
        runs.append(dict(command=cmd,exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr));save('execution.json',runs)
        if p.returncode:raise SystemExit(p.returncode)
    before=json.loads((OUT/'preservation_before.json').read_text(encoding='utf-8'))
    changed=[name for name,h in before.items() if not (lookup.ROOT/name).exists() or hashlib.sha256((lookup.ROOT/name).read_bytes()).hexdigest()!=h]
    save('preservation.json',dict(files=len(before),changed=changed,status='FAIL' if changed else 'PASS'))
    if changed:raise SystemExit(1)
    print('PASS: 원문 기반 후보·근거 페이지 검증·회귀·보호 해시')
if __name__=='__main__':main()
