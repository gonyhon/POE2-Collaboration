"""동일 Store의 실제 ko 입력 변경/복원과 출력 일관성 집중 검사."""
import copy
import hashlib
import json
import sys
import unittest
from unittest.mock import patch
import character_lookup as lookup

OUT=lookup.ROOT/'docs/character_lookup/store_refresh'
EID='38389652e0982ab5:effects:24878';PID='38389652e0982ab5:page'
def save(name,value):
    OUT.mkdir(exist_ok=True)
    (OUT/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def evidence(s):
    out={'normal':s.search(EID,extra=0)}
    original=s.ko['effects'];s.ko['effects']=[r for r in original if r['record_id']!=EID]
    out['deleted_id']=s.search(EID,extra=0);out['deleted_name']=s.search('엄청난 역량',extra=0)
    s.ko['effects']=original;out['restored']=s.search(EID,extra=0)
    return out
def normal(s):
    return {q:s.search(q,extra=0) for q in ('엄청난 역량',EID,'Titan','38813','/skillOverrides/390','키타바의 각인')}

class RefreshTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.s=lookup.Store()

    def test_same_store_mutations_and_restore(self):
        s=self.s;original=s.ko['effects'];pages=s.ko['pages'];baseline=s.search(EID,extra=0)
        target=next(r for r in original if r['record_id']==EID)
        for mode in ('delete','both','duplicate','substitute'):
            with self.subTest(mode=mode):
                self.assertEqual(s.search(EID,extra=0),baseline)
                s.ko['effects']=list(original);idx=next(i for i,r in enumerate(original) if r['record_id']==EID)
                if mode in ('delete','both'):del s.ko['effects'][idx]
                elif mode=='duplicate':
                    # 다른 행을 대상의 복제본으로 치환해 개수를 유지한 중복을 만든다.
                    other=next(i for i,r in enumerate(original) if r['record_id']!=EID)
                    s.ko['effects'][other]=copy.deepcopy(target)
                else:
                    other=copy.deepcopy(next(r for r in original if r['record_id']!=EID))
                    other.update(record_id=EID,page_id=PID);s.ko['effects'][idx]=other
                if mode=='both':
                    s.ko['pages']=copy.deepcopy(pages)
                    page=next(p for p in s.ko['pages'] if p['record_id']==PID)
                    page['record_ids']['effects']=[]
                try:
                    if mode in ('duplicate','substitute'):self.assertEqual(len(original),len(s.ko['effects']))
                    for q in (EID,'엄청난 역량'):
                        for limit in (0,1):
                            r=s.search(q,limit=limit,extra=0,class_filter='Warrior')
                            self.assertEqual(r['status'],'linked_with_errors');self.assertTrue(r['diagnostics'])
                            self.assertEqual(r['shown'],limit)
                            if limit:
                                row=r['results'][0];self.assertTrue(row['official']);self.assertEqual(row['poe2db'],[])
                                self.assertEqual(row['poe2db_availability'],'link_validation_failed');self.assertEqual(row['matched_local_records'],[])
                            kinds={i['kind'] for d in r['diagnostics'] for i in d.get('effect_integrity',[])}
                            expected='duplicate_effect' if mode=='duplicate' else 'effect_identity_or_ownership_mismatch' if mode=='substitute' else 'missing_effect'
                            self.assertIn(expected,kinds)
                            if mode in ('delete','both'):
                                missing=next(i['expected'] for d in r['diagnostics'] for i in d['effect_integrity'] if i['kind']=='missing_effect')
                                self.assertEqual((missing['character_start'],missing['kinds'],missing['popup_record_id']),(24878,['implicitMod'],'38389652e0982ab5:popup:24069'))
                        with patch.object(lookup,'store',return_value=s):
                            r=json.loads(lookup.query(q,extra=0,json_output=True))
                            md=lookup.query(q,extra=0,json_output=False)
                        self.assertEqual(r['status'],'linked_with_errors');self.assertIn('효과 완전성',md)
                        self.assertNotIn('### PoE2DB 한국어 상세',md)
                        excluded=s.search(q,class_filter='Monk',extra=0)
                        self.assertEqual(excluded['status'],'filtered_out');self.assertEqual(excluded['diagnostics'],[])
                    absent=s.search('38389652e0982ab5:effects:999999999',extra=0)
                    self.assertEqual(absent['status'],'not_found');self.assertEqual(absent['diagnostics'],[])
                finally:s.ko['effects']=original;s.ko['pages']=pages
                self.assertEqual(s.search(EID,extra=0),baseline)

    def test_current_search_terms_and_owners(self):
        # 이름/로컬 ID 색인 역시 현재 목록을 반영해야 한다.
        s=self.s;original=s.ko['popups'];s.search(EID)
        changed=copy.deepcopy(original)
        popup=next(p for p in changed if p['page_id']==PID)
        popup['names'][0]['text']='격리검색이름'
        s.ko['popups']=changed
        try:self.assertGreater(s.search('격리검색이름')['matched_before_filters'],0)
        finally:s.ko['popups']=original
        self.assertEqual(s.search('격리검색이름')['status'],'not_found')

    def test_normal_output_unchanged(self):
        expected=json.loads((OUT/'normal_before.json').read_text(encoding='utf-8'))
        self.assertEqual(normal(self.s),expected)

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1] in ('before','after'):
        stage=sys.argv[1];s=lookup.Store()
        if stage=='before':
            if (OUT/'before.json').exists():raise SystemExit('기존 재현 기준을 덮어쓰지 않습니다')
            old=json.loads((OUT.parent/'preservation_before.json').read_text(encoding='utf-8'))
            paths=set(old)|{p.relative_to(lookup.ROOT).as_posix() for p in OUT.parent.rglob('*') if p.is_file() and OUT not in p.parents}
            paths.discard('docs/character_lookup/REPORT.md')
            save('protected_before.json',{p:hashlib.sha256((lookup.ROOT/p).read_bytes()).hexdigest() for p in sorted(paths)})
            save('normal_before.json',normal(s))
        save(stage+'.json',evidence(s));print(stage+' 동일 Store 재현 기록 완료')
    else:unittest.main(verbosity=2)
