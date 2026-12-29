import json,sys
sys.path.insert(0,'.')
from proto import run,base
F1T='/home/claude/poe2-collaboration/build-references/fire-nonweapon-20261230/F1_tree.json'
EZ="Rarity: UNIQUE\nEnezun's Charge\nVolatile Wand\nGrants Skill: Level 20 Volatile Dead\n40% more Spell Damage\n90% increased Spell Damage\n40% increased Critical Hit Chance for Spells\nGain 12 Mana per enemy killed\n25% chance to not destroy Corpses when Consuming them"
CC="Rarity: UNIQUE\nCarrion Call\nEngraved Focus\n+35 to maximum Energy Shield\nMinions have 25% increased maximum Life\n25% increased Mana Regeneration Rate\nMinions deal 25% increased Damage\nMinions' Resistances are equal to yours"
SETA=[{"name":"Skeletal Brute","life0":2988},{"name":"Skeletal Reaver","life0":1743},{"name":"Skeletal Cleric","life0":1121}]
SETB=SETA+[{"name":"Skeletal Sniper","life0":1369},{"name":"Skeletal Arsonist","life0":1232}]
INF=dict(cls="Witch",asc="Infernalist",ascNodes=["Mastered Darkness","Pyromantic Pact","Surrender to Beidat"])
def mk(ddsup,mset,conserve,items,extra_groups=[]):
    d=base("Skeletal Brute",ddsup,tree=F1T,items=items,conserve=conserve,**INF)
    d['weapon']=items.get('Weapon 1',d['weapon'])
    for m in mset[1:]: d['groups'].append(m['name']+" 20/20  1")
    d['minionSet']=mset; return d
DD1=["Concentrated Area","Fire Attunement","Extraction","Deliberation","Unleash"]
DD2=["Concentrated Area","Fire Attunement","Extraction","Deliberation","Corpse Conservation"]
for tag,dd,ms,p,it in [("A_unleash",DD1,SETA,0.25,{"Weapon 1":EZ,"Weapon 2":CC}),("A_conserve",DD2,SETA,0.50,{"Weapon 1":EZ,"Weapon 2":CC}),("B_conserve",DD2,SETB,0.50,{"Weapon 1":EZ,"Weapon 2":CC})]:
    o=run(mk(dd,ms,p,it)); print(tag,{k:round(o[k],2) for k in ('S','HIT','HITRAW','IGN','AVG','SPD','RATE','FRAC','MLIFE','REV','N','Spirit','Life')},flush=True)
