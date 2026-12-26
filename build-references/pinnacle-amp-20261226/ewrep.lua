dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local sel=json.decode(io.open("/home/claude/poe2-collaboration/build-references/passive-tree-1.0/final-fire-trap-oil-v9-lv90.json"):read("*a"))
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a"); local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"s") local c=build.configTab.input c.enemyIsBoss="Pinnacle" c.enemyFireResist=30 c.conditionEnemyIgnited=true build.configTab:BuildModList()
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nDeadly Herald 20/0  1")
build.skillsTab:PasteSocketGroup("Elemental Weakness 18/0  1\nHeightened Curse 20/0  1")
build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1")
build.mainSocketGroup=#build.skillsTab.socketGroupList build.buildFlag=true runCallback("OnFrame")
local groups=build.skillsTab.socketGroupList
local ewg=groups[#groups-1]
build.mainSocketGroup=#groups
local function calc(ewOn)
  ewg.enabled=ewOn build.buildFlag=true runCallback("OnFrame")
  local cf,b=build.calcsTab:GetMiscCalculator() return cf,b
end
local w=build.itemsTab.items[build.itemsTab.slots["Weapon 1"].selItemId]
local LT="30% increased Magnitude of Ailments you inflict\n20% increased Duration of Damaging Ailments on Enemies\n5% reduced Attack Speed"
local PU="18% reduced Physical Damage\n40% increased Ignite Magnitude"
local ref
for _,ew in ipairs({true,false}) do
  local cf,b=calc(ew) ref=ref or b.IgniteDPS
  for _,c in ipairs({{"none",""},{"Puhuarte(-18phys)",PU},{"LastingTrauma",LT},{"both",PU.."\n"..LT}}) do
    build.itemsTab:CreateDisplayItemFromRaw(w.raw.."\n"..c[2]) local it=build.itemsTab.displayItem it:BuildModList()
    local o=cf({repSlotName="Weapon 1", repItem=it})
    print(string.format("EW=%-5s %-20s ign %8.0f  vs EW-only %+.1f%%", tostring(ew), c[1], o.IgniteDPS, 100*(o.IgniteDPS/ref-1)))
  end
end
