"""실제 CLI/validator 실행 기록과 대표 고유 조회 예시 생성."""
import json
import subprocess
import sys
from unique_reference import ROOT,OUT,HUMAN,load,render_group

def main():
    dest=ROOT/'docs/unique_reference';dest.mkdir(parents=True,exist_ok=True)
    commands=[]
    def run(args):
        cmd=[sys.executable,'-X','utf8',*args]
        p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
        commands.append({'command':cmd,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr})
        if p.returncode:raise RuntimeError(p.stdout+p.stderr)
        return p.stdout
    examples=[('weapon','브린핸드의 징표',False,'이름/베이스 분리와 추가 피해의 두 roll 범위'),
        ('weapon_en',"Brynhand's Mark",False,'baseline 영문 검색 후보와 한국어 결과 일치'),
        ('armour','Bramblejack',False,'방어구 조건부 옵션; 기본 방어도 추정 금지'),
        ('jewellery','Astramentis',False,'Implicit과 고유 옵션의 분리'),
        ('cultivated',"Greed's Embrace",False,'같은 페이지/hover의 일반 표현과 Cultivated 추가 조건 분리'),
        ('same_name','Grand Spectrum',True,'baseline 동일명 Ruby/Emerald/Sapphire 별도 보존')]
    md=['# 실제 고유 아이템 조회 예시','','AUDITED_PARTIAL · 문서 수와 게임 아이템 수는 다릅니다.','']
    values={}
    for key,name,baseline,why in examples:
        args=['scripts/search_corpus.py',name,'--uniques']+(['--baseline'] if baseline else [])
        value=run(args+['--json']);(dest/(key+'.json')).write_text(value,encoding='utf-8');values[key]=json.loads(value)
        text=run(args);(dest/(key+'.md')).write_text(text,encoding='utf-8')
        md += [f'- {name}: {why} · [Markdown]({key}.md) · [JSON]({key}.json)']
    assert values['weapon']['results']==values['weapon_en']['results']
    for script in ['validate_snapshot.py','validate_v0_2.py','validate_gems.py','validate_unique_reference.py']:
        run(['scripts/'+script])
    for pattern in ['test_unique_reference.py','test_supported_by_lookup.py','test_gem_reference*.py','test_attribute_requirements.py']:
        run(['-m','unittest','discover','-s','scripts','-p',pattern,'-v'])
    run(['scripts/search_corpus.py','Spark','--gems','--supported-by','--relation-limit','1','--json'])
    run(['scripts/search_corpus.py','스티른의 산','--gems','--supports-skills','--relation-limit','1','--json'])
    # 모든 검사 후에도 원본 hash 및 원문 재추출을 확인한다.
    run(['scripts/validate_unique_reference.py'])
    (dest/'EXAMPLES.md').write_text('\n'.join(md)+'\n',encoding='utf-8')
    (dest/'execution.json').write_text(json.dumps({'status':'PASS','python':sys.executable,'commands':commands},ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'status':'PASS','commands':len(commands),'counts':load(OUT/'reference.json')['counts']},ensure_ascii=False))

if __name__=='__main__':main()
