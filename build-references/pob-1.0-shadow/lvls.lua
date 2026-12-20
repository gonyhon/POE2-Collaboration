dofile("/tmp/pobchk/run.lua")
loadBuildFromXML(io.open(os.getenv("XMLS")):read("*a"),"x"); runCallback("OnFrame")
for i,sg in ipairs(build.skillsTab.socketGroupList) do
  for _,s in ipairs(sg.displaySkillList or {}) do print("LV", s.activeEffect.grantedEffect.name, s.activeEffect.level, s.activeEffect.srcInstance and s.activeEffect.srcInstance.level) end
end
local env=build.calcsTab.mainEnv
for _,s in ipairs(env.player.activeSkillList) do print("ACT", s.activeEffect.grantedEffect.name, s.activeEffect.level) end
