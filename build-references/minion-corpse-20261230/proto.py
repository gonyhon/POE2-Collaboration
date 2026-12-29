import json,subprocess,sys
E='/home/claude/poe2-collaboration/build-references/minion-corpse-20261230'
CFG={"enemyFireResist":30,"enemyColdResist":30,"enemyLightningResist":30,"enemyChaosResist":25,"conditionEnemyIgnited":True,"conditionCritRecently":True,"conditionMinionsDiedRecently":True,"conditionConsumedCorpseRecently":True}
def run(spec):
    json.dump(spec,open('/tmp/mc_spec.json','w'))
    r=subprocess.run(['/home/claude/luajit/src/luajit',E+'/mcval.lua'],cwd='/home/claude/pathofbuildingcommunity/pathofbuilding-poe2/src',env={'SPEC':'/tmp/mc_spec.json','PATH':'/usr/bin:/bin'},capture_output=True,text=True,timeout=400)
    try: return json.loads(r.stdout.strip().splitlines()[-1])
    except Exception: print(r.stderr[-1500:]); raise
def base(minion,ddsup,extra=[],cls="Witch",asc="None",ascNodes=[],items=None,conserve=0,minsup=[],tree=None,weapon="Rarity: RARE\nNeutral Wand\nWithered Wand\n+30 to maximum Mana",dmg="+3 to Level of all Spell Skills\n60% increased Critical Hit Chance\n+35% to Critical Damage Bonus\n40% increased Fire Damage\n20% increased Cast Speed"):
    g=["\n".join(["Detonate Dead 20/20  1"]+[s+" 20/0  1" for s in ddsup]),"Sacrifice 20/20  1","\n".join([minion+" 20/20  1"]+[s+" 20/0  1" for s in minsup])]+extra
    d=dict(cls=cls,asc=asc,ascNodes=ascNodes,groups=g,main=1,mainName="Detonate Dead",minionName=minion,weapon=weapon,dmg=dmg,cfg=CFG,conserve=conserve,mode="eval",out="/tmp/mc.json")
    if items: d['items']=items
    if tree: d['tree']=tree
    return d
if __name__=='__main__':
    DDS=["Concentrated Area","Fire Attunement","Extraction","Deliberation","Unleash"]
    for m in ["Skeletal Brute","Skeletal Warrior","Skeletal Reaver","Skeletal Arsonist","Skeletal Cleric","Skeletal Frost Mage","Skeletal Storm Mage","Skeletal Sniper"]:
        o=run(base(m,DDS)); print(m,{k:round(o[k],2) for k in ('S','HITRAW','AVG','SPD','RATE','FRAC','MLIFE','REV','N','IGN','Spirit')},flush=True)
