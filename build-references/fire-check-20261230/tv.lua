-- 화염 덫 보스 계산: v9/v10 트리 × 장비(지금/계획) × 감전 (2026-12-30)
dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local base=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local P="/home/claude/poe2-collaboration/build-references/passive-tree-1.0/"
local ASC={1894,27091,36668,38263,45406,56451,58418}
local PLAN="90% increased Critical Hit Chance\n+3 to Level of all Trap Skills\nAdds 27 to 41 Fire damage to Attacks\n18% reduced Physical Damage\n40% increased Ignite Magnitude\n30% increased Magnitude of Ailments you inflict\n20% increased Duration of Damaging Ailments on Enemies\n5% reduced Attack Speed"
local SUP="Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1"
local HP=18.9e6
for _,tree in ipairs({"v9","v10"}) do
 local sel=json.decode(io.open(P.."final-fire-trap-oil-"..tree.."-lv90.json"):read("*a"))
 local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs(ASC) do t[#t+1]=tostring(v) end
 loadBuildFromXML(base:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end),tree)
 for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
 build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nDeadly Herald 20/0  1")
 build.skillsTab:PasteSocketGroup(SUP) local FG=#build.skillsTab.socketGroupList
 for _,gear in ipairs({"now","plan"}) do for _,sh in ipairs({false,true}) do
  local c=build.configTab.input
  c.enemyIsBoss="Pinnacle" c.enemyLevel=82 c.enemyFireResist=-45 c.conditionEnemyIgnited=true c.conditionCritRecently=true c.conditionEnemyShocked=sh or nil
  build.configTab:BuildModList() build.configTab.enemyModList:NewMod("Multiplier:IgniteStacks","BASE",3,"F439")
  build.mainSocketGroup=FG build.buildFlag=true runCallback("OnFrame")
  local cf=build.calcsTab:GetMiscCalculator()
  local jslot for name,s in pairs(build.itemsTab.slots) do if name:find("Jewel") and s.nodeId and build.spec.allocNodes[s.nodeId] and (not s.selItemId or s.selItemId==0) then jslot=name end end
  build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nTest\nRuby\n"..(gear=="plan" and PLAN or "+1 to Strength")) local it=build.itemsTab.displayItem it:BuildModList()
  local o=cf(jslot and {repSlotName=jslot,repItem=it} or {})
  local sc=(o.IgniteDPS or 0)+0.7*(o.TotalDPS or 0)
  print(string.format("%s %s 감전%s 점화 %.0f 타격 %.0f 점수 %.0f 처치 %.0fs 감전효과 %s",tree,gear,sh and "O" or "X",o.IgniteDPS or 0,o.TotalDPS or 0,sc,HP/math.max(o.IgniteDPS or 1,1),tostring(o.ShockEffectMod or o.CurrentShock)))
 end end
end
