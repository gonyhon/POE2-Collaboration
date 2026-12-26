dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local sel=json.decode(io.open("/home/claude/poe2-collaboration/build-references/passive-tree-1.0/final-fire-trap-oil-v9-lv90.json"):read("*a"))
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a"); local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"s")
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nDeadly Herald 20/0  1")
build.skillsTab:PasteSocketGroup("Elemental Weakness 18/0  1\nHeightened Curse 20/0  1")
build.skillsTab:PasteSocketGroup("Concussive Trap 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1")
build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1")
local G=build.skillsTab.socketGroupList local EW,CT,FT=G[#G-2],G[#G-1],G[#G]
CT.mainActiveSkill=1
for _,gi in ipairs(CT.gemList) do if gi.gemData and gi.gemData.name=="Concussive Trap" then gi.statSet={} gi.statSetCalcs={} for k,v in pairs(gi.gemData.grantedEffect and {gi.gemData.grantedEffect} or {}) do end gi.statSet[gi.gemData.grantedEffect.id]=3 end end
local function run(sc)
  local c=build.configTab.input
  c.enemyIsBoss=sc.boss c.enemyLevel=sc.lvl c.enemyFireResist=sc.res c.conditionEnemyIgnited=true
  build.configTab:BuildModList()
  local em=build.configTab.enemyModList
  if sc.curseLess then em:NewMod("CurseEffectOnSelf","MORE",-sc.curseLess,"MapMod") end
  if sc.thr then em:NewMod("EnemyAilmentThreshold","INC",sc.thr,"MapMod") end
  EW.enabled=sc.ew
  local r={}
  for _,p in ipairs({{"FT",FT},{"CT",CT}}) do
    for i,g in ipairs(G) do if g==p[2] then build.mainSocketGroup=i end end
    build.buildFlag=true runCallback("OnFrame")
    local o=build.calcsTab.mainOutput
    r[p[1]]={avg=o.AverageHit or 0, fire=o.FireHitAverage or o.FireMax or 0, ign=o.IgniteDPS or 0, hit=o.AverageHit or o.AverageDamage or o.TotalDPS or 0, ich=o.IgniteChanceOnHit or o.IgniteChance or 0, acc=o.AccuracyHitChance or 0, ehp=o.TotalEHP}
  end
  return r
end
local base
local scen={
 {"맵핑 79 기본",{boss="None",lvl=79,res=0,ew=false}},
 {"맵핑 80 기본",{boss="None",lvl=80,res=0,ew=false}},
 {"맵핑 80 저항+40",{boss="None",lvl=80,res=40,ew=false}},
 {"맵핑 80 저항+40 EW",{boss="None",lvl=80,res=40,ew=true}},
 {"맵핑 80 한계치+79",{boss="None",lvl=80,res=0,ew=false,thr=79}},
 {"보스 80 기본 EW없음",{boss="Boss",lvl=80,res=30,ew=false}},
 {"보스 80 기본 EW",{boss="Boss",lvl=80,res=30,ew=true}},
 {"보스 80 저항+40 EW",{boss="Boss",lvl=80,res=70,ew=true}},
 {"보스 80 저항+40 EW 저주-50",{boss="Boss",lvl=80,res=70,ew=true,curseLess=50}},
 {"보스 80 저항+40 EW없음",{boss="Boss",lvl=80,res=70,ew=false}},
}
for _,s in ipairs(scen) do
  local r=run(s[2]) base=base or r
  print(string.format("%-28s avg %7.0f FT ign %8.0f (%+5.1f%%) ich %5.1f acc %5.1f | CT hit %8.0f (%+5.1f%%) ich %5.1f acc %5.1f",
   s[1], r.FT.avg, r.FT.ign, 100*(r.FT.ign/base.FT.ign-1), r.FT.ich, r.FT.acc, r.CT.hit, 100*(r.CT.hit/base.CT.hit-1), r.CT.ich, r.CT.acc))
end
local o=build.calcsTab.mainOutput
print("DEF life",o.Life,"ES",o.EnergyShield,"FireRes",o.FireResist,"ColdRes",o.ColdResist,"LightRes",o.LightningResist,"Chaos",o.ChaosResist,"Evade",o.EvadeChance,"Armour",o.Armour,"LifeRegen",o.LifeRegenRecovery,"level",build.characterLevel)
