import json,sys,concurrent.futures as cf
sys.path.insert(0,'.')
exec(open('proto2.py').read().split("DD1=")[0])
SETC=SETA+[{"name":"Skeletal Sniper","life0":1369}]
GEM=dict(cls="Mercenary",asc="Gemling Legionnaire",ascNodes=["Advanced Thaumaturgy","Neurological Implants"])
def spec(sups,mset=SETC,tree=None,asc=GEM,items=None,extra=[]):
    items=items or {"Weapon 1":EZ,"Weapon 2":CC}
    p=0.25*("Weapon 1" in items and "Enezun" in items["Weapon 1"])+0.25*("Corpse Conservation" in sups)
    d=base(mset[0]['name'],sups,items=items,conserve=p,tree=tree,**asc)
    d['weapon']=items['Weapon 1']
    for m in mset[1:]: d['groups'].append(m['name']+" 20/20  1")
    d['groups']+=extra
    d['minionSet']=mset; return d
import subprocess,os,uuid
def ev(sups,**k):
    d=spec(sups,**k); fn='/tmp/mc_%s.json'%uuid.uuid4().hex
    json.dump(d,open(fn,'w'))
    r=subprocess.run(['/home/claude/luajit/src/luajit','/home/claude/poe2-collaboration/build-references/minion-corpse-20261230/mcval.lua'],cwd='/home/claude/pathofbuildingcommunity/pathofbuilding-poe2/src',env={'SPEC':fn,'PATH':'/usr/bin:/bin'},capture_output=True,text=True,timeout=400)
    os.remove(fn); return json.loads(r.stdout.strip().splitlines()[-1])
if __name__=='__main__':
    C=["Concentrated Area","Brutality II","Fire Attunement","Extraction","Pure Brutality","Deliberation","Considered Casting","Unleash","Corpse Conservation","Minion Pact II","Elemental Penetration","Hourglass","Magnified Area","Inspiration"]
    FAM={"Brutality II":"brut","Pure Brutality":"brut"}
    with cf.ThreadPoolExecutor(2) as ex:
        b=ev([]); print('base',round(b['S']),round(b['RATE'],2),round(b['MLIFE']),b['Spirit'],flush=True)
        single=dict(zip(C,ex.map(lambda s:ev([s])['S'],C)))
        print({k:round(v) for k,v in sorted(single.items(),key=lambda x:-x[1])},flush=True)
        top=[k for k,v in sorted(single.items(),key=lambda x:-x[1]) if v>b['S']*1.005][:10]
        chosen=[];cur=b['S']
        for r in range(5):
            cand=[c for c in top if c not in chosen and not any(FAM.get(c) and FAM.get(c)==FAM.get(x) for x in chosen)]
            vals=dict(zip(cand,ex.map(lambda c:ev(chosen+[c])['S'],cand)))
            if not vals: break
            bc=max(vals,key=vals.get)
            if vals[bc]<=cur: break
            chosen.append(bc);cur=vals[bc];print('PICK',bc,round(cur),flush=True)
    o=ev(chosen); json.dump(dict(sups=chosen,res=o,single=single),open('supmc.json','w'),indent=1)
    print({k:round(o[k],2) for k in ('S','HIT','IGN','AVG','SPD','RATE','FRAC','MLIFE','REV','N','Spirit','Life')})
