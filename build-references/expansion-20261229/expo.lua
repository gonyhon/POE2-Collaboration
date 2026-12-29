dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local base=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local sel=json.decode(io.open("/home/claude/poe2-collaboration/build-references/passive-tree-1.0/final-fire-trap-oil-v9-lv90.json"):read("*a"))
local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
local x=base:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"st")
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nDeadly Herald 20/0  1")
build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1")
build.mainSocketGroup=#build.skillsTab.socketGroupList
local gear="90% increased Critical Hit Chance\n+3 to Level of all Trap Skills\nAdds 27 to 41 Fire damage to Attacks\n18% reduced Physical Damage\n40% increased Ignite Magnitude\n30% increased Magnitude of Ailments you inflict\n20% increased Duration of Damaging Ailments on Enemies\n5% reduced Attack Speed"
local function run(res)
 local c=build.configTab.input c.enemyIsBoss="Pinnacle" c.enemyLevel=82 c.enemyFireResist=res c.conditionEnemyIgnited=true
 build.configTab:BuildModList() build.configTab.enemyModList:NewMod("Multiplier:IgniteStacks","BASE",3,"T")
 build.buildFlag=true runCallback("OnFrame")
 local cf=build.calcsTab:GetMiscCalculator()
 local jslot for name,s in pairs(build.itemsTab.slots) do if name:find("Jewel") and s.nodeId and build.spec.allocNodes[s.nodeId] and (not s.selItemId or s.selItemId==0) then jslot=name end end
 build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nTest\nRuby\n"..gear) local it=build.itemsTab.displayItem it:BuildModList()
 return cf({repSlotName=jslot,repItem=it}).IgniteDPS
end
local b=run(-45)
for _,r in ipairs({{-30,"노출 없음(기름 안 씀)"},{-45,"현재 가정(기름 노출 -15)"},{-47.5,"Stripped Defences(+5→보스 절반 -2.5, 3점)"},{-48,"Aspect(효과 20%, 8점)"},{-50.25,"Aspect+노출 효과 소형(35%)"},{-54,"Overexposure 경로(55%, 8점)"},{-61.5,"노출 효과 110% 전부(약 24점)"}}) do
 local v=run(r[1]) print(("%-38s res %6.2f  %+5.1f%%  %3.0fs"):format(r[2],r[1],100*(v/b-1),18.9e6/v))
end
