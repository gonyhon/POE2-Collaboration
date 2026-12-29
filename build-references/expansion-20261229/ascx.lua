dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local base=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local sel=json.decode(io.open("/home/claude/poe2-collaboration/build-references/passive-tree-1.0/final-fire-trap-oil-v9-lv90.json"):read("*a"))
local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
local x=base:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"st")
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nDeadly Herald 20/0  1")
local function ft(s) local r="Fire Trap 19/20  1" for _,v in ipairs(s) do r=r.."\n"..v.." 20/0  1" end return r end
local SUP={"Concentrated Area","Elemental Armament II","Fire Attunement","Searing Flame III","Swift Affliction II"}
build.skillsTab:PasteSocketGroup(ft(SUP)) local FG=#build.skillsTab.socketGroupList build.mainSocketGroup=FG
local function setsup(s) local L=build.skillsTab.socketGroupList build.skillsTab:PasteSocketGroup(ft(s)) local ng=table.remove(L) table.remove(L,FG) table.insert(L,FG,ng) build.mainSocketGroup=FG end
local GEAR={plan="90% increased Critical Hit Chance\n+3 to Level of all Trap Skills\nAdds 27 to 41 Fire damage to Attacks\n18% reduced Physical Damage\n40% increased Ignite Magnitude\n30% increased Magnitude of Ailments you inflict\n20% increased Duration of Damaging Ailments on Enemies\n5% reduced Attack Speed", now="+1 to Strength"}
local function run(gear,stacks,cfg,extra)
 local c=build.configTab.input
 for _,k in ipairs({"conditionEnemyShocked","conditionEnemyHasOpenWeakness","conditionEnemyHeavyStunned"}) do c[k]=nil end
 c.enemyIsBoss="Pinnacle" c.enemyLevel=82 c.enemyFireResist=-45 c.conditionEnemyIgnited=true
 for k,v in pairs(cfg or {}) do c[k]=v end
 build.configTab:BuildModList() build.configTab.enemyModList:NewMod("Multiplier:IgniteStacks","BASE",stacks,"T")
 build.buildFlag=true runCallback("OnFrame")
 local cf=build.calcsTab:GetMiscCalculator()
 local jslot for name,s in pairs(build.itemsTab.slots) do if name:find("Jewel") and s.nodeId and build.spec.allocNodes[s.nodeId] and (not s.selItemId or s.selItemId==0) then jslot=name end end
 build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nTest\nRuby\n"..GEAR[gear]..(extra and "\n"..extra or "")) local it=build.itemsTab.displayItem it:BuildModList()
 return cf({repSlotName=jslot,repItem=it})
end
for _,gear in ipairs({"now","plan"}) do
 local b=run(gear,3).IgniteDPS
 print(("== 장비 %s, 3중첩 기준 점화 %.0f (%.0fs)"):format(gear,b,18.9e6/b))
 local function rep(l,cfg,extra,stk) local o=run(gear,stk or 3,cfg,extra) print(("%-44s %+6.1f%%  %4.0fs  crit %.1f shockCh %s"):format(l,100*(o.IgniteDPS/b-1),18.9e6/o.IgniteDPS,o.CritChance,o.ShockChance and ("%.1f"):format(o.ShockChance) or "-")) end
 for i=1,5 do local s={unpack(SUP)} local old=s[i] s[i]="Inevitable Criticals" setsup(s) rep("보조: Inevitable Criticals ("..old.." 대체)") end
 setsup(SUP)
 rep("Oracle Forced Outcome(필연 치명타)",nil,"Inevitable Critical Hits")
 rep("Stormweaver Shaper of Storms(감전 기여)",nil,"All Damage from Hits Contributes to Shock Chance")
 rep("  └ 감전 유지 가정",{conditionEnemyShocked=true},"All Damage from Hits Contributes to Shock Chance")
 rep("Shaman Turning of the Seasons",nil,"Enemies in your Presence have Exposure\nGain 10% of Damage as Extra Damage of a random Element")
 rep("Amazon Predatory Instinct(약점 노출)",{conditionEnemyHasOpenWeakness=true},"25% more damage against enemies with an Open Weakness")
 rep("Knight Lead the Crusade",nil,"15% more Damage while a single Rare or Unique enemy is in your Presence")
 rep("Titan Crushing Impacts(대형 기절 중)",{conditionEnemyHeavyStunned=true},"25% more Damage against Heavy Stunned Enemies")
 rep("Gemling Integrated Efficiency",nil,"Skills deal 20% increased Damage per Connected Red Support Gem\nSkills have 6% increased Skill Speed per Connected Green Support Gem\nSkills have 20% increased Critical Hit Chance per Connected Blue Support Gem")
 rep("참고: Expert Planning 상실 가정(2중첩)",nil,nil,2)
end
