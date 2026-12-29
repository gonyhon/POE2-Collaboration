dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local base=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local sel=json.decode(io.open("/home/claude/poe2-collaboration/build-references/passive-tree-1.0/final-fire-trap-oil-v9-lv90.json"):read("*a"))
local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
local x=base:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"st")
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nDeadly Herald 20/0  1")
local SUP={"Concentrated Area","Elemental Armament II","Fire Attunement","Searing Flame III","Swift Affliction II"}
local function ft(sups) local s="Fire Trap 19/20  1" for _,v in ipairs(sups) do s=s.."\n"..v.." 20/0  1" end return s end
build.skillsTab:PasteSocketGroup(ft(SUP))
local FG=#build.skillsTab.socketGroupList
build.mainSocketGroup=FG
local gear="90% increased Critical Hit Chance\n+3 to Level of all Trap Skills\nAdds 27 to 41 Fire damage to Attacks\n18% reduced Physical Damage\n40% increased Ignite Magnitude\n30% increased Magnitude of Ailments you inflict\n20% increased Duration of Damaging Ailments on Enemies\n5% reduced Attack Speed"
local function run(cfg, extra, sups)
 if sups then local g=build.skillsTab.socketGroupList[FG] build.skillsTab:PasteSocketGroup(ft(sups)) table.remove(build.skillsTab.socketGroupList,FG) local n=#build.skillsTab.socketGroupList local ng=build.skillsTab.socketGroupList[n] table.remove(build.skillsTab.socketGroupList,n) table.insert(build.skillsTab.socketGroupList,FG,ng) end
 local c=build.configTab.input
 for k,_ in pairs({conditionEnemyShocked=1,conditionEnemyChilled=1,conditionEnemyFrozen=1}) do c[k]=nil end
 c.enemyIsBoss="Pinnacle" c.enemyLevel=82 c.enemyFireResist=-45 c.conditionEnemyIgnited=true
 for k,v in pairs(cfg or {}) do c[k]=v end
 build.configTab:BuildModList() build.configTab.enemyModList:NewMod("Multiplier:IgniteStacks","BASE",3,"Test")
 build.buildFlag=true runCallback("OnFrame")
 local cf=build.calcsTab:GetMiscCalculator()
 local jslot for name,s in pairs(build.itemsTab.slots) do if name:find("Jewel") and s.nodeId and build.spec.allocNodes[s.nodeId] and (not s.selItemId or s.selItemId==0) then jslot=name end end
 build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nTest\nRuby\n"..gear..(extra and "\n"..extra or "")) local it=build.itemsTab.displayItem it:BuildModList()
 local o=cf({repSlotName=jslot, repItem=it}) return o.IgniteDPS, o
end
local b=run()
local function rep(lbl,...) local v=run(...) print(string.format("%-46s ign %.0f %+.1f%%  Divinity %.0fs", lbl, v, 100*(v/b-1), 18.9e6/v)) end
rep("기준(최종 장비 계획, 3중첩)")
rep("보스 감전 상태", {conditionEnemyShocked=true})
rep("보스 냉각 상태", {conditionEnemyChilled=true})
rep("감전+냉각", {conditionEnemyShocked=true,conditionEnemyChilled=true})
rep("Harness the Elements(점화만)", nil, "20% increased Damage for each type of Elemental Ailment on Enemy")
rep("Harness + 감전·냉각", {conditionEnemyShocked=true,conditionEnemyChilled=true}, "20% increased Damage for each type of Elemental Ailment on Enemy")
rep("The Taming 20% (점화만)", nil, "20% increased Damage for each type of Elemental Ailment on Enemy")
rep("빙결 상태 + Frostfire(Concentrated 대체)", {conditionEnemyFrozen=true}, nil, {"Frostfire","Elemental Armament II","Fire Attunement","Searing Flame III","Swift Affliction II"})
rep("감전 + Stormfire(Concentrated 대체)", {conditionEnemyShocked=true}, nil, {"Stormfire","Elemental Armament II","Fire Attunement","Searing Flame III","Swift Affliction II"})
rep("원래 보조로 복귀", nil, nil, SUP)
print("---- 감전 확보 수단")
local function shockinfo(lbl, extra)
 local _,o=run(nil, extra) print(string.format("%-40s FireTrap ign %.0f shockChance %s shockEff %s", lbl, o.IgniteDPS, tostring(o.ShockChance), tostring(o.ShockEffectMod or o.MaximumShock)))
