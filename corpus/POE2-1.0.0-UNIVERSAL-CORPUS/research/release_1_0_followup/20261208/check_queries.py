"""실제 CLI와 본문 확인 기록. 기존 코퍼스는 대표 보존 조회만 실행한다."""
import datetime,hashlib,json,re,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
OUT=HERE/('queries_'+datetime.datetime.now().strftime('%H%M%S'))
OUT.mkdir()
PY=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py']
NODE=['C:/Program Files/nodejs/node.exe','scripts/search_release.cjs']
records=[]

def run(label,cmd):
    p=subprocess.run(cmd,cwd=ROOT,capture_output=True)
    ext='.json' if '--json' in cmd else '.md'
    file=OUT/(label+ext);file.write_bytes(p.stdout)
    file.with_suffix('.stderr.txt').write_bytes(p.stderr)
    records.append({'label':label,'command':cmd,'exit_code':p.returncode,'output':file.relative_to(ROOT).as_posix(),
                    'bytes':len(p.stdout),'sha256':hashlib.sha256(p.stdout).hexdigest(),'body_checked':False})
    assert p.returncode==0,(label,p.returncode,p.stderr.decode('utf8','replace'))
    return p.stdout.decode('utf-8-sig')

cases=[
 ('tactician',['tactician:1'],'found','maximum Glory'),
 ('glory',['Glory','--limit','1'],'found','Glory'),
 ('quality',['gemling-legionnaire:2','--limit','1'],'found','20 quality'),
 ('adorned',['unique-items:379','--limit','1'],'found','Corrupted Rare Jewels'),
 ('rename',['crossbow-skill-changes:10'],'found','Shockburst Shards'),
 ('rename_search',['Shockburst Shards'],'found','Galvanic Shards'),
 ('support',['Find Weakness'],'found','Ambush Support'),
 ('correction',['Benevolence'],'found',"Keeper's Oblation"),
 ('conflict',['updated-patch-notes:6'],'found','The Dancing Mirage'),
 ('korean',['포대 쇠뇌'],'found','29-52%'),
 ('shadow',['','--section','new-class-the-shadow','--limit','1'],'found','Shadow'),
 ('passive',['','--section','passive-skill-tree-changes','--limit','2'],'found','Passive'),
 ('filtered',['tactician:1','--section','support-gem-changes'],'filtered_out','현재 필터'),
 ('invalid',['tactician:1','--section','noSuchSection'],'invalid_filter','잘못된 필터'),
 ('notfound',['NoSuchReleaseRecord987987'],'not_found','찾지 못했습니다'),
]
try:
 for name,args,state,body in cases:
    raw=run(name+'_python_json',PY+args+['--json']);data=json.loads(raw)
    assert data['search_status']==state,(name,data['search_status'])
    assert data['shown']+data['omitted']==data['total']
    records[-1]['body_checked']=True
    md=run(name+'_python_markdown',PY+args)
    assert state in md and body.casefold() in md.casefold(),(name,body)
    records[-1]['body_checked']=True
    if name in ('tactician','quality','rename_search','filtered','invalid','notfound'):
        other=json.loads(run(name+'_node_json',NODE+args+['--json']))
        assert other==data,(name,'Python/Node JSON mismatch')
        records[-1]['body_checked']=True
        md=run(name+'_node_markdown',NODE+args)
        assert state in md and body.casefold() in md.casefold()
        records[-1]['body_checked']=True
 for name,args,body in [
     ('historical_gem',['Spark','--historical','--gems','--limit','1','--json'],'Spark'),
     ('historical_character',['Tactician','--historical','--character','--limit','1','--json'],'Tactician'),
     ('historical_unique',['Brynhand','--historical','--uniques','--limit','1','--json'],'Brynhand'),
     ('historical_modifier',['Strength1','--historical','--modifiers','--limit','1','--json'],'Strength1')]:
    raw=run(name,PY+args);data=json.loads(raw);assert body in raw;records[-1]['body_checked']=True
 raw=run('node_historical',NODE+['Artillery Ballista','--historical','--json'])
 data=json.loads(raw);assert data['status']=='HISTORICAL_NOT_1_0' and data['rows'];records[-1]['body_checked']=True
 # 현재 HTML의 실제 JS도 Node syntax check. 브라우저 렌더 검증이라고 표현하지 않는다.
 page=(ROOT/'1.0.0 변경 목록.html').read_text(encoding='utf8')
 script=re.findall(r'<script>(.*?)</script>',page,re.S)[0]
 file=OUT/'html_script.cjs';file.write_text(script,encoding='utf8')
 run('html_syntax',['C:/Program Files/nodejs/node.exe','--check',str(file)])
 records[-1]['body_checked']='syntax_only'
 summary={'result':'PASS','commands':len(records),'outputs':OUT.relative_to(ROOT).as_posix(),
          'checks':'실제 CLI 종료 코드·JSON 상태·본문·양 언어 구현 동등성·과거 대표 조회. 게임·전체 과거 자료 감사 아님.'}
except Exception as e:
 summary={'result':'FAIL','error':str(e),'commands':len(records),'outputs':OUT.relative_to(ROOT).as_posix()}
 raise
finally:
 (OUT/'commands.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf8')
 (OUT/'result.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf8')
 print(json.dumps(summary,ensure_ascii=False))
