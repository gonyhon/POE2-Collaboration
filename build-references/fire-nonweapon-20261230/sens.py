import json,subprocess
E='/home/claude/poe2-collaboration/build-references/fire-nonweapon-20261230'
runs=[]
for k in ['F1','F2','F3']:
    for fr in [-30,30,50]: runs.append((k,'res%d'%fr,{'enemyFireResist':fr}))
runs+= [('F1','corpse8000',{'detonateDeadCorpseLife':8000}),('F1','demon5',{'demonFormStacks':5}),('F1','corpse8000_demon5',{'detonateDeadCorpseLife':8000,'demonFormStacks':5})]
out={}
for k,tag,c in runs:
    d=json.load(open(f'{E}/{k}.json')); d['tree']=f'{E}/{k}_tree.json'; d['cfg']=dict(d['cfg'],**c); d['out']='/tmp/s.json'
    json.dump(d,open('/tmp/sens_spec.json','w'))
    r=subprocess.run(['/home/claude/luajit/src/luajit',f'{E}/neval.lua'],cwd='/home/claude/pathofbuildingcommunity/pathofbuilding-poe2/src',env={'SPEC':'/tmp/sens_spec.json','PATH':'/usr/bin:/bin'},capture_output=True,text=True,timeout=300)
    o=json.loads(r.stdout.strip().splitlines()[-1])
    out[k+'_'+tag]={x:round(o[x]) for x in ('CDPS','HIT','IGN','Life','ES','EHP')}
    print(k,tag,out[k+'_'+tag],flush=True)
json.dump(out,open(f'{E}/sens.json','w'),indent=1)
