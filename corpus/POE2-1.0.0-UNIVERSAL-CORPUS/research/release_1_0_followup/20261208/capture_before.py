import json,subprocess,sys,hashlib
from pathlib import Path
root=Path(__file__).resolve().parents[3]
out=Path(__file__).resolve().parent/'before_queries';out.mkdir(exist_ok=True)
commands=[]
for i,args in enumerate([
 ['tactician:1','--json'],['Tactician'],['Glory','--json'],
 ['Ancestral Warrior Totem','--section','gemling-legionnaire','--json'],
 ['Ancestral Warrior Totem','--section','gemling-legionnaire'],
 ['The Adorned','--json'],['Benevolence','--json'],
 ['포대 쇠뇌'],['','--stats','--json']]):
 cmd=[sys.executable,'-X','utf8','-B','scripts/search_corpus.py',*args]
 p=subprocess.run(cmd,cwd=root,capture_output=True)
 file=out/(str(i)+('.json' if '--json' in args else '.md'))
 file.write_bytes(p.stdout);file.with_suffix('.stderr.txt').write_bytes(p.stderr)
 commands.append({'command':cmd,'exit_code':p.returncode,'output':file.relative_to(root).as_posix(),'bytes':len(p.stdout),'sha256':hashlib.sha256(p.stdout).hexdigest()})
(out/'commands.json').write_text(json.dumps(commands,ensure_ascii=False,indent=2),encoding='utf8')
print([(c['command'][5:],c['exit_code'],c['bytes']) for c in commands])
