"""효과 누락·치환·참조·조회 상태만 검사하는 격리 회귀. 웹/원본 쓰기 없음."""
import copy
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import unittest
from unittest.mock import patch
import character_lookup as lookup

EID='38389652e0982ab5:effects:24878'
PID='38389652e0982ab5:page'
OUT=Path(os.environ.get('CHARACTER_TEST_OUTPUT',lookup.ROOT/'docs/character_lookup/effect_integrity'))

def broken(base,mode):
    ko=dict(base.ko);ko['pages']=copy.deepcopy(base.ko['pages'])
    for a in ('effects','other_effect_blocks'):ko[a]=list(base.ko[a])
    victim=next(r for r in ko['effects'] if r['record_id']==EID);area='effects'
    if mode=='duplicate':
        counts=lookup.Counter(r['page_id'] for r in ko['effects'])
        victim=next(r for r in ko['effects'] if counts[r['page_id']]>1)
    if mode in ('additional','context'):
        ctx='embedded_additional_popup' if mode=='additional' else 'page_context'
        area=next(a for a in ('effects','other_effect_blocks') if any(r['context']==ctx for r in ko[a]))
        victim=next(r for r in ko[area] if r['context']==ctx)
    ids={victim['record_id']}
    if mode=='all':ids={r['record_id'] for r in ko['effects'] if r['page_id']==PID and r['context']=='main_ascendancy_popup'}
    ko[area]=[r for r in ko[area] if r['record_id'] not in ids]
    if mode=='duplicate':
        replacement=next(r for r in ko[area] if r['page_id']==victim['page_id'])
        ko[area].append(copy.deepcopy(replacement))
    if mode=='replace':
        replacement=copy.deepcopy(next(r for r in ko[area] if r['record_id']!=EID))
        replacement.update(record_id=EID,page_id=PID)
        ko[area].append(replacement)
    if mode=='both':
        page=next(p for p in ko['pages'] if p['record_id']==PID)
        page['record_ids'][area]=[x for x in page['record_ids'][area] if x not in ids]
    return lookup.Store(base.off,ko,base.pinned),victim

class EffectTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.base=lookup.Store()

    def assert_damage(self,s,q,pid):
        r=s.search(q,extra=0)
        self.assertIn(r['status'],('linked_with_errors','link_validation_failed'))
        self.assertTrue(any(d['record_id']==pid and d.get('effect_integrity') for d in r['diagnostics']))
        self.assertTrue(all(p['page_id']!=pid for row in r['results'] for p in row['poe2db']))
        self.assertIn('효과 완전성',lookup.markdown(r))
        self.assertEqual(json.loads(json.dumps(r,ensure_ascii=False))['diagnostics'],r['diagnostics'])
        return r

    def test_main_missing_all_and_references(self):
        for mode in ('one','all','both'):
            with self.subTest(mode=mode):
                s,_=broken(self.base,mode)
                for q in ('엄청난 역량',EID):
                    r=self.assert_damage(s,q,PID)
                    self.assertEqual(r['status'],'linked_with_errors')
                    self.assertTrue(r['results'][0]['official'])
                    self.assertEqual(r['results'][0]['poe2db_availability'],'link_validation_failed')
                    self.assertEqual(r['results'][0]['matched_local_records'],[])
                    issues=[x for d in r['diagnostics'] for x in d['effect_integrity']]
                    self.assertTrue(any(x['kind']=='missing_effect' and x['expected']['record_id']==EID for x in issues))

    def test_equal_counts_duplicate_and_substitution(self):
        for mode,kind in (('duplicate','duplicate_effect'),('replace','effect_identity_or_ownership_mismatch')):
            s,v=broken(self.base,mode)
            self.assertEqual(len(s.ko['effects']),len(self.base.ko['effects']))
            r=self.assert_damage(s,v['record_id'],v['page_id'])
            self.assertTrue(any(x['kind']==kind for d in r['diagnostics'] for x in d['effect_integrity']))

    def test_additional_context_and_no_effect_expression(self):
        for mode in ('additional','context'):
            s,v=broken(self.base,mode);self.assert_damage(s,v['record_id'],v['page_id'])
        # 효과가 없는 Attr 표현과 본 팝업의 원문 fixture는 정상 빈 집합이다.
        html='<div class="newItemPopup ascendancyPassivePopup"><span>이름</span></div><table></table>'
        dom=lookup.AuditHTML(html);tables=[(html.index('<table>'),[])]
        expected=lookup.expected_effects(dom,'fixture',tables)
        self.assertEqual(expected,dict(effects=[],other_effect_blocks=[]))
        lookup.check_effects(dict(record_ids=dict(effects=[],other_effect_blocks=[])),dict(effects=[],other_effect_blocks=[]),expected)

    def test_filter_limit_cache_and_mixed(self):
        s,_=broken(self.base,'both')
        for q in ('엄청난 역량',EID):
            r=s.search(q,class_filter='Monk');self.assertEqual(r['status'],'filtered_out');self.assertEqual(r['diagnostics'],[])
            r=s.search(q,class_filter='Warrior',limit=1,extra=0);self.assertEqual(r['status'],'linked_with_errors')
        with patch.object(lookup,'AuditHTML',wraps=lookup.AuditHTML) as parse:
            s.search(EID,extra=0);self.assertEqual(parse.call_count,1)
            s.search(EID,extra=0);self.assertEqual(parse.call_count,2)
        with patch.object(s,'source_page',wraps=s.source_page) as source:
            r=s.search('*',limit=1,extra=0)
            self.assertEqual(r['shown'],1);self.assertGreater(r['omitted'],0)
            self.assertTrue(any(d['record_id']==PID for d in r['diagnostics']))
            self.assertEqual(sum(c.args==(PID,) for c in source.call_args_list),1)
        # 이전 정상 PASS 캐시가 같은 Store의 이후 손상을 가리지 않는다.
        clean=self.base;clean.search(EID);original=clean.ko['effects']
        clean.ko['effects']=[r for r in original if r['record_id']!=EID]
        try:self.assert_damage(clean,EID,PID)
        finally:clean.ko['effects']=original

    def test_actual_cli_json_markdown(self):
        entries=[]
        for mode,q in (('clean','엄청난 역량'),('one','엄청난 역량'),('one',EID),('both',EID),('both','*'),('filtered',EID)):
            for fmt in ('json','markdown'):
                cmd=[sys.executable,'-X','utf8','-B',__file__,'--cli-case',mode,q,fmt]
                p=subprocess.run(cmd,cwd=lookup.ROOT,capture_output=True,text=True,encoding='utf-8')
                self.assertEqual(p.returncode,0,p.stderr)
                name=f'cli_{mode}_{len(entries)}.{"json" if fmt=="json" else "md"}'
                OUT.mkdir(exist_ok=True);(OUT/name).write_text(p.stdout,encoding='utf-8')
                entries.append(dict(command=cmd,exit_code=p.returncode,stdout_file=name,stderr=p.stderr))
                (OUT/'cli_execution.json').write_text(json.dumps(entries,ensure_ascii=False,indent=2),encoding='utf-8')
                if fmt=='json':
                    r=json.loads(p.stdout)
                    self.assertEqual(r['status'],'linked' if mode=='clean' else 'filtered_out' if mode=='filtered' else 'linked_with_errors')
                    if mode not in ('clean','filtered'):
                        self.assertTrue(r['diagnostics']);self.assertTrue(all(p['page_id']!=PID for row in r['results'] for p in row['poe2db']))
                        if q!='*':self.assertEqual(r['results'][0]['poe2db_availability'],'link_validation_failed')
                elif mode not in ('clean','filtered'):
                    self.assertIn('효과 완전성',p.stdout);self.assertIn('missing_effect',p.stdout)
                    if q!='*':self.assertNotIn('### PoE2DB 한국어 상세',p.stdout)
                elif mode=='filtered':self.assertIn('현재 필터에 해당하는 결과 없음',p.stdout)
                else:self.assertIn('본 전직 효과',p.stdout)

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='--cli-case':
        mode,q,fmt=sys.argv[2:];base=lookup.Store();s=base if mode=='clean' else broken(base,'both' if mode=='filtered' else mode)[0]
        lookup.store=lambda:s
        sys.argv=['scripts/search_corpus.py',q,'--character','--limit','1','--character-extra-limit','0']
        if fmt=='json':sys.argv.append('--json')
        if mode=='filtered':sys.argv+=['--character-class','Monk']
        runpy.run_path(str(lookup.ROOT/'scripts/search_corpus.py'),run_name='__main__')
    else:unittest.main(verbosity=2)
