import json,sys,concurrent.futures as cf
sys.path.insert(0,'.')
from supmc import ev
T='/home/claude/poe2-collaboration/build-references/minion-corpse-20261230/H2_tree.json'
INF=dict(cls="Witch",asc="Infernalist",ascNodes=["Loyal Pack","Mastered Darkness"])
C=["Concentrated Area","Fire Attunement","Extraction","Deliberation","Considered Casting","Unleash","Corpse Conservation","Elemental Penetration","Brutality II","Minion Pact II","Magnified Area","Inspiration","Hourglass"]
FAM={"Brutality II":"b"}
with cf.ThreadPoolExecutor(2) as ex:
    b=ev([],tree=T,asc=INF)['S']
    single=dict(zip(C,ex.map(lambda s:ev([s],tree=T,asc=INF)['S'],C)))
    print({k:round(v) for k,v in sorted(single.items(),key=lambda x:-x[1])},flush=True)
    top=[k for k,v in sorted(single.items(),key=lambda x:-x[1]) if v>b*1.005][:9]
    chosen=[];cur=b
    for r in range(5):
        cand=[c for c in top if c not in chosen]
        vals=dict(zip(cand,ex.map(lambda c:ev(chosen+[c],tree=T,asc=INF)['S'],cand)))
        if not vals: break
        bc=max(vals,key=vals.get)
        if vals[bc]<=cur: break
        chosen.append(bc);cur=vals[bc];print('PICK',bc,round(cur),flush=True)
o=ev(chosen,tree=T,asc=INF); json.dump(dict(sups=chosen,res=o,single=single),open('supmc2.json','w'),indent=1)
print({k:round(o[k],2) for k in ('S','HIT','IGN','AVG','SPD','RATE','FRAC','MLIFE','REV','N','Spirit','Life','ES','EHP')})
