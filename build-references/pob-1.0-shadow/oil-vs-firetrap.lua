dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local sel=json.decode(io.open("/home/claude/screen/ls_out.json"):read("*a")); local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"v4")
build.configTab.input.conditionEnemyFireExposure=true build.configTab:BuildModList()
local raw=[[Rarity: RARE
Rage Core
Trarthan Cannon
Quality: 20
Item Level: 68
Implicits: 2
Cannot load or fire Ammunition
35% increased Cooldown Recovery Rate for Grenade Skills
Adds 41 to 63 Physical Damage
Adds 4 to 49 Lightning Damage
169% increased Physical Damage
Grenade Skills have +1 Cooldown Use
+3 to Level of all Projectile Skills
]]
build.itemsTab:CreateDisplayItemFromRaw(raw) local it=build.itemsTab.displayItem build.itemsTab:AddDisplayItem() local cid=it.id
local trapId=build.itemsTab.slots["Weapon 1"].selItemId
local function run(txt,label)
  build.skillsTab:PasteSocketGroup(txt)
  local idx=#build.skillsTab.socketGroupList local sg=build.skillsTab.socketGroupList[idx] build.mainSocketGroup=idx
  for i=1,3 do
    sg.mainActiveSkill=i build.buildFlag=true runCallback("OnFrame")
    local o=build.calcsTab.mainOutput local ms=build.calcsTab.mainEnv.player.mainSkill; local m=o.MainHand or {}
    print("O",label,i, ms and ms.activeEffect.grantedEffect.name, string.format("avg=%.0f fireHit=%.0f ign=%.0f dot=%.0f", o.AverageDamage or 0, m.FireHitAverage or 0, o.IgniteDPS or 0, o.TotalDot or 0))
  end
end
local wn=build.itemsTab.items and #build.itemsTab.itemOrderList
print("weapon now:", build.itemsTab.slots["Weapon 1"].selItemId and build.itemsTab.items[build.itemsTab.slots["Weapon 1"].selItemId].name)
build.itemsTab.slots["Weapon 1"]:SetSelItemId(cid) build.itemsTab:PopulateSlots() build.buildFlag=true runCallback("OnFrame")
print("weapon oil:", build.itemsTab.items[build.itemsTab.slots["Weapon 1"].selItemId].name)
run("Oil Grenade 19/20  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nPotent Exposure 20/0  1","oil")
build.itemsTab.slots["Weapon 1"]:SetSelItemId(trapId) build.buildFlag=true runCallback("OnFrame")
run("Fire Trap 19/20  1\nSwift Affliction II 20/0  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nFire Exposure 20/0  1","fire")
