"""동일 Store의 명시 표 후보 변조와 검색 근거 페이지 검증 회귀."""
import copy
import contextlib
import hashlib
import io
import json
import runpy
import sys
import unittest
from unittest.mock import patch
import character_lookup as lookup

OUT=lookup.ROOT/'docs/abyssal_supplement/origin_validation'
EID='1d53c9402972e0b5:table:25291';PID='1d53c9402972e0b5:page'
CORRECT='/nodes/23710';WRONG='/nodes/60634'
def save(name,data):
    OUT.mkdir(exist_ok=True)
    (OUT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def link(s):return next(x for x in s.ko['official_links'] if x['expression_id']==EID)
def restore(s,original):
    target=link(s);target.clear();target.update(copy.deepcopy(original))
def mutate(s,mode):
    candidate=link(s)['candidates'][0]
    if mode in ('record_id','both'):candidate['record_id']=lookup.official.rid(WRONG)
    if mode in ('pointer','both'):candidate['pointer']=WRONG
def cli(s,q,json_output=True):
    argv=['scripts/search_corpus.py',q,'--character','--limit','1','--character-extra-limit','0']
    if json_output:argv.append('--json')
    stream=io.StringIO();exit_code=0
    with patch.object(lookup,'store',return_value=s),patch.object(sys,'argv',argv),contextlib.redirect_stdout(stream):
        try:runpy.run_path(str(lookup.ROOT/'scripts/search_corpus.py'),run_name='__main__')
        except SystemExit as e:exit_code=e.code or 0
    return argv,exit_code,stream.getvalue()
def reproduce(stage):
    s=lookup.Store();original=copy.deepcopy(link(s));out={};runs=[]
    for phase in ('normal','damaged','restored'):
        if phase=='damaged':mutate(s,'record_id')
        if phase=='restored':restore(s,original)
        out[phase]=s.search(EID,extra=0)
        for fmt in ('json','md'):
            argv,code,text=cli(s,EID,fmt=='json')
            filename=stage+'_'+phase+'.'+fmt;(OUT/filename).write_text(text,encoding='utf-8')
            runs.append(dict(argv=argv,exit_code=code,output=filename))
    save(stage+'.json',out);save(stage+'_cli.json',runs)

class OriginTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.s=lookup.Store()
    def test_mutations_filters_limits_and_restore(self):
        s=self.s;original=copy.deepcopy(link(s));queries=(EID,original['ids'][0],original['hashes'][0])
        normal={q:s.search(q,extra=0) for q in queries}
        for mode in ('record_id','both','pointer'):
            with self.subTest(mode=mode):
                mutate(s,mode)
                try:
                    for q in queries:
                        for limit in (0,1):
                            r=s.search(q,class_filter='Witch',limit=limit,extra=0)
                            self.assertEqual(r['status'],'linked_with_errors');self.assertEqual(r['shown'],limit)
                            self.assertTrue(any(d['record_id']==PID for d in r['diagnostics']))
                            self.assertNotIn(lookup.official.rid(WRONG),[x['record_id'] for x in r['results']])
                            if limit:
                                row=r['results'][0];self.assertEqual(row['official']['record']['pointer'],CORRECT)
                                self.assertEqual(row['poe2db'],[]);self.assertEqual(row['poe2db_availability'],'link_validation_failed')
                                self.assertEqual(row['matched_local_records'],[])
                                self.assertTrue(any(e['matched_owner']==PID and EID in e.get('source_expression_ids',[]) for e in row['match_evidence']))
                            md=lookup.markdown(r);self.assertIn(PID,md);self.assertIn('연결 오류',md)
                            self.assertEqual(json.loads(json.dumps(r))['diagnostics'],r['diagnostics'])
                        outside=s.search(q,class_filter='Warrior',extra=0)
                        self.assertEqual(outside['status'],'filtered_out');self.assertEqual(outside['diagnostics'],[])
                        with patch.object(lookup,'store',return_value=s):
                            obj=json.loads(lookup.query(q,extra=0,json_output=True));md=lookup.query(q,extra=0)
                        self.assertEqual(obj['status'],'linked_with_errors');self.assertIn(PID,md)
                        self.assertTrue(all(x['record_id']!=lookup.official.rid(WRONG) for x in obj['results']))
                    # 조회가 저장 연결을 조용히 고치지 않았는지도 확인한다.
                    if mode in ('record_id','both'):self.assertEqual(link(s)['candidates'][0]['record_id'],lookup.official.rid(WRONG))
                finally:restore(s,original)
                for q in queries:self.assertEqual(s.search(q,extra=0),normal[q])
    def test_no_independent_official_and_existing_cases(self):
        s=self.s
        unmatched=next(l for l in s.ko['official_links'] if l['status']=='official_target_not_found')
        r=s.search(unmatched['expression_id'],extra=0);self.assertEqual(r['status'],'linked');self.assertTrue(all(x['official'] is None for x in r['results']))
        original=copy.deepcopy(unmatched)
        unmatched['candidates']=[copy.deepcopy(link(s)['candidates'][0])]
        try:
            r=s.search(unmatched['expression_id'],extra=0);self.assertEqual(r['status'],'link_validation_failed');self.assertEqual(r['results'],[]);self.assertTrue(r['diagnostics'])
        finally:unmatched.clear();unmatched.update(original)
        r=s.search('https://poe2db.tw/kr/Curse_Area',extra=0)
        self.assertEqual(r['status'],'linked');self.assertGreater(len(r['results']),1)
        for row in r['results']:
            for p in row['poe2db']:self.assertEqual(p['expression_popup_binding'],'page_candidates_unconfirmed');self.assertEqual(p['main_effects'],[])

    def test_precise_multiple_identifier_spaces(self):
        base=self.s;off=copy.deepcopy(base.off);pinned=copy.deepcopy(base.pinned);ko=dict(base.ko)
        source=next(r for r in off['records']['nodes'] if r['pointer']==CORRECT)
        second=copy.deepcopy(source);second['pointer']='/skillOverrides/23710';second['record_id']=lookup.official.rid(second['pointer'])
        off['records']['skillOverrides'].append(second);pinned['skillOverrides']['23710']=copy.deepcopy(second['raw'])
        ko['official_links']=[copy.deepcopy(l) if l['expression_id']==EID else l for l in base.ko['official_links']]
        l=next(l for l in ko['official_links'] if l['expression_id']==EID)
        ca=copy.deepcopy(l['candidates'][0]);ca.update(pointer=second['pointer'],record_id=second['record_id'],area='skillOverrides')
        l['candidates'].append(ca);l['status']='multiple_candidates';l['candidate_space']='multiple_spaces'
        s=lookup.Store(off,ko,pinned);r=s.search(EID,extra=0)
        self.assertEqual(r['status'],'linked');self.assertEqual(r['diagnostics'],[])
        self.assertEqual({x['official']['record']['pointer'] for x in r['results']},{CORRECT,second['pointer']})
        self.assertTrue(all(x['poe2db'][0]['official_links'][0]['status']=='multiple_candidates' for x in r['results']))

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1] in ('before','after'):
        stage=sys.argv[1];OUT.mkdir(exist_ok=True)
        if stage=='before':
            if (OUT/'before.json').exists():raise SystemExit('기존 수정 전 증거 덮어쓰기 금지')
            allowed={'STATUS.md','docs/abyssal_supplement/REPORT.md','scripts/character_lookup.py'}
            if not (OUT/'preservation_before.json').exists():save('preservation_before.json',{p.relative_to(lookup.ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in lookup.ROOT.rglob('*') if p.is_file() and not any(x in p.parts for x in ('.git','__pycache__')) and p.relative_to(lookup.ROOT).as_posix() not in allowed and OUT not in p.parents and p.name!='test_character_origin_validation.py'})
        reproduce(stage);print(stage+' 동일 Store 반환/CLI 기록 완료')
    else:unittest.main(verbosity=2)
