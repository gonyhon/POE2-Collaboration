-- 범위 목표별 트리 평가 (2026-12-31): 계획 장비, 보스 점화·화염 덫/감전 지대 반경·맵핑 평균
dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local base=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local ASC={1894,27091,36668,38263,45406,56451,58418}
local PLAN="90% increased Critical Hit Chance\n+3 to Level of all Trap Skills\nAdds 27 to 41 Fire damage to Attacks\n18% reduced Physical Damage\n40% increased Ignite Magnitude\n30% increased Magnitude of Ailments you inflict\n20% increased Duration of Damaging Ailments on Enemies\n5% reduced Attack Speed"
for _,TREE in ipairs(json.decode(os.getenv("TREES"))) do
 local sel=json.decode(io.open(TREE):read("*a"))
 local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs(ASC) do t[#t+1]=tostring(v) end
 loadBuildFromXML(base:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end),"ev")
 local L=build.skillsTab.socketGroupList for _,g in ipairs(L) do g.enabled=false end
 build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nSearing Flame III 20/0  1")
 build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1") local FT=#L
 build.skillsTab:PasteSocketGroup("Concussive Trap 19/20  1\nElemental Armament II 20/0  1\nFan the Flames II 20/0  1\nFire Attunement 20/0  1\nMulti Projectile II 20/0  1\nIncreased Area of Effect II 20/0  1") local CT=#L
 build.skillsTab:PasteSocketGroup("Sniper's Mark 20/0  1\nCharged Mark 20/0  1\nMagnified Area II 20/0  1") local SM=#L L[SM].mainActiveSkill=2
 local js for name,s in pairs(build.itemsTab.slots) do if name:find("Jewel") and s.nodeId and build.spec.allocNodes[s.nodeId] and (not s.selItemId or s.selItemId==0) then js=name end end
 build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nP\nRuby\n"..PLAN) local it=build.itemsTab.displayItem build.itemsTab:AddDisplayItem() build.itemsTab.slots[js]:SetSelItemId(it.id) build.itemsTab:PopulateSlots()
 local c=build.configTab.input
 local function run(G,boss) c.enemyIsBoss=boss and "Pinnacle" or "None" c.enemyLevel=82 c.enemyFireResist=boss and -45 or 0 c.conditionEnemyIgnited=true c.conditionCritRecently=true build.configTab:BuildModList() if boss then build.configTab.enemyModList:NewMod("Multiplier:IgniteStacks","BASE",3,"F439") end build.mainSocketGroup=G build.buildFlag=true runCallback("OnFrame") return build.calcsTab.mainOutput end
 local ob=run(FT,true) local bign=ob.IgniteDPS or 0 local life=(ob.Life or 0)+(ob.EnergyShield or 0)
 local om=run(FT,false) local ftr=om.AreaOfEffectRadius local fta=om.AverageDamage
 local oc=run(CT,false) local ctr=oc.AreaOfEffectRadius local cta=oc.AverageDamage
 local os2=run(SM,false)
 print(string.format("EV %s 보스점화 %.0f 처치 %.0fs | 화염덫 반경 %s 평균 %.0f | 뇌진탕 반경 %s 평균 %.0f | 감전지대 반경 %s | 생명+보호막 %d",TREE:match("tree_area_([%d.]+)") or TREE,bign,18.9e6/bign,tostring(ftr),fta,tostring(ctr),cta,tostring(os2.AreaOfEffectRadius),life))
end
