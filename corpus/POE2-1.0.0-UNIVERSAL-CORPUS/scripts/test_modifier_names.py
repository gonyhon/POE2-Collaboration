"""원문 이름 Markdown 표시 전수 검사와 CLI·보호 파일 회귀 기록."""
import copy
import html
import json
import subprocess
import sys
from collections import defaultdict
import modifier_reference as m
from unique_details_lookup_audit import hashes

def main():
    store=m.Store(); raw=m.load(m.ROOT/m.PATHS['mods'])
    groups=defaultdict(list); nonempty=0; empty=0; special=0
    for mid,value in raw.items():
        result=store.search(mid); original=copy.deepcopy(result)
        text=m.render(result); name=value.get('name')
        assert result==original
        assert result['results'][0]['value']==value
        line=next(line for line in text.splitlines() if line.startswith('원문 이름: '))
        if name:
            nonempty+=1;groups[name].append(mid)
            assert html.unescape(line[len('원문 이름: '):])==name,(mid,name,line)
            special+=any(not(c.isalnum() or c==' ') for c in name)
        else:
            empty+=1;assert line==m.render_original_name(None)
    fixture=store.search('Strength1')
    for name in ['',None,'*bold* [link](url) <script> & `code` | \\ !\n# heading\r\n끝']:
        isolated=copy.deepcopy(fixture);isolated['results'][0]['value']['name']=name
        text=m.render(isolated);line=next(x for x in text.splitlines() if x.startswith('원문 이름: '))
        if name:
            assert html.unescape(line.removeprefix('원문 이름: '))==name
            assert not any(c in line for c in '*[]<>`|\\\r\n')
        else:assert '표기 없음' in line and 'of the Brute' not in line
    records=[]
    def run(args):
        command=[sys.executable,'-X','utf8','-B']+args
        p=subprocess.run(command,cwd=m.ROOT,capture_output=True,text=True,encoding='utf-8')
        records.append(dict(command=command,exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr))
        assert p.returncode==0,p.stderr
        return p.stdout
    before=m.load(m.DOC/'name_fix_before.json')
    for query in ['Strength1','of the Brute']:
        md=run(['scripts/search_corpus.py',query,'--modifiers','--limit','99999'])
        data=json.loads(run(['scripts/search_corpus.py',query,'--modifiers','--limit','99999','--json']))
        assert '원문 이름: of the Brute' in md and '## Strength1\n' in md
        for entry in data['results']:
            assert m.render_original_name(entry['value'].get('name')) in md
            assert '## '+entry['mod_id']+'\n' in md
        if query=='of the Brute':
            assert set(groups[query])<={e['mod_id'] for e in data['results']}
            (m.DOC/'example_name_search.md').write_text(md,encoding='utf-8')
    current=run(['scripts/search_corpus.py','Strength1','--modifiers','--json'])
    assert current==before[1]['stdout'],'기존 JSON 바이트 차이'
    run(['scripts/test_modifier_reference.py'])
    chosen=m.load(m.DOC/'representatives.json')
    for label,mid in chosen.items():
        md=run(['scripts/search_corpus.py',mid,'--modifiers','--baseline'])
        assert m.render_original_name(raw[mid].get('name')) in md
        (m.DOC/f'example_{label}.md').write_text(md,encoding='utf-8')
    after=hashes();m.save(m.DOC/'name_fix_after_hashes.json',after)
    assert after==m.load(m.DOC/'name_fix_before_hashes.json')
    summary=dict(status='PASS',corpus_status='AUDITED_PARTIAL',mods=len(raw),nonempty_names=nonempty,empty_names=empty,
        special_character_names=special,duplicate_name_groups=sum(len(ids)>1 for ids in groups.values()),
        brute_ids=groups['of the Brute'],commands=len(records),protected_files=len(after),protected_unchanged=True,
        json_stdout_unchanged=True)
    m.save(m.DOC/'name_fix_execution.json',records);m.save(m.DOC/'name_fix_validation.json',summary)
    print(json.dumps(summary,ensure_ascii=False))

if __name__=='__main__':main()
