"""구조별 실제 CLI 출력 검사. 독립 DOM 검사는 verify_base_items.py에서 수행."""
import json,re,subprocess,sys
from base_items import ROOT,DERIVED,load,save
def main():
    index=load(DERIVED/'index.json');out=ROOT/'docs/base_items/evidence/cli';out.mkdir(parents=True,exist_ok=True);commands=[]
    selected=[]
    for cat in ('Wands','Staves','Sceptres','Bows','Body_Armours','Gloves','Helmets','Boots','Rings','Amulets','Belts','Life_Flasks','Charms','Jewels','Relics','Waystones','Tablet'):
        ix=next((p for p in index['pages'] if cat in p['categories'] and p['status']=='base_detail_observed'),None)
        if ix:selected.append((cat,ix['url'],[],ix['record_id'],'found'))
    multi=max(index['pages'],key=lambda p:p['base_expressions']);assert multi['base_expressions']>1
    selected.append(('multiple',multi['url'],[],multi['record_id'],'found'))
    wand=next(p for p in index['pages'] if p['url'].endswith('/Withered_Wand'));p=load(ROOT/wand['path'])
    selected.append(('english',p['repoe_candidates'][0]['raw_value']['name'],[],wand['record_id'],'found'))
    selected.extend([('korean',p['list_cards'][0]['links'][0]['name'],[],wand['record_id'],'found'),('metadata',p['metadata_evidence'][0]['metadata'],[],wand['record_id'],'found'),('source_row',p['list_cards'][0]['source_row_id'],[],wand['record_id'],'found'),('filter',wand['url'],['--base-category','Wands'],wand['record_id'],'found'),('excluded',wand['url'],['--base-category','Rings'],None,'filtered_out'),('invalid',wand['url'],['--base-category','NotAClass'],None,'invalid_filter'),('missing','Metadata/NotInSavedBaseItems',[],None,'not_found')])
    for label,q,extra,rid,status in selected:
        result=None
        for fmt in ('json','md'):
            cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',q,'--base-items','--limit','1',*extra]+(['--json'] if fmt=='json' else [])
            run=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8');assert run.returncode==0,run.stderr
            file=label+'.'+fmt;(out/file).write_text(run.stdout,encoding='utf-8');commands.append({'command':subprocess.list2cmdline(cmd),'exit_code':run.returncode,'output':file})
            if fmt=='json':
                result=json.loads(run.stdout);assert result['status']==status
                if rid:
                    assert any(x['record_id']==rid for x in result['results'])
                    for x in result['results']:
                        original=load(ROOT/next(p['path'] for p in index['pages'] if p['record_id']==x['record_id']))
                        assert {k:v for k,v in x.items() if k!='match_evidence'}==original
                else:assert not result['results']
            else:
                rendered=re.sub(r'\\([\\`*_{}\[\]()#+.!|>~-])',r'\1',run.stdout)
                assert status in rendered and 'version_unconfirmed' in rendered
                for x in result['results']:
                    assert x['record_id'] in rendered and x['source']['local_path'] in rendered
                    for e in x['detail_expressions']:
                        assert e['record_id'] in rendered
                        for key in ('display_properties','wear_requirements','fixed_effects','granted_skills','source_notices','utility_effects'):
                            for b in e['fields'][key]:assert b['text'].replace('\n','<br>') in rendered
    oldcases=[('mace',['목재 곤봉','--mace-bases','--json']),('baseline',['Wooden Club','--dataset','bases']),('modifier',['','--modifiers','--base-id','Metadata/Items/Weapons/OneHandWeapons/OneHandMaces/FourOneHandMace1','--json'])]
    for label,args in oldcases:
        cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',*args,'--limit','1'];run=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8');assert run.returncode==0,run.stderr
        if '--json' in args:assert json.loads(run.stdout)['results']
        else:assert 'Wooden Club' in run.stdout
        (out/(label+'.txt')).write_text(run.stdout,encoding='utf-8');commands.append({'command':subprocess.list2cmdline(cmd),'exit_code':run.returncode,'output':label+'.txt'})
    save(out/'commands.json',{'status':'self_verified_independent_review_pending','commands':commands,'cases':len(selected),'scope':'구조별 출력/Metadata/행ID/필터/표시제한 및 직접 관련 기존 조회'});print('CLI PASS',len(commands))
if __name__=='__main__':main()
