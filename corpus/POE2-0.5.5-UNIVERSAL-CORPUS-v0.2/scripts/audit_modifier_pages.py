"""이번 범위의 오프라인 명령·보호 해시·독립 진단 검증 기록."""
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path
import normalize_modifier_pilot as p
import normalize_modifier_pages as n
import validate_modifier_diagnostics as d

OUT=p.ROOT/'docs/modifier_pages'
def run():
    executions=[]
    commands=[['scripts/normalize_modifier_pages.py'],['scripts/validate_modifier_pages.py'],
              ['scripts/validate_modifier_diagnostics.py'],['scripts/test_modifier_pilot.py'],
              ['scripts/test_modifier_pilot_review.py'],['scripts/test_modifier_pages.py']]
    for args in commands:
        cmd=[sys.executable,'-X','utf8','-B',*args]
        done=subprocess.run(cmd,cwd=p.ROOT,capture_output=True,encoding='utf-8')
        executions.append(dict(command=cmd,exit_code=done.returncode,stdout=done.stdout,stderr=done.stderr))
        p.save(OUT/'execution.json',executions)
        print(args[0],done.returncode,flush=True)
        if done.returncode:print(done.stderr,flush=True);return 1
    with tempfile.TemporaryDirectory() as temp:
        cmd=[sys.executable,'-X','utf8','-B','scripts/normalize_modifier_pilot.py','--output-dir',temp]
        done=subprocess.run(cmd,cwd=p.ROOT,capture_output=True,encoding='utf-8')
        executions.append(dict(command=cmd,exit_code=done.returncode,stdout=done.stdout,stderr=done.stderr));p.save(OUT/'execution.json',executions)
        if done.returncode:return 1
        regenerated=p.read(Path(temp)/'pilot.json');stored=p.read(p.OUTPUT/'pilot.json')
        diag=d.validate(regenerated['unresolved'])
        changed=[k for k in stored if stored[k]!=regenerated[k]]
        p.save(OUT/'pilot_comparison.json',dict(changed_fields=changed,independent_diagnostic_check=diag,
            added_diagnostics=[x for x in regenerated['unresolved'] if x not in stored['unresolved']],
            removed_diagnostics=[x for x in stored['unresolved'] if x not in regenerated['unresolved']],
            normal_relationships_unchanged=stored['relationships']==regenerated['relationships']))
    baseline=p.OUTPUT/'protected_before.json';before=p.read(OUT/'preservation_before.json')
    original=p.read(baseline)
    mismatches=lambda records:[k for k,v in records.items() if not (p.ROOT/k).is_file() or n.sha(p.ROOT/k)!=v]
    result=dict(original_baseline_sha256=n.sha(baseline),original_baseline_unchanged=n.sha(baseline)==before['original_baseline_sha256'],
                original_checked=len(original),original_mismatches=mismatches(original),
                supplemental_checked=len(before['supplemental']),supplemental_mismatches=mismatches(before['supplemental']))
    p.save(OUT/'preservation_after.json',result)
    if not result['original_baseline_unchanged'] or result['original_mismatches'] or result['supplemental_mismatches']:return 1
    print('PASS: 보호 해시 및 현재 파일럿 독립 진단',flush=True);return 0
if __name__=='__main__':sys.exit(run())
