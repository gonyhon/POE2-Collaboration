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
local cf,b=build.calcsTab:GetMiscCalculator()
local w=build.itemsTab.items[build.itemsTab.slots["Weapon 1"].selItemId]
print("WEAPON:\n"..w.raw)
local function test(label, extra, remove)
  local raw=w.raw
  if remove then raw=raw:gsub(remove.."[^\n]*\n","") end
  raw=raw.."\n"..(extra or "")
  build.itemsTab:CreateDisplayItemFromRaw(raw) local it=build.itemsTab.displayItem it:BuildModList()
  local o=cf({repSlotName="Weapon 1", repItem=it})
  print(string.format("%-45s ign %+.1f%% hit %+.1f%%", label, 100*(o.IgniteDPS/b.IgniteDPS-1), 100*(o.TotalDPS/b.TotalDPS-1)))
end
test("+18% inc phys (local)","18% increased Physical Damage")
test("+40% ignite magnitude","40% increased Ignite Magnitude")
