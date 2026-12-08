"""Modifiers 실제 CLI·회귀 및 보호 해시 검증 기록."""
import json,subprocess,sys
from modifier_reference import ROOT,DOC,OUT,load,save,stored
from unique_details_lookup_audit import hashes

def main():
    records=[]
    def run(args,expected=0):
        command=[sys.executable,'-X','utf8','-B']+args
        p=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
        records.append({'command':command,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr});save(DOC/'execution.json',records)
        print(args,p.returncode,flush=True);assert p.returncode==expected,p.stderr
        return p.stdout
    run(['scripts/test_modifier_reference.py'])
    chosen=load(DOC/'representatives.json')
    for label,mid in chosen.items():
        for fmt in ['md','json']:
            text=run(['scripts/search_corpus.py',mid,'--modifiers','--baseline']+(['--json'] if fmt=='json' else []))
            (DOC/f'example_{label}.{fmt}').write_text(text,encoding='utf-8')
    data,index=stored();bid=next(iter(index['base_relations']))
    for query,args,status in [('Strength1',['--generation-type','prefix'],'filtered_out'),('no_such_mod_abc',[],'not_found'),('*',['--base-id',bid],'linked'),('*',['--item-class','LifeFlask'],'linked'),('additional_strength',['--domain','item'],'linked')]:
        result=json.loads(run(['scripts/search_corpus.py',query,'--modifiers','--json','--limit','1']+args));assert result['search_status']==status
    for q,args in [('Spark',['--gems']),('Spark',['--gems','--supported-by']),('Brynhand',['--uniques']),('Grand Spectrum',['--uniques','--details','--baseline'])]:
        value=json.loads(run(['scripts/search_corpus.py',q,'--json']+args));assert value
    run(['scripts/search_corpus.py','Strength1','--modifiers','--gems'],2)
    for script in ['validate_snapshot.py','validate_v0_2.py','validate_gems.py']:run(['scripts/'+script])
    before=load(DOC/'protected_before.json');after={k:v for k,v in hashes().items() if not k.startswith('derived/modifier_reference/')};save(DOC/'protected_after.json',after);assert before==after
    save(DOC/'validation.json',{'status':'PASS','python':sys.executable,'commands':len(records),'protected_files':len(before),'protected_unchanged':True,'counts':data['counts']})
    print('최종 검증 PASS',flush=True)
if __name__=='__main__':main()
