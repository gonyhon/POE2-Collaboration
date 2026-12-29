import json,sys
src,sp,el,out=sys.argv[1:5]; extra=sys.argv[5] if len(sys.argv)>5 else ''
d=json.load(open('/home/claude/poe2-collaboration/build-references/neutral-eval-20261229/K3.json'))
d['groups']=["Cast on Elemental Ailment 20/0  1\n"+sp+" 20/20  1\nConcentrated Area 20/0  1\nElemental Focus 20/0  1"+extra, src+" 20/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1"]
d['dmg']="+3 to Level of all Spell Skills\n60% increased Critical Hit Chance\n+35% to Critical Damage Bonus\n40% increased "+el+" Damage"
d['cfg']['conditionEnemyIgnited']=(src=='Fire Trap')
json.dump(d,open(out,'w'))
