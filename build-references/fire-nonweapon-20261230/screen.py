import json,subprocess,sys
SKID={"Firebolt":"FireboltPlayer","Solar Orb":"SolarOrbPlayer","Volatile Dead":"VolatileDeadPlayer","Burning Effigy":"FlameEffigyPlayer"}
SK=["Burning Effigy","Detonate Dead","Ember Fusillade","Fireball","Firebolt","Firestorm","Flame Wall","Flameblast","Incinerate","Infernal Cry","Living Bomb","Solar Orb","Spirits of Solerai","Volatile Dead","Volcano","Raging Spirits","Skeletal Arsonist"]
MIN={"Raging Spirits","Skeletal Arsonist"}
res=[]
for s in SK:
    minion=s in MIN
    d={"cls":"Witch","asc":"None","ascNodes":[],"groups":[(("skillId:"+SKID[s]+" ") if s in SKID else "")+s+" 20/20  1"],"main":1,"mainName":s,
       "weapon":"Rarity: RARE\nNeutral Wand\nWithered Wand\n+30 to maximum Mana",
       "dmg":("+3 to Level of all Minion Skills\n40% increased Minion Damage\n" if minion else "+3 to Level of all Spell Skills\n60% increased Critical Hit Chance\n+35% to Critical Damage Bonus\n40% increased Fire Damage"),
       "cfg":{"enemyFireResist":30,"enemyColdResist":30,"enemyLightningResist":30,"enemyChaosResist":25,"conditionEnemyIgnited":True,"conditionCritRecently":True},
       "score":"both","mode":"eval","out":"/tmp/scr.json"}
    json.dump(d,open('/tmp/scr_spec.json','w'))
    r=subprocess.run(["/home/claude/luajit/src/luajit","/home/claude/poe2-collaboration/build-references/fire-nonweapon-20261230/neval.lua"],cwd="/home/claude/pathofbuildingcommunity/pathofbuilding-poe2/src",env={"SPEC":"/tmp/scr_spec.json","PATH":"/usr/bin:/bin"},capture_output=True,text=True,timeout=300)
    try:
        o=json.loads(r.stdout.strip().splitlines()[-1]); main=[l for l in r.stderr.splitlines() if l.startswith('MAIN ')]
        res.append((s,{k:round(o[k]) for k in ('HIT','IGN','CDPS','DOT','BURN','MIN','MINC','FULL')},main[0] if main else ''))
    except Exception as e: res.append((s,'ERR',str(e)[:60],'',''))
    print(res[-1],flush=True)
json.dump(res,open('screen.json','w'),ensure_ascii=False)
