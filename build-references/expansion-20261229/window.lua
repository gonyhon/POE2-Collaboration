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
local function run(stacks,shock,extra)
 local c=build.configTab.input c.enemyIsBoss="Pinnacle" c.enemyLevel=82 c.enemyFireResist=-45 c.conditionEnemyIgnited=true c.conditionEnemyShocked=shock or nil
 build.configTab:BuildModList() build.configTab.enemyModList:NewMod("Multiplier:IgniteStacks","BASE",stacks,"T")
 build.buildFlag=true runCallback("OnFrame")
 local cf=build.calcsTab:GetMiscCalculator()
 local jslot for name,s in pairs(build.itemsTab.slots) do if name:find("Jewel") and s.nodeId and build.spec.allocNodes[s.nodeId] and (not s.selItemId or s.selItemId==0) then jslot=name end end
 build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nTest\nRuby\n"..gear..(extra and "\n"..extra or "")) local it=build.itemsTab.displayItem it:BuildModList()
 local o=cf({repSlotName=jslot,repItem=it}) return o.IgniteDPS, o.IgniteDuration
end
local N,dur=run(3) local NS=run(3,true)
print(("평상시 N %.0f (%.0fs), 점화 지속 %.2fs, 감전 시 %.0f"):format(N,18.9e6/N,dur or -1,NS))
local W={}
for _,s in ipairs({
 {"창: 매복 어둠10(Conceal) 20%", "20% more Damage"},
 {"창: 어둠10 + 매복 치확(심연 35%)+Silent Steps", "20% more Damage\n35% increased Critical Hit Chance\n40% increased Critical Damage Bonus"},
 {"창: 어둠30(최대) 60% + 치확·치피", "60% more Damage\n35% increased Critical Hit Chance\n40% increased Critical Damage Bonus"},
}) do
 for _,st in ipairs({3,4}) do
  local w=run(st,true,s[2]) W[#W+1]={s[1],st,w}
  print(("%-48s 덫%d개 기폭+감전: 창 점화 %.0f (평상시 대비 x%.2f)"):format(s[1],st,w,w/N))
 end
end
print("--- 평균 (가장 강한 점화가 지속 D 동안 유지, 창 주기 T)")
local D=dur or 4.5
for _,T in ipairs({6,9,12}) do
 local f=math.min(D/T,1) local fs=math.min(6/T,1)
 local shockOnly=fs*NS+(1-fs)*N
 print(("T=%2ds  감전만(표식+Charged Mark): %+5.1f%% %3.0fs"):format(T,100*(shockOnly/N-1),18.9e6/shockOnly))
 for _,w in ipairs(W) do
  local avg=f*w[3]+(1-f)*shockOnly
  print(("        %-44s 덫%d: %+5.1f%% %3.0fs"):format(w[1],w[2],100*(avg/N-1),18.9e6/avg))
 end
end