end
shockinfo("기준")
shockinfo("피해 20% 추가 번개 획득", "Gain 20% of Damage as Extra Lightning Damage")
shockinfo("공격 번개 1~60 추가", "Adds 1 to 60 Lightning damage to Attacks")
build.skillsTab:PasteSocketGroup("Electrocution Trap 19/0  1")
build.mainSocketGroup=#build.skillsTab.socketGroupList
local _,o=run()
for _,k in ipairs({"TotalDPS","AverageHit","ShockChance","ShockEffectMod","CurrentShock","MaximumShock","ShockDuration"}) do print(k,o[k]) end
for i,p in ipairs(build.skillsTab.socketGroupList[#build.skillsTab.socketGroupList].displaySkillList or {}) do print("skill",i,p.activeEffect.grantedEffect.name) end
print("---- 화염: 블루플레임 + 표식")
build.mainSocketGroup=FG
local raw=[[Rarity: UNIQUE
Blueflame Bracers
Goldcast Cuffs
Implicits: 1
Grants Skill: Level 20 Frostflame
140% increased Armour and Energy Shield
100% of Fire Damage Converted to Cold Damage
+25% to Fire Resistance
+25% to Cold Resistance
Cold Damage from Hits also Contributes to Flammability and Ignite Magnitudes]]
local function runG(cfg, glove)
 local c=build.configTab.input for _,k in ipairs({"conditionEnemyShocked","conditionEnemyFrozen"}) do c[k]=nil end
 c.enemyIsBoss="Pinnacle" c.enemyLevel=82 c.enemyFireResist=-45 c.enemyColdResist=30 c.conditionEnemyIgnited=true
 for k,v in pairs(cfg or {}) do c[k]=v end
 build.configTab:BuildModList() build.configTab.enemyModList:NewMod("Multiplier:IgniteStacks","BASE",3,"Test")
 build.buildFlag=true runCallback("OnFrame")
 local cf=build.calcsTab:GetMiscCalculator()
 local jslot for name,s in pairs(build.itemsTab.slots) do if name:find("Jewel") and s.nodeId and build.spec.allocNodes[s.nodeId] and (not s.selItemId or s.selItemId==0) then jslot=name end end
 build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nTest\nRuby\n"..gear) local it=build.itemsTab.displayItem it:BuildModList()
 local o
 if glove then build.itemsTab:CreateDisplayItemFromRaw(raw) local g=build.itemsTab.displayItem g:BuildModList() local cf2=build.calcsTab:GetMiscCalculator() 
   -- two replacements: apply jewel via override list
   o=cf({repSlotName=jslot, repItem=it}) -- baseline for reference
   local slots={ [jslot]=it, Gloves=g }
   o=build.calcsTab.calcs.calcFull and o
   local env=build.calcsTab.calcs.initEnv(build,"CALCULATOR",{repSlotName="Gloves",repItem=g})
   o=cf({repSlotName="Gloves", repItem=g})
 else o=cf({repSlotName=jslot, repItem=it}) end
 return o
end
local a=runG() local bb=runG(nil,true)
print(string.format("현재 장갑(+장비계획): ign %.0f hit %.0f | 블루플레임(장비계획 보석 제외): ign %.0f hit %.0f freeze? %s igniteChance %s", a.IgniteDPS, a.TotalDPS or 0, bb.IgniteDPS, bb.TotalDPS or 0, tostring(bb.FreezeChance or bb.FreezeBuildup), tostring(bb.IgniteChance)))
local a0=runG() -- note
