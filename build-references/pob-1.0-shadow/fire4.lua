dofile("/home/claude/screen/base.lua")
for _,fn in ipairs({"/home/claude/screen/A_cold_tree.xml","/home/claude/screen/B_fire_tree.xml"}) do
  loadBuildFromXML(io.open(fn):read("*a"),fn)
  build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nSwift Affliction II 20/0  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nFire Exposure 20/0  1")
  build.mainSocketGroup=#build.skillsTab.socketGroupList build.buildFlag=true runCallback("OnFrame")
  local ms=build.calcsTab.mainEnv.player.mainSkill
  local inc=ms.skillModList:Sum("INC", ms.skillCfg, "Damage","FireDamage","ElementalDamage","AttackDamage","AreaDamage")
  local ii=ms.skillModList:Sum("INC", ms.skillCfg, "AilmentMagnitude","IgniteMagnitude","FireDamage","ElementalDamage","Damage")
  local o=build.calcsTab.mainOutput
  print(fn:match("[AB]_%w+"), "incHit",inc,"incIgn",ii, "lvl",ms.activeEffect.level, string.format("hit=%.0f ign=%.0f",o.AverageDamage,o.IgniteDPS or 0))
end
