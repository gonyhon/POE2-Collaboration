dofile("/home/claude/screen/base.lua")
for _,curse in ipairs({false,true}) do
  loadBuildFromXML(io.open("/home/claude/screen/B_fire_tree.xml"):read("*a"),"b")
  if curse then build.skillsTab:PasteSocketGroup("Elemental Weakness 20/0  1\nBlasphemy 20/0  1") end
  build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nSwift Affliction II 20/0  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nFire Exposure 20/0  1")
  build.mainSocketGroup=#build.skillsTab.socketGroupList build.buildFlag=true runCallback("OnFrame")
  local o=build.calcsTab.mainOutput local m=o.MainHand or {}
  print("C",curse, "avg",o.AverageDamage,"FireHitAvg",m.FireHitAverage,"PhysHitAvg",m.PhysicalHitAverage,"ColdHitAvg",m.ColdHitAverage,"FireEffMult",m.FireEffMult,"PhysEffMult",m.PhysicalEffMult,"enemyFireRes",o.EnemyFireResist or (build.calcsTab.mainEnv.enemy and build.calcsTab.mainEnv.enemy.modDB:Sum("BASE",nil,"FireResist")),"crit",m.CritChance)
end
