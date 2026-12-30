-- 맵핑 딜 구성 분해 (2026-12-30): v10 트리 + 계획 장비(보석 대리), 일반 몬스터 설정
dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local base=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local P="/home/claude/poe2-collaboration/build-references/passive-tree-1.0/"
local ASC={1894,27091,36668,38263,45406,56451,58418}
local PLAN="90% increased Critical Hit Chance\n+3 to Level of all Trap Skills\nAdds 27 to 41 Fire damage to Attacks\n18% reduced Physical Damage\n40% increased Ignite Magnitude\n30% increased Magnitude of Ailments you inflict\n20% increased Duration of Damaging Ailments on Enemies\n5% reduced Attack Speed"
local sel=json.decode(io.open(P.."final-fire-trap-oil-v10-lv90.json"):read("*a"))
local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs(ASC) do t[#t+1]=tostring(v) end
loadBuildFromXML(base:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end),"bd")
local L=build.skillsTab.socketGroupList
for _,g in ipairs(L) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nDeadly Herald 20/0  1")
build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1") local FT=#L
build.skillsTab:PasteSocketGroup("Concussive Trap 19/20  1\nElemental Armament II 20/0  1\nFan the Flames II 20/0  1\nFire Attunement 20/0  1\nMulti Projectile II 20/0  1\nIncreased Area of Effect II 20/0  1") local CT=#L
-- 보석 장착
local js for name,s in pairs(build.itemsTab.slots) do if name:find("Jewel") and s.nodeId and build.spec.allocNodes[s.nodeId] and (not s.selItemId or s.selItemId==0) then js=name end end
build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nPlan Proxy\nRuby\n"..PLAN) local it=build.itemsTab.displayItem build.itemsTab:AddDisplayItem() build.itemsTab.slots[js]:SetSelItemId(it.id) build.itemsTab:PopulateSlots()
local c=build.configTab.input
c.enemyIsBoss="Pinnacle" c.enemyLevel=82 c.enemyFireResist=-45 c.conditionEnemyIgnited=true c.conditionCritRecently=true
build.configTab:BuildModList() build.configTab.enemyModList:NewMod("Multiplier:IgniteStacks","BASE",3,"F439")
local function srcname(m) local s=tostring(m.mod.source or "?") return s end
local function tab(db,typ,cfg,...)
  local r=db:Tabulate(typ,cfg,...) local agg={}
  for _,x in ipairs(r) do local v=x.value if type(v)=="number" and v~=0 then local k=srcname(x).." ["..x.mod.name.."]" agg[k]=(agg[k] or 0)+v end end
  local arr={} for k,v in pairs(agg) do arr[#arr+1]={k,v} end table.sort(arr,function(a,b) return math.abs(a[2])>math.abs(b[2]) end) return arr
end
local OUT={}
local function dump(label,G,act)
  build.mainSocketGroup=G L[G].mainActiveSkill=act build.buildFlag=true runCallback("OnFrame")
  local env=build.calcsTab.mainEnv local sk=env.player.mainSkill local o=build.calcsTab.mainOutput
  local db=sk.skillModList local cfg=sk.skillCfg
  local R={eres=env.enemyDB:Sum("BASE",nil,"FireResist"),label=label,skill=sk.activeEffect.grantedEffect.name,
    out={AverageHit=o.AverageHit,AverageDamage=o.AverageDamage,Speed=o.Speed,TotalDPS=o.TotalDPS,CritChance=o.CritChance,CritMultiplier=o.CritMultiplier,IgniteDPS=o.IgniteDPS,IgniteChance=o.IgniteChanceOnHit,IgniteDuration=o.IgniteDuration,EnemyFireRes=env and nil,FireMin=o.FireMin,FireMax=o.FireMax,PhysicalMin=o.PhysicalMin,PhysicalMax=o.PhysicalMax,ColdMin=o.ColdMin,LightningMin=o.LightningMin,AreaOfEffectRadius=o.AreaOfEffectRadius,ProjectileCount=o.ProjectileCount,FireResist=o.EnemyFireResist or o.FireResist},
    hitINC=tab(db,"INC",cfg,"Damage","FireDamage","ElementalDamage"),
    hitMORE=tab(db,"MORE",cfg,"Damage","FireDamage","ElementalDamage"),
    critINC=tab(db,"INC",cfg,"CritChance"), critBASE=tab(db,"BASE",cfg,"CritChance","CritMultiplier"),
    pen=tab(db,"BASE",cfg,"FirePenetration","ElementalPenetration"),
    gain=tab(db,"BASE",cfg,"DamageGainAsFire","PhysicalDamageGainAsFire","ElementalDamageGainAsFire","DamageAsExtraFire","PhysicalDamageConvertToFire","LightningDamageConvertToFire","ColdDamageConvertToFire"),
    added=tab(db,"BASE",cfg,"FireMin","FireMax","PhysicalMin","PhysicalMax"),
    ignINC=sk.igniteCfg and tab(db,"INC",sk.igniteCfg,"AilmentMagnitude","Damage","FireDamage","ElementalDamage") or {},
    ignMORE=sk.igniteCfg and tab(db,"MORE",sk.igniteCfg,"AilmentMagnitude","Damage","FireDamage","ElementalDamage") or {},
    ignDur=sk.igniteCfg and tab(db,"INC",sk.igniteCfg,"EnemyIgniteDuration","EnemyAilmentDuration","DamagingAilmentDuration") or {},
    enemyTaken=tab(env.enemyDB,"INC",nil,"DamageTaken","FireDamageTaken","ElementalDamageTaken","DamageTakenOverTime","FireDamageTakenOverTime"),
    enemyMore=tab(env.enemyDB,"MORE",nil,"DamageTaken","FireDamageTaken","ElementalDamageTaken","DamageTakenOverTime","FireDamageTakenOverTime"),
    enemyResAll=tab(env.enemyDB,"BASE",nil,"FireResist","ElementalResist","FireResistMax"),
    enemyRes=tab(env.enemyDB,"BASE",nil,"FireResist","ElementalResist"),
    aoe=tab(db,"INC",cfg,"AreaOfEffect"), spd=tab(db,"INC",cfg,"Speed"),
  }
  OUT[#OUT+1]=R
end
dump("화염 덫",FT,1)
io.open("/home/claude/poe2-collaboration/build-references/mapping-mech-20261230/bd_boss.json","w"):write(json.encode(OUT,{indent=true}))
for _,R in ipairs(OUT) do
  print("=====",R.label,R.skill,"적화염저항",R.eres) print(json.encode(R.out))
  for _,k in ipairs({"hitMORE","ignMORE","ignDur","enemyTaken","enemyMore","enemyResAll","pen"}) do
    local s={} for i,x in ipairs(R[k]) do if i<=14 then s[#s+1]=string.format("%s=%g",x[1],x[2]) end end print(" "..k..": "..table.concat(s," | ")) end
end
