"""실제 CLI 예시·회귀 검증 및 보호 해시 보고서 생성. 수집은 수행하지 않는다."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from collect_supported_by import protected
from supported_by_lookup import ROOT, COLLECTION, render

OUT=ROOT/'docs/supported_by_lookup'
def hashes():
    result=protected()
    result.update({p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in COLLECTION.rglob('*') if p.is_file()})
    return result
def save(path,data): path.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')

def run():
    before=json.loads((OUT/'protected_before.json').read_text(encoding='utf-8'))
    if before!=hashes(): raise ValueError('시작 전 보호 해시가 다릅니다.')
    examples=[
        ('spark','Spark',['--supported-by']),
        ('spark_ko','전기불꽃',['--supported-by']),
        ('spark_normal','Spark',['--supported-by','--skill-id','Spark']),
        ('spark_trigger','Spark',['--supported-by','--skill-id','UniqueEarthboundTriggeredSpark']),
        ('meta','Cast on Critical',['--supported-by']),
        ('shield_lineage','Raise Shield',['--supported-by','--support',"Styrn's Mountain"]),
        ('lineage_reverse','스티른의 산',['--supports-skills']),
        ('lineage_shield_reverse',"Styrn's Mountain",['--supports-skills','--skill-id','ShieldBlock']),
        ('firebolt','Firebolt',['--supported-by']),
        ('unleash','Unleash',['--supported-by']),
        ('unleash_reverse','Unleash',['--supports-skills'])]
    commands=[];results={};md=['# 실제 젬 지원 목록 조회 예시','', 'AUDITED_PARTIAL. 아래 개수는 저장된 관계를 실제 CLI로 조회한 결과입니다.','']
    for key,name,args in examples:
        cmd=[sys.executable,'-X','utf8','scripts/search_corpus.py',name,'--gems',*args,'--relation-limit','2','--json']
        process=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
        commands.append({'command':cmd,'exit_code':process.returncode,'stderr':process.stderr})
        if process.returncode: raise RuntimeError(process.stderr)
        (OUT/(key+'.json')).write_text(process.stdout,encoding='utf-8')
        result=json.loads(process.stdout)['supported_by_snapshot'];results[key]=result
        (OUT/(key+'.md')).write_text(render(result),encoding='utf-8')
        md += [f'## {name} — {key}', '', f'전체 {result["total_relations"]}개 / 표시 {result["displayed_relations"]}개 / 생략 {result["omitted_relations"]}개',
               f'[한국어 출력]({key}.md) · [JSON]({key}.json)', '']
    # 실제 텍스트 CLI도 같은 상태를 렌더링하는지 확인한다.
    cmd=[sys.executable,'-X','utf8','scripts/search_corpus.py','Firebolt','--gems','--supported-by','--relation-limit','2']
    p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
    commands.append({'command':cmd,'exit_code':p.returncode,'stderr':p.stderr})
    assert p.returncode==0 and p.stdout.strip()==render(results['firebolt']).strip()
    for pattern in ['test_supported_by_lookup.py','test_gem_reference*.py','test_attribute_requirements.py']:
        cmd=[sys.executable,'-X','utf8','-m','unittest','discover','-s','scripts','-p',pattern,'-v']
        p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
        commands.append({'command':cmd,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr})
        if p.returncode: raise RuntimeError(p.stdout+p.stderr)
    assert results['spark']['pages']==results['spark_ko']['pages']
    forward=[r for p in results['shield_lineage']['pages'] for s in p['sections'] for r in s['relations']]
    reverse={r['relation_id']:r for r in results['lineage_shield_reverse']['relations']}
    assert forward and all(reverse[r['relation_id']]==r for r in forward)
    after=hashes();save(OUT/'protected_after.json',after)
    assert before==after
    save(OUT/'validation.json',{'status':'PASS','project_status':'AUDITED_PARTIAL','python':sys.executable,
        'commands':commands,'protected_files':len(before),'protected_unchanged':before==after,
        'examples':{k:{'total':v['total_relations'],'displayed':v['displayed_relations'],'omitted':v['omitted_relations']} for k,v in results.items()}})
    (OUT/'EXAMPLES.md').write_text('\n'.join(md),encoding='utf-8')
    print(json.dumps({'status':'PASS','commands':len(commands),'protected_files':len(before),'examples':{k:v['total_relations'] for k,v in results.items()}},ensure_ascii=False))

if __name__=='__main__': run()
