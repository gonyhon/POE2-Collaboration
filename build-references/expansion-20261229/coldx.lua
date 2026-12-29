dofile("/home/claude/screen/base.lua")
loadBuildFromXML(io.open("/home/claude/screen/A_cold_tree.xml"):read("*a"),"c")
local c0=build.configTab.input
for k,v in pairs(c0) do if type(k)=="string" and (k:find("Shock") or k:find("Frozen") or k:find("Chill") or k:find("Ignit")) then print("cfg",k,v) end end
local function run(cfg,extra)
 local c=build.configTab.input c.enemyIsBoss="Pinnacle" c.enemyLevel=82 c.enemyColdResist=30 c.enemyFireResist=-30
 for _,k in ipairs({"conditionEnemyShocked","conditionEnemyChilled","conditionEnemyIgnited"}) do c[k]=nil end
 for k,v in pairs(cfg or {}) do c[k]=v end
 build.configTab:BuildModList() build.mainSocketGroup=1 build.buildFlag=true runCallback("OnFrame")
 local cf=build.calcsTab:GetMiscCalculator()
 if not extra then return cf({}).TotalDPS end
 local jslot for name,s in pairs(build.itemsTab.slots) do if name:find("Jewel") and s.nodeId and build.spec.allocNodes[s.nodeId] and (not s.selItemId or s.selItemId==0) then jslot=name end end
 build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nTest\nRuby\n"..extra) local it=build.itemsTab.displayItem it:BuildModList()
 return cf({repSlotName=jslot,repItem=it}).TotalDPS
end
local b=run()
local function rep(l,...) local v=run(...) print(string.format("%-34s %.0f %+.1f%%",l,v,100*(v/b-1))) end
rep("냉기 기준(아비터 c30)")
rep("감전 상태", {conditionEnemyShocked=true})
rep("Harness 20%/종류 (현재 상태)", nil, "20% increased Damage for each type of Elemental Ailment on Enemy")
rep("Harness + 감전", {conditionEnemyShocked=true}, "20% increased Damage for each type of Elemental Ailment on Enemy")
rep("Harness + 감전 + 점화", {conditionEnemyShocked=true,conditionEnemyIgnited=true}, "20% increased Damage for each type of Elemental Ailment on Enemy")
