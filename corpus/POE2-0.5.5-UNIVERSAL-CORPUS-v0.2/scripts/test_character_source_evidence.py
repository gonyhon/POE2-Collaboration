"""임시 원문과 동일 Store를 이용한 식별 근거 부재 회귀 및 증거."""
import copy
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import character_lookup as lookup
from test_character_origin_validation import EID,PID,CORRECT,cli

OUT=lookup.ROOT/'docs/abyssal_supplement/source_evidence'
def save(name,data):
    OUT.mkdir(exist_ok=True)
    (OUT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

class Fixture:
    def __init__(self):
        self.s=lookup.Store();self.page=next(p for p in self.s.ko['pages'] if p['record_id']==PID)
        self.original=copy.deepcopy(self.page)
        self.html=(lookup.ROOT/self.page['provenance']['local_path']).read_text(encoding='utf-8')
        self.tmp=tempfile.TemporaryDirectory(prefix='character_source_evidence_')
        self.link=next(l for l in self.s.ko['official_links'] if l['expression_id']==EID)
    def change(self,mode):
        pos=int(EID.rsplit(':',1)[1]);end=self.html.index('</table>',pos)+len('</table>')
        table=self.html[pos:end]
        if mode=='labels':table=table.replace('>ID<','>XX<').replace('>PassiveSkillsHash<','>XXXXXXXXXXXXXXXXX<')
        else:table=table.replace('<table','<xxxxx',1).replace('</table>','</xxxxx>')
        body=(self.html[:pos]+table+self.html[end:]).encode('utf-8')
        path=Path(self.tmp.name)/f'{mode}.html';path.write_bytes(body)
        self.page['provenance']['local_path']=str(path)
        self.page['source'].update(bytes=len(body),sha256=hashlib.sha256(body).hexdigest())
    def restore(self):self.page.clear();self.page.update(copy.deepcopy(self.original))
    def close(self):self.restore();self.tmp.cleanup()

def reproduce(stage):
    f=Fixture();results={};runs=[]
    try:
        for phase in ('normal','damaged','restored'):
            if phase=='damaged':f.change('labels')
            if phase=='restored':f.restore()
            results[phase]=copy.deepcopy(f.s.search(EID,extra=0))
            for fmt in ('json','md'):
                argv,code,text=cli(f.s,EID,fmt=='json');name=f'{stage}_{phase}.{fmt}'
                (OUT/name).write_text(text,encoding='utf-8')
                runs.append(dict(argv=argv,exit_code=code,output=name))
                assert code==0
                if stage=='after' and phase=='damaged':
                    if fmt=='json':assert json.loads(text)['status']=='link_validation_failed' and not json.loads(text)['results']
                    else:assert PID in text and '연결 검증 실패' in text
        save(stage+'.json',results);save(stage+'_cli.json',runs)
    finally:f.close()

class Tests(unittest.TestCase):
    def test_same_store_missing_source_restore_filters(self):
        f=Fixture();s=f.s
        try:
            normal=copy.deepcopy(s.search(EID,extra=0))
            for mode in ('labels','table'):
                f.change(mode)
                for q in (EID,f.link['ids'][0],f.link['hashes'][0]):
                    for cf in (None,'Witch','Warrior'):
                        for limit in (0,1):
                            r=s.search(q,class_filter=cf,limit=limit,extra=0)
                            # ID/hash에는 공식 레코드 자체의 독립 정확 일치가 있을 수 있다.
                            exact_official=q!=EID and cf!='Warrior'
                            self.assertEqual(r['status'],'linked_with_errors' if exact_official else 'link_validation_failed')
                            self.assertTrue(any(d['record_id']==PID and EID in d.get('search_expression_ids',[]) for d in r['diagnostics']))
                            self.assertTrue(any(d.get('filter_scope')=='unconfirmed' for d in r['diagnostics']))
                            if q==EID:self.assertEqual(r['results'],[])
                            for row in r['results']:
                                self.assertTrue(any(e['matched_owner']==row['record_id'] for e in row['match_evidence']))
                                self.assertEqual(row['matched_local_records'],[])
                            self.assertIn(PID,lookup.markdown(r));self.assertEqual(json.loads(json.dumps(r))['diagnostics'],r['diagnostics'])
                # 명시 pointer의 독립 검색 근거는 그대로 유지한다.
                r=s.search(CORRECT,extra=0);self.assertTrue(any(x['official']['record']['pointer']==CORRECT for x in r['results']))
                f.restore();self.assertEqual(s.search(EID,extra=0),normal)
        finally:f.close()
    def test_hash_only_and_unmatched(self):
        s=lookup.Store();r=s.search('38813',extra=0)
        self.assertEqual(r['status'],'linked')
        self.assertTrue(any(l['status']=='hash_only_match' for x in r['results'] for p in x['poe2db'] for l in p['official_links']))
        l=next(l for l in s.ko['official_links'] if l['status']=='official_target_not_found')
        r=s.search(l['expression_id'],extra=0);self.assertEqual(r['status'],'linked');self.assertFalse(r['diagnostics'])

def main(stage):
    OUT.mkdir(exist_ok=True)
    if stage=='before':
        assert not (OUT/'before.json').exists()
        excluded={'STATUS.md','docs/abyssal_supplement/REPORT.md','scripts/character_lookup.py','scripts/test_character_source_evidence.py'}
        before={p.relative_to(lookup.ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in lookup.ROOT.rglob('*') if p.is_file() and '.git' not in p.parts and '__pycache__' not in p.parts and OUT not in p.parents and p.relative_to(lookup.ROOT).as_posix() not in excluded}
        save('preservation_before.json',before);reproduce(stage)
    elif stage=='audit':
        reproduce('after');runs=[]
        env=dict(os.environ,CHARACTER_TEST_OUTPUT=str(OUT/'effect_cli'));(OUT/'effect_cli').mkdir(exist_ok=True)
        for script in ('test_character_source_evidence.py','test_character_origin_validation.py','test_character_lookup.py','test_character_effect_integrity.py','test_character_store_refresh.py'):
            cmd=[sys.executable,'-X','utf8','-B','scripts/'+script]
            p=subprocess.run(cmd,cwd=lookup.ROOT,env=env,capture_output=True,text=True,encoding='utf-8')
            runs.append(dict(command=cmd,exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr));save('execution.json',runs)
            if p.returncode:raise SystemExit(p.returncode)
        before=json.loads((OUT/'preservation_before.json').read_text(encoding='utf-8'))
        changed=[n for n,h in before.items() if not (lookup.ROOT/n).exists() or hashlib.sha256((lookup.ROOT/n).read_bytes()).hexdigest()!=h]
        save('preservation.json',dict(files=len(before),changed=changed,status='FAIL' if changed else 'PASS'))
        assert not changed
        print('PASS: 집중 회귀 및 보호 해시')

if __name__=='__main__':
    if len(sys.argv)>1:main(sys.argv[1])
    else:unittest.main(verbosity=2)
