dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
for _,fn in ipairs({"c_v4","c_v7","c_w65b"}) do
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a"); local sel=json.decode(io.open("/home/claude/screen/"..fn..".json"):read("*a")); local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"s") build.configTab.input.conditionEnemyFireExposure=true build.configTab.input.conditionEnemyIgnited=true build.configTab.input.conditionCritRecently=true build.configTab:BuildModList()
build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1")
build.mainSocketGroup=#build.skillsTab.socketGroupList build.buildFlag=true runCallback("OnFrame")
local o=build.calcsTab.mainOutput local a=string.format("FT ign=%.0f hit=%.0f life=%d es=%d str=%d int=%d",o.IgniteDPS,o.AverageDamage,o.Life,o.EnergyShield,o.Str,o.Int)
build.skillsTab:PasteSocketGroup("Concussive Trap 19/20  1\nElemental Armament II 20/0  1\nFan the Flames II 20/0  1\nFire Attunement 20/0  1\nMulti Projectile II 20/0  1\nIncreased Area of Effect II 20/0  1")
build.mainSocketGroup=#build.skillsTab.socketGroupList build.buildFlag=true runCallback("OnFrame")
local c=build.calcsTab.mainOutput
print(fn,a,string.format("CONC hit=%.0f",c.AverageDamage))
end
