dofile("/home/claude/screen/base.lua")
local f=io.open(os.getenv("X")):read("*a")
f=f:gsub('name="conditionEnemyFrozen" boolean="true"','name="conditionEnemyFrozen" boolean="false"')
loadBuildFromXML(f,"cur")
local function try(txt)
  build.skillsTab:PasteSocketGroup(txt)
  local n=#build.skillsTab.socketGroupList
  build.mainSocketGroup=n build.buildFlag=true runCallback("OnFrame")
  local ms=build.calcsTab.mainEnv.player.mainSkill local o=build.calcsTab.mainOutput
  local gl={} for _,g in ipairs(build.skillsTab.socketGroupList[n].gemList) do gl[#gl+1]=(g.gemData and g.gemData.name or g.nameSpec or "?")..":"..tostring(g.level) end
  print(ms.activeEffect.grantedEffect.name, string.format("avg=%.0f ign=%.0f dot=%.0f speed=%.2f hit=%.0f%%", o.AverageDamage or 0, o.IgniteDPS or 0, o.TotalDot or 0, o.Speed or 0, o.AccuracyHitChance or 0), table.concat(gl," "))
end
try("Fire Trap 19/20  1\nSwift Affliction II 20/0  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nFire Exposure 20/0  1")
try("Fire Trap 19/20  1\nIgnite III 20/0  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nFire Exposure 20/0  1")
try("Concussive Trap 19/20  1\nElemental Armament II 20/0  1\nFan the Flames II 20/0  1\nFire Attunement 20/0  1\nMultishot II 20/0  1\nMagnified Area II 20/0  1")
try("Poison Trap 19/20  1\nElemental Armament II 20/0  1\nConcentrated Area 20/0  1\nClose Combat II 20/0  1\nElemental Focus 20/0  1")
