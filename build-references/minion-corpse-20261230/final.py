import json,sys,concurrent.futures as cf
sys.path.insert(0,'.')
import supmc
from supmc import spec,SETC,EZ,CC
import subprocess,uuid,os
T='/home/claude/poe2-collaboration/build-references/minion-corpse-20261230/H2_tree.json'
INF=dict(cls="Witch",asc="Infernalist",ascNodes=["Loyal Pack","Mastered Darkness"])
S=json.load(open('supmc2.json'))['sups']
NM="Rarity: UNIQUE\nNecromantle\nBone Raiment\n+50 to maximum Life\n+40 to maximum Mana\nMinions gain 25% of their maximum Life as Extra maximum Energy Shield\nMinions have +20% to Chaos Resistance\nMinions Revive 50% faster"
def run(d):
    fn='/tmp/mcf_%s.json'%uuid.uuid4().hex; json.dump(d,open(fn,'w'))
    r=subprocess.run(['/home/claude/luajit/src/luajit','/home/claude/poe2-collaboration/build-references/minion-corpse-20261230/mcval.lua'],cwd='/home/claude/pathofbuildingcommunity/pathofbuilding-poe2/src',env={'SPEC':fn,'PATH':'/usr/bin:/bin'},capture_output=True,text=True,timeout=400)
    os.remove(fn); return json.loads(r.stdout.strip().splitlines()[-1])
V={}
def var(tag,**k):
    mset=k.pop('mset',SETC); items=k.pop('items',None); cfgx=k.pop('cfgx',{})
    d=spec(S,mset=mset,tree=T,asc=INF,items=items); d.update(k); d['cfg']=dict(d['cfg'],**cfgx); return tag,d
SETD=SETC+[{"name":"Skeletal Arsonist","life0":1232}]
jobs=[var('base'),var('res-30',cfgx={'enemyFireResist':-30}),var('res50',cfgx={'enemyFireResist':50}),
      var('5minions',mset=SETD),var('necromantle',items={"Weapon 1":EZ,"Weapon 2":CC,"Body Armour":NM}),
      var('noEnezun',items={"Weapon 1":"Rarity: RARE\nNeutral Wand\nWithered Wand\n+30 to maximum Mana","Weapon 2":CC}),
      var('mapCorpse33k',corpseLife=32956)]
with cf.ThreadPoolExecutor(2) as ex:
    for (tag,_),o in zip(jobs,ex.map(lambda j:run(j[1]),jobs)):
        V[tag]={k:round(o[k],2) for k in ('S','HIT','IGN','AVG','SPD','RATE','FRAC','MLIFE','REV','N','Spirit','Life','ES','EHP')}
        print(tag,V[tag],flush=True)
json.dump(V,open('final.json','w'),indent=1)
