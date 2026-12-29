import json,sys
d=json.load(open('/home/claude/poe2-collaboration/build-references/neutral-eval-20261229/K0.json'))
sup=sys.argv[1]; stacks=int(sys.argv[2]); extra=sys.argv[3].replace('\\n','\n'); shock=sys.argv[4]=='1'; out=sys.argv[5]
sups=["Concentrated Area","Elemental Armament II","Fire Attunement","Searing Flame III","Swift Affliction II"]
if sup!='-': sups[sups.index(sup)]="Calculated Traps"
d['groups'][1]="Fire Trap 20/20  1\n"+"\n".join(s+" 20/0  1" for s in sups)
d['tree']='/tmp/K0.t2.json'; d['mode']='eval'; d['stacks']=stacks
if extra: d['dmg']=d['dmg']+"\n"+extra
d['cfg']['conditionEnemyShocked']=shock
json.dump(d,open(out,'w'))
