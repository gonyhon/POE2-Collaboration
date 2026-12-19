dofile("/tmp/pobchk/run.lua")
local out={}
local paths={} for p in os.getenv("XMLS"):gmatch("[^,]+") do paths[#paths+1]=p end
for _,path in ipairs(paths) do
  local f=io.open(path):read("*a")
  loadBuildFromXML(f,path)
  runCallback("OnFrame")
  local o=build.calcsTab.mainOutput
  local sg=build.skillsTab.socketGroupList[1]
  local ds=sg and sg.displaySkillList or {}
  local names={}
  for i,s in ipairs(ds) do names[#names+1]=s.activeEffect.grantedEffect.name end
  local ms=build.calcsTab.mainEnv.player.mainSkill
  print("MAIN", ms.activeEffect.grantedEffect.name, ms.skillPart, ms.skillPartName, ms.activeEffect.statSet and ms.activeEffect.statSet.label, "lvl", ms.activeEffect.level, "ColdHitAvg", o.ColdHitAverage, "PhysHitAvg", o.PhysicalHitAverage, "ColdEffMult", o.ColdEffMult, "PhysEffMult", o.PhysicalEffMult, "FireHitAvg", o.FireHitAverage)
  print(path, "skills:", table.concat(names,"|"), "part", build.mainSocketGroup)
  print(string.format("RES avg=%.0f dps=%.0f life=%s es=%s spirit=%s/%s str=%s dex=%s int=%s fire=%s cold=%s light=%s chaos=%s",
    o.AverageDamage or o.AverageHit or 0, o.TotalDPS or 0, tostring(o.Life), tostring(o.EnergyShield), tostring(o.SpiritUnreserved), tostring(o.Spirit),
    tostring(o.Str),tostring(o.Dex),tostring(o.Int),tostring(o.FireResist),tostring(o.ColdResist),tostring(o.LightningResist),tostring(o.ChaosResist)))
end
