"""대표 조사 HTML의 근거 위치를 정리한다. 네트워크 요청 없음."""
from datetime import datetime,timezone
import json
import subprocess
import sys
from probe_unique_details import ROOT,OUT,DOM,load,save,sha,inspect,protected

def main():
    manifest=load(OUT/'manifest.json');pages=[]
    local_bases=load(ROOT/'raw/repoe/base_items.min.json')
    for record in manifest['records']:
        if record['response_status']!=200:continue
        html=(ROOT/record['path']).read_text(encoding='utf-8');d=DOM(html).root
        evidence=inspect(html);trade=[]
        for n in d.walk():
            if n.tag=='pre' or 'white-space-collapse' in n.a.get('style',''):
                try:
                    value=json.loads(n.text())
                    if isinstance(value,dict) and 'properties' in value:trade.append({'line':n.line,'value':value,'role':'embedded_item_example_not_canonical'})
                except ValueError:pass
        for i,p in enumerate(evidence['popups']):p['ordinal']=i
        metadata=[p for p in evidence['table_pairs'] if p['key']=='Type' and p['value'].startswith('Metadata/')]
        evidence.update(source=record,embedded_item_examples=trade,
            base_metadata_local_exact_match=[{'type':m['value'],'found_in_local_repoe_keys':m['value'] in local_bases} for m in metadata])
        save(OUT/'inspection'/(sha(record['requested_url'].encode())+'.json'),evidence)
        pages.append({'source':record,'popup_count':len(evidence['popups']),'popups':[{'ordinal':p['ordinal'],'line':p['line'],'class':p['class'],'text':p['text']} for p in evidence['popups']],
            'metadata_types':metadata,'identity_rows':[p for p in evidence['table_pairs'] if p['key'] in ['Id','UniqueId','ItemType']],
            'base_links':[p for p in evidence['table_pairs'] if p['key']=='BaseType'],
            'version_mentions':[p for p in evidence['table_pairs'] if p['key']=='Release Version'],
            'embedded_item_examples':trade})
    save(OUT/'evidence.json',pages)
    p=subprocess.run([sys.executable,'-X','utf8','scripts/search_corpus.py','--help'],cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
    assert p.returncode==0 and '젬 조회 결과' not in p.stdout and '조회 결과 JSON 출력' in p.stdout and '조회 결과를 UTF-8 파일로 저장' in p.stdout
    (OUT/'cli_help.txt').write_text(p.stdout,encoding='utf-8')
    candidates=load(OUT/'collection_candidates.json')
    refs=load(ROOT/'derived/unique_reference/reference.json')
    checks={'protected_unchanged':protected()==load(OUT/'protected_before.json'),
        'html_hashes_match':all(sha((ROOT/r['path']).read_bytes())==r['sha256'] for r in manifest['records']),
        'candidate_source_rows_complete':sorted(x for c in candidates['pages'] for x in c['source_rows'])==sorted(r['row_id'] for r in refs['rows']),
        'candidate_urls_unique':len({c['page_url'] for c in candidates['pages']})==len(candidates['pages']),
        'help_exit_code':p.returncode}
    save(OUT/'validation.json',{'status':'PASS' if all(v for k,v in checks.items() if k!='help_exit_code') else 'FAIL',
        'checks':checks,'python':sys.executable,'command':[sys.executable,'-X','utf8','scripts/analyze_unique_probe.py'],
        'protected_files':len(load(OUT/'protected_before.json')),'response_count':len(manifest['records']),
        'successful_html':len(pages),'candidate_pages':candidates['page_count']})
    print(json.dumps({'checks':checks,'pages':[(p['source']['requested_url'],p['popup_count'],len(p['metadata_types']),len(p['embedded_item_examples'])) for p in pages]},ensure_ascii=False))

if __name__=='__main__':main()
