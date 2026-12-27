dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local base=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local trees={"final-fire-trap-oil-v9","final-fire-trap-oil-v7","final-fire-trap-max-v4","final-fire-ignite","alt-fire-crit-tree","alt-fire-keystone-jewel4","alt-fire-keystone-jewel6"}
local cases={{"재(Ash) 화염30",79,30},{"신성 -30-기름15",82,-45},{"신성 0-기름15",82,-15}}
for _,tn in ipairs(trees) do
  local sel=json.decode(io.open("/home/claude/poe2-collaboration/build-references/passive-tree-1.0/"..tn.."-lv90.json"):read("*a"))
  local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
  local x=base:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
  loadBuildFromXML(x,tn)
  for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
  build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nDeadly Herald 20/0  1")
  build.skillsTab:PasteSocketGroup("Elemental Weakness 18/0  1\nHeightened Curse 20/0  1")
  build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1")
  build.mainSocketGroup=#build.skillsTab.socketGroupList
  local res={}
  for _,cs in ipairs(cases) do
    local c=build.configTab.input c.enemyIsBoss="Pinnacle" c.enemyLevel=cs[2] c.enemyFireResist=cs[3] c.conditionEnemyIgnited=true build.configTab:BuildModList()
    build.buildFlag=true runCallback("OnFrame") local o=build.calcsTab.mainOutput
    res[#res+1]=o.IgniteDPS or 0
    if _==1 then res.crit=o.CritChance res.life=o.Life res.es=o.EnergyShield res.eva=o.Evasion res.ev=o.EvadeChance res.hit=o.AverageHit res.pts=build.spec:CountAllocNodes() end
  end
  print(string.format("%-26s ash %7.0f (%3.0fs) | div-45 %7.0f (%3.0fs) | div-15 %7.0f (%3.0fs) | crit %4.1f life %4.0f es %4.0f eva %4.0f",
    tn,res[1],5.04e6/res[1],res[2],18.9e6/res[2],res[3],18.9e6/res[3],res.crit or 0,res.life or 0,res.es or 0,res.eva or 0))
end
