"""관련 검증·재현성·기존 보호 해시 결과를 기록하는 오프라인 감사."""
import json
import subprocess
import sys
import tempfile
from collections import Counter
import normalize_character as n

DOC=n.ROOT/'docs/character_system'

def preservation():
    results=[]
    for filename in ('preservation_before.json','additional_preservation_before.json'):
        path=n.PROBE/filename; baseline=n.load(path)
        bad=[p for p,h in baseline.items() if not (n.ROOT/p).is_file() or n.digest(n.ROOT/p)!=h]
        results.append(dict(baseline=str(path.relative_to(n.ROOT)),checked=len(baseline),mismatches=bad))
    path=DOC/'source_preservation_before.json'
    if not path.exists():
        # 기존 기준은 덮어쓰지 않는다. 이번에 입력으로 읽은 조사 증거를 추가로 보호한다.
        files=[p for p in n.PROBE.rglob('*') if p.is_file() and p.name!='REPORT.md']
        n.save(path,{p.relative_to(n.ROOT).as_posix():n.digest(p) for p in files})
    baseline=n.load(path)
    bad=[p for p,h in baseline.items() if not (n.ROOT/p).is_file() or n.digest(n.ROOT/p)!=h]
    results.append(dict(baseline=str(path.relative_to(n.ROOT)),checked=len(baseline),mismatches=bad))
    return results

def main():
    before=preservation()
    if any(r['mismatches'] for r in before):raise ValueError('작업 전 기존 보호 기준 불일치')
    execution=[]
    def run(script,*args):
        cmd=[sys.executable,'-X','utf8','-B','scripts/'+script,*map(str,args)]
        p=subprocess.run(cmd,cwd=n.ROOT,capture_output=True,text=True,encoding='utf-8')
        execution.append(dict(command=cmd,exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr))
        n.save(DOC/'execution.json',execution)
        print(script,p.returncode,flush=True)
        if p.returncode:raise ValueError(p.stderr or p.stdout)
    run('validate_character.py')
    run('test_character.py')
    with tempfile.TemporaryDirectory() as tmp:
        run('normalize_character.py','--output',tmp)
        run('validate_character.py','--input',n.Path(tmp)/'normalized.json')
        files=['normalized.json','relations.json','unresolved.json','INDEX.md']
        repeat={f:n.digest(n.OUT/f)==n.digest(n.Path(tmp)/f) for f in files}
    if not all(repeat.values()):raise ValueError('재실행 산출물 차이')
    after=preservation()
    if any(r['mismatches'] for r in after):raise ValueError('보호 파일 변경')
    data,source=n.read_input();v=n.load(n.OUT/'normalized.json')
    overrides=[r for r in v['relations'] if r['kind']=='override']
    report=dict(status='PASS',scope='공식 원본 공통 정규화',source=source,preservation_before=before,preservation_after=after,
        repeat_byte_identical=repeat,records={a:len(x) for a,x in v['records'].items()},relations=len(v['relations']),
        relation_kinds=dict(Counter(r['kind'] for r in v['relations'])),override_pairs=len(overrides),override_containers=v['override_containers'],
        exceptions=dict(Counter(e['kind'] for e in v['exceptions'])),
        unresolved_by_kind=dict(Counter(r['kind'] for r in v['relations'] for side in ('target','original','replacement') if r.get(side,{}).get('status')=='unresolved_reference')),
        unreferenced_overrides=[e['pointer'] for e in v['exceptions'] if e['kind']=='unreferenced_override'],
        unresolved_override_sides=[r for r in overrides if any(r[s]['status']!='resolved_reference' for s in ('original','replacement'))])
    n.save(DOC/'validation.json',report)
    print(json.dumps({k:report[k] for k in ('status','records','override_pairs','exceptions','unresolved_by_kind','repeat_byte_identical')},ensure_ascii=False))

if __name__=='__main__':main()
