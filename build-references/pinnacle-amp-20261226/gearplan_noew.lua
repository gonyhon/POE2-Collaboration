dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local base=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local sel=json.decode(io.open("/home/claude/poe2-collaboration/build-references/passive-tree-1.0/final-fire-trap-oil-v9-lv90.json"):read("*a"))
local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
local x=base:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"st")
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nDeadly Herald 20/0  1")
build.skillsTab:PasteSocketGroup("Elemental Weakness 18/0  1\nHeightened Curse 20/0  1")
build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1")
build.mainSocketGroup=#build.skillsTab.socketGroupList
build.skillsTab.socketGroupList[#build.skillsTab.socketGroupList-1].enabled=false
for _,st in ipairs({3,4}) do
 local c=build.configTab.input c.enemyIsBoss="Pinnacle" c.enemyLevel=82 c.enemyFireResist=-45 c.conditionEnemyIgnited=true build.configTab:BuildModList()
 if st>0 then build.configTab.enemyModList:NewMod("Multiplier:IgniteStacks","BASE",st,"Test") end
 build.buildFlag=true runCallback("OnFrame")
 local cf,b=build.calcsTab:GetMiscCalculator()
 local jslot for name,s in pairs(build.itemsTab.slots) do if name:find("Jewel") and s.nodeId and build.spec.allocNodes[s.nodeId] and (not s.selItemId or s.selItemId==0) then jslot=name end end
 local base0
 for _,m in ipairs({"","90% increased Critical Hit Chance","90% increased Critical Hit Chance\n+3 to Level of all Trap Skills","90% increased Critical Hit Chance\n+3 to Level of all Trap Skills\nAdds 27 to 41 Fire damage to Attacks","90% increased Critical Hit Chance\n+3 to Level of all Trap Skills\nAdds 27 to 41 Fire damage to Attacks\n18% reduced Physical Damage\n40% increased Ignite Magnitude","90% increased Critical Hit Chance\n+3 to Level of all Trap Skills\nAdds 27 to 41 Fire damage to Attacks\n18% reduced Physical Damage\n40% increased Ignite Magnitude\n30% increased Magnitude of Ailments you inflict\n20% increased Duration of Damaging Ailments on Enemies\n5% reduced Attack Speed"}) do
  build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nTest\nRuby\n"..(m=="" and "+1 to Strength" or m)) local it=build.itemsTab.displayItem it:BuildModList()
  local o=cf({repSlotName=jslot, repItem=it}) base0=base0 or o.IgniteDPS
  print(string.format("stacks %s | %-20s crit %.1f stackPot %.2f ign %.0f (%+.1f%%) %.0fs", st==0 and "PoB" or st, ("step"..(select(2,m:gsub("\n",""))+ (m=="" and 0 or 1))), o.CritChance, o.IgniteStackPotential or 0, o.IgniteDPS, 100*(o.IgniteDPS/base0-1), 18.9e6/o.IgniteDPS))
 end
end
