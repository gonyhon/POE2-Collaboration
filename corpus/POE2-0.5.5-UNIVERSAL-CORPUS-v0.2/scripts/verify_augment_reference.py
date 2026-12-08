"""저장 augment의 전수 원문 보존 및 대표 실제 CLI 확인. 새 수집/DB 쓰기 없음."""
import collections
import contextlib
import hashlib
import io
import json
import subprocess
import sys
from augment_reference import ROOT, OUTPUT, load, save, build, pointer, search

def main():
    out=ROOT/'docs/augment_reference/evidence';out.mkdir(parents=True,exist_ok=True)
    data=load(OUTPUT);original=load(ROOT/'research/modifier_source_probe/sources/a17f3a4f283e71aa.bin')
    bases=load(ROOT/'raw/repoe/base_items.min.json');pilot=load(ROOT/'research/modifier_normalization_pilot/pilot.json')
    pages=load(ROOT/'derived/modifier_pages/normalized.json')
    rows={r['source_row_id']:r for r in pages['rows']}
    assert len(data['records'])==len(original)
    assert len({r['metadata'] for r in data['records']})==len(original)
    assert {r['metadata']:r['raw_value'] for r in data['records']}==original
    # 한국어 URL→Type 근거와 class 원문 행으로 별도의 예상 대응 집합 구성.
    page_metadata={p['url']:{x['metadata'] for x in p['metadata_rows']} for p in pilot['item_pages'] if '/kr/' in p['url']}
    for page in pilot['item_pages']:
        if '/kr/' not in page['url'] or not any(x['metadata'] in original for x in page['metadata_rows']):continue
        source=data['sources']['pilot:'+page['source']['source_id']]
        html=(ROOT/source['local_path']).read_text(encoding='utf-8')
        for row in page['metadata_rows']:
            assert html[row['character_start']:row['character_end']]==row['html']
            assert row['metadata'] in row['html'] and row['cells'][0]=='Type'
    expected_ko=collections.defaultdict(set)
    for row in pages['rows']:
        if row['category'] not in ('socketable','bonded'):continue
        for a in row['identification']['name_links']:
            for mid in page_metadata.get(a['url'],set()):
                if mid in original:expected_ko[mid].add(row['source_row_id'])
    present_channels=0;only_stats=[];target_types=collections.Counter()
    for record in data['records']:
        mid=record['metadata'];raw=original[mid]
        assert record['source']['json_pointer']==pointer(mid)
        assert [c['category'] for c in record['categories']]==list(raw['categories'])
        assert [n['value'] for n in record['names'] if n['language']=='en']==[bases[mid]['name']]
        assert {r['source_row_id'] for r in record['korean']['rows']}==expected_ko[mid]
        for ko in record['korean']['rows']:
            assert ko['raw_value']==rows[ko['source_row_id']]['raw_value']
            assert ko['source']==rows[ko['source_row_id']]['source']
            assert ko['sentence_stat_mapping']=='unconfirmed'
            for p in ko['metadata_evidence']:assert mid in page_metadata[p['url']]
        for c in record['categories']:
            cat=raw['categories'][c['category']];assert c['raw_value']==cat
            assert c['target']==cat.get('target') and type(c['target']) is type(cat.get('target'))
            target_types[type(c['target']).__name__]+=1
            for ch in c['channels']:
                prefix='' if ch['channel']=='ordinary' else 'bonded_'
                for key in ('stats','stat_text'):
                    assert ch[key]==cat.get(prefix+key)
                    assert (ch[key+'_state']=='field_absent')==((prefix+key) not in cat)
                assert ch['raw_numeric_values_status']=='field_absent'
                if prefix+'stats' in cat or prefix+'stat_text' in cat:present_channels+=1
                if cat.get(prefix+'stats') and not cat.get(prefix+'stat_text'):only_stats.append((mid,c['category'],ch['channel']))
    before=hashlib.sha256(OUTPUT.read_bytes()).hexdigest()
    # 대표 한국어 행은 정규화 복사본뿐 아니라 저장 HTML의 내장 JSON과 대조.
    from normalize_modifier_pilot import extract_views
    parsed={}; representative_rows=[]
    for record in data['records']:
        seen=set()
        for ko in record['korean']['rows']:
            if ko['effect_channel'] in seen:continue
            seen.add(ko['effect_channel']);src=ko['source'];path=src['local_path']
            if path not in parsed:parsed[path]=extract_views((ROOT/path).read_text(encoding='utf-8'))
            value=parsed[path][src['view_index']]['value']
            for token in src['json_pointer'].strip('/').split('/'):
                value=value[int(token)] if isinstance(value,list) else value[token.replace('~1','/').replace('~0','~')]
            assert value==ko['raw_value']
            representative_rows.append(ko['source_row_id'])
    with contextlib.redirect_stdout(io.StringIO()):build()
    assert hashlib.sha256(OUTPUT.read_bytes()).hexdigest()==before
    commands=[]
    examples=[('metadata','Metadata/Items/SoulCores/RuneEnhance'),('english','Iron Rune'),('korean','철 룬'),
        ('multi_target','Metadata/Items/SoulCores/SoulCoreSpecial5'),('unlinked',"Amanamu's Gaze"),
        ('stats_only',only_stats[0][0]),('bonded_stats_only',only_stats[1][0]),('missing','Metadata/Items/NotInStoredAugments')]
    for label,q in examples:
        expected=search(q,1)
        for fmt in ('json','md'):
            cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',q,'--augments','--limit','1']+(['--json'] if fmt=='json' else [])
            run=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
            path=out/(label+'.'+fmt);path.write_text(run.stdout,encoding='utf-8')
            commands.append({'command':subprocess.list2cmdline(cmd),'exit_code':run.returncode,'stderr':run.stderr,'output':path.relative_to(ROOT).as_posix()})
            assert run.returncode==0,run.stderr
            if fmt=='json':assert json.loads(run.stdout)==expected
            else:
                assert expected['status'] in run.stdout and 'version_unconfirmed' in run.stdout
                if expected['results']:
                    assert expected['results'][0]['metadata'] in run.stdout
                    assert 'Bonded' in run.stdout and '원시 수치 배열' in run.stdout
                    for row in expected['results'][0]['korean']['rows']:assert row['source_row_id'] in run.stdout
    # 제한은 항목만 자르고 선택한 아이템의 모든 category/channel/한국어 행은 유지.
    limited=search('Rune',1)
    assert limited['total']>1 and limited['shown']==1
    assert limited['results'][0]==next(r for r in data['records'] if r['metadata']==limited['results'][0]['metadata'])
    duplicate_names={n:c for n,c in collections.Counter(bases[k]['name'] for k in original).items() if c>1}
    for name,count in duplicate_names.items():assert search(name,1000)['total']>=count
    for label,args in [('baseline',['Iron Rune','--dataset','runes']),('korean_modifiers',['철 룬','--modifiers','--korean-pages','--json'])]:
        cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',*args,'--limit','1']
        run=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
        path=out/(label+('.json' if '--json' in args else '.md'));path.write_text(run.stdout,encoding='utf-8')
        commands.append({'command':subprocess.list2cmdline(cmd),'exit_code':run.returncode,'stderr':run.stderr,'output':path.relative_to(ROOT).as_posix()})
        assert run.returncode==0,run.stderr
        if label=='baseline':assert 'Iron Rune' in run.stdout and '1 result(s)' in run.stdout
        else:assert json.loads(run.stdout)['results']
    protected=load(ROOT/'docs/augment_reference/preservation_before.json')
    # 이전 기준은 그대로 보존. SQLite 런타임 sidecar의 소멸은 별도 보고한다.
    runtime={p:h for p,h in protected.items() if p.endswith(('.sqlite-wal','.sqlite-shm'))}
    persistent={p:h for p,h in protected.items() if p not in runtime}
    changed=[p for p,h in persistent.items() if not (ROOT/p).exists() or hashlib.sha256((ROOT/p).read_bytes()).hexdigest()!=h]
    assert not changed
    save(ROOT/'docs/augment_reference/preservation_after.json',{'baseline_entries':len(protected),'persistent_checked':len(persistent),'changed':changed,
        'runtime_sidecars':{p:{'before_sha256':h,'after_sha256':hashlib.sha256((ROOT/p).read_bytes()).hexdigest() if (ROOT/p).exists() else None,'exists_after':(ROOT/p).exists()} for p,h in runtime.items()}})
    result={'status':'self_verified_independent_review_pending','record_count':len(original),'category_count':sum(len(r['categories']) for r in data['records']),
        'present_channels':present_channels,'target_types':dict(target_types),'internal_stat_only':only_stats,'duplicate_english_name_groups':duplicate_names,
        'preserved_source_rows':sum(len(r['korean']['rows']) for r in data['records']),'representative_html_rows':representative_rows,'rebuild_identical':True,'protected_files':len(persistent),'commands':commands}
    save(out/'verification.json',result)
    print(json.dumps({'PASS':True,'records':len(original),'CLI_commands':len(commands),'persistent_protected':len(persistent)},ensure_ascii=False))

if __name__=='__main__':main()
