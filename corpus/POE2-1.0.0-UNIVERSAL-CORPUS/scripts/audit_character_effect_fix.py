"""효과 완전성 결함의 격리 재현·집중 실행 기록. 원본은 수정하지 않는다."""
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import character_lookup as lookup

OUT=lookup.ROOT/'docs/character_lookup/effect_integrity'
EID='38389652e0982ab5:effects:24878'
def save(name,value):
    OUT.mkdir(exist_ok=True)
    (OUT/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def reproduce():
    s=lookup.Store();ko=dict(s.ko)
    ko['effects']=[r for r in ko['effects'] if r['record_id']!=EID]
    broken=lookup.Store(s.off,ko,s.pinned)
    return {q:broken.search(q,extra=0) for q in ('엄청난 역량',EID)}
def main():
    if sys.argv[1]=='before':
        # 새 작업 기준은 기존 보호 기준 자체도 보호하며 덮어쓰지 않는다.
        old=json.loads((OUT.parent/'preservation_before.json').read_text(encoding='utf-8'))
        paths=set(old)|{p.relative_to(lookup.ROOT).as_posix() for p in OUT.parent.iterdir() if p.is_file()}
        paths.discard('docs/character_lookup/REPORT.md')
        save('protected_before.json',{p:digest(lookup.ROOT/p) for p in sorted(paths)})
        save('before.json',reproduce())
        print('격리 재현 기록 완료');return
    save('after.json',reproduce())
    entries=[]
    for args in (['scripts/test_character_lookup.py'],['scripts/test_character_effect_integrity.py']):
        cmd=[sys.executable,'-X','utf8','-B',*args]
        p=subprocess.run(cmd,cwd=lookup.ROOT,capture_output=True,text=True,encoding='utf-8')
        entries.append(dict(command=cmd,exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr))
        save('execution.json',entries)
        if p.returncode:raise SystemExit(p.returncode)
    before=json.loads((OUT/'protected_before.json').read_text(encoding='utf-8'))
    changed=[p for p,h in before.items() if not (lookup.ROOT/p).is_file() or digest(lookup.ROOT/p)!=h]
    save('preservation.json',dict(files=len(before),changed=changed,status='FAIL' if changed else 'PASS'))
    if changed:raise SystemExit(1)
    print('PASS: 집중 테스트와 보호 해시 확인')
if __name__=='__main__':main()
