dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local base=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local trees={"final-fire-trap-oil-v9"}
local cases={{"a",82,-45}}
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
    local cf,b=build.calcsTab:GetMiscCalculator()
    local jslot for name,s in pairs(build.itemsTab.slots) do if name:find("Jewel") and s.nodeId and build.spec.allocNodes[s.nodeId] and (not s.selItemId or s.selItemId==0) then jslot=name end end
    for _,m in ipairs({"","Adds 27 to 41 Fire damage to Attacks","Adds 15 to 27 Physical Damage to Attacks","15% increased Attack Speed","+500 to Accuracy Rating","+3 to Level of all Trap Skills","37% increased Critical Damage Bonus","+(23) to all Attributes"}) do
      build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nTest\nRuby\n90% increased Critical Hit Chance\n"..m) local it=build.itemsTab.displayItem it:BuildModList()
      local oo=cf({repSlotName=jslot, repItem=it}) print(string.format("   %-45s crit %.1f ign %.0f hit %.0f speed %.2f (%.0fs)", m, oo.CritChance, oo.IgniteDPS, oo.AverageHit or 0, oo.Speed or 0, 18.9e6/oo.IgniteDPS))
    end
    if _==1 then res.crit=o.CritChance res.life=o.Life res.es=o.EnergyShield res.eva=o.Evasion res.ev=o.EvadeChance res.hit=o.AverageHit res.pts=build.spec:CountAllocNodes() end
  end
  print(tn,res[1])
end
